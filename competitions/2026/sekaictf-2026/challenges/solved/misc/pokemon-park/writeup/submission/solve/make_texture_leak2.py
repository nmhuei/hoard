#!/usr/bin/env python3
"""Generate second-generation FBX external-texture leak probes.

Why this exists: earlier handoff leak variants patched Video/Texture file names in-place.
On a fresh live instance those converted but did not embed the target.  A plausible
reason is that the original Pokemon FBX uses embedded Video objects (Texture.FileName
is '*0'/'*1', Video.Content contains PNG bytes), so FBX2glTF may keep treating the
texture as embedded media even after path fields are edited.

These variants deliberately DETACH or remove the Video objects so the Texture is a
plain external FbxFileTexture.  If the known AddBufferViewForFile regular-file leak
is still reachable, these are better local/live test candidates than the previous
patch-every-string approach.
"""
from __future__ import annotations
from pathlib import Path
import argparse, hashlib, sys
import fbx_tool
from fbx_tool import Node, Prop


def bstr(x: object) -> bytes:
    return x.encode() if isinstance(x, str) else bytes(x)


def set_child_s(parent: Node, name: str, value: str | bytes) -> bool:
    raw = bstr(value)
    for c in parent.children:
        if c.name == name:
            if c.props and c.props[0].typ == 'S':
                c.props[0] = Prop('S', raw, None)
                return True
    parent.children.append(Node(name, [Prop('S', raw, None)], []))
    return False


def first_long(n: Node) -> int | None:
    if n.props and n.props[0].typ == 'L':
        return int(n.props[0].val)
    return None


def str_prop(p: Prop) -> str:
    if p.typ in ('S','R'):
        return bytes(p.val).decode('utf-8','replace')
    return str(p.val)


def find_root(nodes: list[Node], name: str) -> Node:
    for _, n in fbx_tool.walk(nodes):
        if n.name == name:
            return n
    raise KeyError(name)


def remove_connections_touching(connections: Node, ids: set[int]) -> int:
    old = len(connections.children)
    kept = []
    for c in connections.children:
        vals = []
        for p in c.props[:3]:
            vals.append(int(p.val) if p.typ == 'L' else None)
        if any(v in ids for v in vals if v is not None):
            continue
        kept.append(c)
    connections.children = kept
    return old - len(kept)


def remove_video_to_texture_connections(connections: Node, video_ids: set[int], texture_ids: set[int]) -> int:
    old = len(connections.children)
    kept = []
    for c in connections.children:
        if c.name == 'C' and len(c.props) >= 3 and c.props[1].typ == 'L' and c.props[2].typ == 'L':
            src, dst = int(c.props[1].val), int(c.props[2].val)
            if src in video_ids and dst in texture_ids:
                continue
        kept.append(c)
    connections.children = kept
    return old - len(kept)


def add_texture_name_properties(tex: Node, target: str) -> None:
    # Child properties used by the shipped FBX and by many ASCII FBX examples.
    set_child_s(tex, 'FileName', target)
    set_child_s(tex, 'Filename', target)
    set_child_s(tex, 'RelativeFilename', target)
    set_child_s(tex, 'RelativeFileName', target)
    # Do not always overwrite TextureName: some importers use it only as identity,
    # but the aggressive mode does overwrite it below.


def mutate(seed: Path, out: Path, target: str, mode: str) -> tuple[str,int,dict]:
    data, ver, nodes, off, footer = fbx_tool.load(seed)
    objects = find_root(nodes, 'Objects')
    connections = find_root(nodes, 'Connections')
    videos = [n for n in objects.children if n.name == 'Video']
    textures = [n for n in objects.children if n.name == 'Texture']
    video_ids = {first_long(n) for n in videos if first_long(n) is not None}
    texture_ids = {first_long(n) for n in textures if first_long(n) is not None}
    removed_videos = 0
    removed_conns = 0

    for tex in textures:
        add_texture_name_properties(tex, target)
        if mode in ('detached_aggressive', 'no_video_aggressive', 'no_video_type_texture'):
            set_child_s(tex, 'TextureName', target)
        if mode in ('no_video_type_texture',):
            set_child_s(tex, 'Type', 'Texture')
        if mode in ('detached_type_file',):
            set_child_s(tex, 'Type', 'FileTexture')

    for vid in videos:
        if mode in ('video_external', 'both_external', 'detach_video_connection', 'detached_aggressive'):
            set_child_s(vid, 'Filename', target)
            set_child_s(vid, 'RelativeFilename', target)
            # Remove embedded bytes so the importer has a reason to use the path.
            vid.children = [c for c in vid.children if c.name != 'Content']
        if mode in ('empty_video_content',):
            set_child_s(vid, 'Filename', target)
            set_child_s(vid, 'RelativeFilename', target)
            for c in vid.children:
                if c.name == 'Content' and c.props and c.props[0].typ == 'R':
                    c.props[0] = Prop('R', b'', None)

    if mode in ('detach_video_connection', 'detached_aggressive', 'detached_type_file'):
        removed_conns += remove_video_to_texture_connections(connections, video_ids, texture_ids)
    if mode in ('no_video_texture', 'no_video_aggressive', 'no_video_type_texture'):
        objects.children = [n for n in objects.children if n.name != 'Video']
        removed_videos = len(videos)
        removed_conns += remove_connections_touching(connections, video_ids)

    raw = fbx_tool.serialize(ver, nodes, footer)
    out.write_bytes(raw)
    meta = {
        'mode': mode,
        'target': target,
        'videos': len(videos),
        'textures': len(textures),
        'removed_videos': removed_videos,
        'removed_connections': removed_conns,
    }
    return hashlib.sha256(raw).hexdigest(), len(raw), meta


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('seed', type=Path)
    ap.add_argument('outdir', type=Path)
    ap.add_argument('target')
    ap.add_argument('--modes', default=','.join([
        'texture_only',
        'video_external',
        'both_external',
        'empty_video_content',
        'detach_video_connection',
        'detached_aggressive',
        'detached_type_file',
        'no_video_texture',
        'no_video_aggressive',
        'no_video_type_texture',
    ]))
    args = ap.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    print('seed', args.seed, 'target', args.target)
    for mode in [m for m in args.modes.split(',') if m]:
        out = args.outdir / f'{args.seed.stem}_{mode}.fbx'
        h, n, meta = mutate(args.seed, out, args.target, mode)
        print(mode, out.name, n, h, meta)

if __name__ == '__main__':
    main()
