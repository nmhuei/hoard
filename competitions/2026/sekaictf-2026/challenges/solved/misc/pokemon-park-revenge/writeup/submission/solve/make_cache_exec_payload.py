#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHAL = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(CHAL / "solve" / "attempt-gpt-03"))

import fbx_tool  # noqa: E402
from fbx_tool import Node, Prop  # noqa: E402


def s(value: str | bytes) -> Prop:
    return Prop("S", value.encode() if isinstance(value, str) else value, None)


def i(value: int) -> Prop:
    return Prop("I", value, None)


def l(value: int) -> Prop:
    return Prop("L", value, None)


def c(value: bool) -> Prop:
    return Prop("C", value, None)


def raw(value: bytes) -> Prop:
    return Prop("R", value, None)


def p(name: str, typ: str, label: str, flags: str, *vals: Prop) -> Node:
    return Node("P", [s(name), s(typ), s(label), s(flags), *vals], [], child_block=False)


def find_root(nodes: list[Node], name: str) -> Node:
    for node in nodes:
        if node.name == name:
            return node
    raise ValueError(f"missing root {name}")


def first_long(node: Node) -> int | None:
    if node.props and node.props[0].typ == "L":
        return int(node.props[0].val)
    return None


def prop_str(prop: Prop) -> str:
    if prop.typ in ("S", "R"):
        return bytes(prop.val).decode("utf-8", "replace")
    return str(prop.val)


def object_table(objects: Node) -> tuple[dict[int, str], dict[int, str]]:
    names: dict[int, str] = {}
    kinds: dict[int, str] = {}
    for node in objects.children:
        oid = first_long(node)
        if oid is None:
            continue
        names[oid] = prop_str(node.props[1]) if len(node.props) >= 2 else ""
        kinds[oid] = node.name
    return names, kinds


def existing_geometry(objects: Node, conns: Node) -> tuple[int, str]:
    names, kinds = object_table(objects)
    geom_to_model: dict[int, str] = {}
    for child in conns.children:
        if child.name != "C" or len(child.props) < 3:
            continue
        vals = [prop_str(child.props[0]), child.props[1].val, child.props[2].val]
        if vals[0] == "OO" and kinds.get(int(vals[1])) == "Geometry" and kinds.get(int(vals[2])) == "Model":
            geom_to_model[int(vals[1])] = names.get(int(vals[2]), "")
    for node in objects.children:
        if node.name == "Geometry" and len(node.props) >= 3 and prop_str(node.props[2]) == "Mesh":
            oid = first_long(node)
            if oid is not None:
                raw = geom_to_model.get(oid) or names.get(oid) or "0"
                return oid, raw.split("\x00", 1)[0]
    raise ValueError("no mesh geometry")


def bump_definitions(defs: Node, extra: int) -> None:
    for child in defs.children:
        if child.name == "Count" and child.props and child.props[0].typ == "I":
            child.props[0] = i(int(child.props[0].val) + extra)
            break
    defs.children.append(Node("ObjectType", [s("Cache")], [Node("Count", [i(1)], [])], child_block=True))
    defs.children.append(Node("ObjectType", [s("Deformer")], [Node("Count", [i(1)], [])], child_block=True))


def make_embedding(files: list[tuple[str, bytes]]) -> Node:
    children: list[Node] = []
    for filename, content in files:
        children.append(
            Node(
                "File",
                [],
                [
                    Node("Filename", [s(filename)], []),
                    Node(
                        "Content",
                        [l(len(content))],
                        [Node("BinaryData", [raw(content)], [])],
                        child_block=True,
                    ),
                ],
                child_block=True,
            )
        )
    return Node("Embedding", [], children, child_block=True)


def cache_xml(cache_base: str, channel: str = "0", cache_format: str = "mc") -> bytes:
    # Minimal Maya cache description accepted by FBX SDK 2019.2's awCacheDescriptionIO.
    text = f"""<?xml version="1.0"?>
<Autodesk_Cache_File>
  <cacheType Type="OneFile" Format="{cache_format}"/>
  <time Range="0-1"/>
  <cacheTimePerFrame TimePerFrame="1"/>
  <cacheVersion Version="2.0"/>
  <Channels>
    <channel ChannelName="{channel}" ChannelType="DoubleVectorArray" ChannelInterpretation="positions" SamplingType="Regular" SamplingRate="1" StartTime="0" EndTime="1"/>
  </Channels>
</Autodesk_Cache_File>
"""
    return text.encode()


def add_cache_objects(nodes: list[Node], cache_open_path: str, cache_subtype: str, cache_file_type: int) -> None:
    defs = find_root(nodes, "Definitions")
    objects = find_root(nodes, "Objects")
    conns = find_root(nodes, "Connections")
    geom_id, channel = existing_geometry(objects, conns)

    cache_id = 990_900_001
    deformer_id = 990_900_002
    bump_definitions(defs, 2)

    cache_props = Node(
        "Properties70",
        [],
        [
            p("CacheFileName", "KString", "", "", s(cache_open_path)),
            p("CacheAbsoluteFileName", "KString", "", "", s(cache_open_path)),
            p("CacheFileType", "enum", "", "", i(cache_file_type)),
            p("CacheType", "enum", "", "", i(cache_file_type)),
        ],
        child_block=True,
    )
    cache_class = "" if cache_subtype == "-" else cache_subtype
    cache = Node(
        "Cache",
        [l(cache_id), s(f"{channel}\x00\x01Cache"), s(cache_class)],
        [Node("Version", [i(100)], []), cache_props],
        child_block=True,
    )
    deformer_props = Node(
        "Properties70",
        [],
        [
            p("Active", "bool", "", "", c(True)),
            p("Channel", "KString", "", "", s(channel)),
            p("ChannelName", "KString", "", "", s(channel)),
            p("CacheSet", "KString", "", "", s("")),
            p("Type", "enum", "", "", i(cache_file_type)),
            p("ChannelType", "enum", "", "", i(cache_file_type)),
        ],
        child_block=True,
    )
    deformer = Node(
        "Deformer",
        [l(deformer_id), s(f"{channel}\x00\x01Deformer"), s("VertexCacheDeformer")],
        [Node("Version", [i(100)], []), deformer_props],
        child_block=True,
    )
    objects.children.extend([cache, deformer])
    conns.children.append(Node("C", [s("OO"), l(deformer_id), l(geom_id)], []))
    conns.children.append(Node("C", [s("OO"), l(cache_id), l(deformer_id)], []))


def build(
    seed: Path,
    out: Path,
    cache_xml_path: str,
    cache_open_path: str,
    cache_data_path: str,
    command_data: bytes,
    cache_file_type: int,
) -> None:
    data, ver, nodes, _off, footer = fbx_tool.load(seed)
    add_cache_objects(nodes, cache_open_path, cache_subtype="-", cache_file_type=cache_file_type)
    # Match the deformer channel chosen from the first mesh/model connection.
    objects = find_root(nodes, "Objects")
    conns = find_root(nodes, "Connections")
    _geom_id, channel = existing_geometry(objects, conns)
    embedding = make_embedding(
        [
            (cache_xml_path, cache_xml(cache_data_path, channel=channel)),
            (cache_data_path + ".mc", command_data),
        ]
    )
    # The FBX SDK processes the first top-level Embedding section before object cache use.
    nodes.insert(0, embedding)
    blob = fbx_tool.serialize(ver, nodes, footer)
    out.write_bytes(blob)
    print(f"wrote {out} bytes={len(blob)} sha256={hashlib.sha256(blob).hexdigest()}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("seed", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--cache-xml", required=True, help="absolute XML path to plant/open")
    ap.add_argument("--cache-open", help="cache path stored in FBX object; defaults to --cache-xml")
    ap.add_argument("--cache-data", required=True, help="cache data basename/path without .mc")
    ap.add_argument("--cache-file-type", type=int, default=2)
    ap.add_argument(
        "--data-hex",
        default="00000000",
        help="hex bytes for embedded .mc data; defaults to inert bytes",
    )
    args = ap.parse_args()
    build(
        args.seed,
        args.out,
        args.cache_xml,
        args.cache_open or args.cache_xml,
        args.cache_data,
        bytes.fromhex(args.data_hex),
        args.cache_file_type,
    )


if __name__ == "__main__":
    main()
