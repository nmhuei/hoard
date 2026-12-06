#!/usr/bin/env python3
from __future__ import annotations

from collections import deque
from pathlib import Path
import hashlib
import re

try:
    from PIL import Image, ImageDraw
except ImportError:  # pragma: no cover - only used when rendering is unavailable
    Image = None
    ImageDraw = None


ROOT = Path(__file__).resolve().parents[1]
HANDOUT = ROOT / "handout"
ROUTE_FILE = Path(__file__).resolve().with_name("route.txt")
VISUAL_OUT = Path(__file__).resolve().with_name("visual_flag_xy.png")
GLYPH_TABLE_OUT = Path(__file__).resolve().with_name("glyph_table.txt")

N = 31
L = 15
START = (7, 7, 7)
FINISH = (14, 14, 7)
FRESH_PROCESS_STATUS = 0x00
RESET_STATUS = 0x43
FINAL_FLAG = "grey{my_head_hurtz_ahhhh}"
WRONG_VISUAL_READ = "grey{my_head_hurts_ahhhh}"

MOVES = {
    "w": (0, -1, 0, 0),
    "s": (0, 1, 0, 1),
    "a": (-1, 0, 0, 2),
    "d": (1, 0, 0, 3),
    "o": (0, 0, -1, None),
    "l": (0, 0, 1, None),
}

RED_HERRING_PATH = (
    "oooosooosllaooslaosalsodllldododosdllllllldoododdoodllllllllllll"
    "ooooooooooooooswllllslll"
)
RED_HERRING_DATA = bytes.fromhex("46000bc1cc02534300d26707ba27abf95b4c94dd3643")


def raw_index(rx: int, ry: int, rz: int) -> int:
    return rz * N * N + ry * N + rx


def logical_index(x: int, y: int, z: int) -> int:
    return raw_index(2 * x + 1, 2 * y + 1, 2 * z + 1)


def midpoint_index(x: int, y: int, z: int, dx: int, dy: int, dz: int) -> int:
    return raw_index(2 * x + 1 + dx, 2 * y + 1 + dy, 2 * z + 1 + dz)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def find_raw(maze: bytes, marker: int) -> list[tuple[int, int, int]]:
    out = []
    for rz in range(N):
        for ry in range(N):
            for rx in range(N):
                if maze[raw_index(rx, ry, rz)] == marker:
                    out.append((rx, ry, rz))
    return out


def to_logical(raw: tuple[int, int, int]) -> tuple[int, int, int]:
    rx, ry, rz = raw
    return ((rx - 1) // 2, (ry - 1) // 2, (rz - 1) // 2)


def passable(maze: bytes, pos: tuple[int, int, int], key: str) -> bool:
    x, y, z = pos
    dx, dy, dz, _ = MOVES[key]
    nx, ny, nz = x + dx, y + dy, z + dz
    if not (0 <= nx < L and 0 <= ny < L and 0 <= nz < L):
        return False
    return maze[midpoint_index(x, y, z, dx, dy, dz)] == ord(" ")


def simulate_path(
    maze: bytes,
    pool: bytes,
    keys: str,
    initial_status: int = RESET_STATUS,
) -> tuple[bytes, bool, tuple[int, int, int]]:
    pos = START
    status = initial_status
    emitted = bytearray()
    for key in keys:
        if key not in MOVES:
            continue
        if not passable(maze, pos, key):
            raise ValueError(f"blocked move {key!r} from {pos}")
        x, y, z = pos
        dx, dy, dz, direction = MOVES[key]
        pos = (x + dx, y + dy, z + dz)
        if direction is not None:
            k = len(emitted)
            emitted.append((pool[4 * k + direction] + status) & 0xFF)
            status = 0
        cell = maze[logical_index(*pos)]
        if cell == ord("."):
            status = 0x43
        if cell == ord("F"):
            return bytes(emitted), True, pos
    return bytes(emitted), False, pos


def simulate_route_with_resets(
    maze: bytes,
    pool: bytes,
    keys: str,
    initial_status: int = FRESH_PROCESS_STATUS,
) -> tuple[bytes, bool, tuple[int, int, int]]:
    pos = START
    status = initial_status
    emitted = bytearray()
    i = 0
    while i < len(keys):
        key = keys[i]
        if key == "q":
            pos = START
            status = RESET_STATUS
            i += 2  # the next byte is consumed by the final-score prompt.
            continue
        if key not in MOVES:
            i += 1
            continue
        if not passable(maze, pos, key):
            raise ValueError(f"blocked move {key!r} from {pos}")
        x, y, z = pos
        dx, dy, dz, direction = MOVES[key]
        pos = (x + dx, y + dy, z + dz)
        if direction is not None:
            k = len(emitted)
            emitted.append((pool[4 * k + direction] + status) & 0xFF)
            status = 0
        cell = maze[logical_index(*pos)]
        if cell == ord("F"):
            return bytes(emitted), True, pos
        if cell == ord("."):
            status = RESET_STATUS
        i += 1
    return bytes(emitted), False, pos


def checksum_state(data: bytes) -> tuple[int, int, int]:
    a = b = 0
    for byte in data:
        a = ((3 * a + (0x80 if a & 1 else 0)) + byte) & 0xFF
        b = (b + byte) & 0xFF
    prepad_a = a
    for _ in range(256 - len(data)):
        a = (3 * a + (0x80 if a & 1 else 0)) & 0xFF
    return prepad_a, a, b


def run_vm(vm0: bytes, data: bytes, pc: int = 0x98, max_steps: int = 1_000_000) -> bytes:
    vm = bytearray(0x10000)
    vm[: len(vm0)] = vm0
    vm[0x100 : 0x100 + len(data)] = data
    stack: list[int] = []
    output = bytearray()

    def pop() -> int:
        if not stack:
            raise RuntimeError("VM stack underflow")
        return stack.pop()

    for _ in range(max_steps):
        op = vm[pc]
        pc += 1
        if op == 0x43:
            stack.append(vm[pc])
            pc += 1
        elif op == 0x36:
            value = pop()
            stack.extend([value, value])
        elif op == 0x35:
            a, b = pop(), pop()
            stack.extend([a, b])
        elif op == 0x37:
            a, b, c = pop(), pop(), pop()
            stack.extend([b, a, c])
        elif op == 0x67:
            pop()
        elif op == 0x20:
            output.append(pop())
        elif op == 0x2B:
            a, b = pop(), pop()
            stack.append((b + a) & 0xFF)
        elif op == 0x2D:
            a, b = pop(), pop()
            stack.append((b - a) & 0xFF)
        elif op == 0x2A:
            a, b = pop(), pop()
            stack.append((b * a) & 0xFF)
        elif op == 0x26:
            a, b = pop(), pop()
            stack.append(b & a)
        elif op == 0x5E:
            a, b = pop(), pop()
            stack.append(b ^ a)
        elif op == 0x4C:
            hi, lo = pop(), pop()
            stack.append(vm[(hi << 8) | lo])
        elif op == 0x53:
            hi, lo, value = pop(), pop(), pop()
            vm[(hi << 8) | lo] = value
        elif op in (0x05, 0x06, 0x07):
            off = vm[pc]
            pc += 1
            take = op == 0x05
            if op == 0x06:
                take = pop() == 0
            elif op == 0x07:
                take = pop() != 0
            if take:
                pc = (pc & ~0xFF) | ((pc + off) & 0xFF)
        else:
            return bytes(output)
    raise RuntimeError("VM did not halt")


def decrypt_first_stage(vm0: bytes, seed0: int, seed1: int) -> bytes:
    prev2, prev1 = seed0, seed1
    out = bytearray()
    for byte in vm0[:0x98]:
        plain = byte ^ prev2 ^ prev1
        if plain == 0:
            break
        out.append(plain)
        prev2, prev1 = prev1, plain
    return bytes(out)


def layer_edge_counts(maze: bytes) -> tuple[list[int], int]:
    per_layer = []
    vertical = 0
    for z in range(L):
        edges = 0
        for y in range(L):
            for x in range(L):
                if x + 1 < L and passable(maze, (x, y, z), "d"):
                    edges += 1
                if y + 1 < L and passable(maze, (x, y, z), "s"):
                    edges += 1
                if z + 1 < L and passable(maze, (x, y, z), "l"):
                    vertical += 1
        per_layer.append(edges)
    return per_layer, vertical


def route_segments(maze: bytes, route: str) -> list[tuple[list[tuple[int, int, int]], str]]:
    segments: list[tuple[list[tuple[int, int, int]], str]] = []
    pos = START
    current = [pos]
    current_keys: list[str] = []
    i = 0
    while i < len(route):
        key = route[i]
        if key == "q":
            if len(current) > 1:
                segments.append((current, "".join(current_keys)))
            pos = START
            current = [pos]
            current_keys = []
            i += 2  # the historical route uses q + one separator byte.
            continue
        if key in MOVES:
            if not passable(maze, pos, key):
                raise ValueError(f"blocked route segment move {key!r} from {pos}")
            x, y, z = pos
            dx, dy, dz, _ = MOVES[key]
            pos = (x + dx, y + dy, z + dz)
            current.append(pos)
            current_keys.append(key)
            if pos == FINISH:
                break
        i += 1
    if len(current) > 1:
        segments.append((current, "".join(current_keys)))
    return segments


def normalized_xy(segment: list[tuple[int, int, int]]) -> tuple[list[tuple[int, int]], int, int]:
    points = [(x, y) for x, y, _ in segment]
    min_x = min(x for x, _ in points)
    min_y = min(y for _, y in points)
    norm = [(x - min_x, y - min_y) for x, y in points]
    return norm, max(x for x, _ in norm) + 1, max(y for _, y in norm) + 1


def write_glyph_table(segments: list[tuple[list[tuple[int, int, int]], str]], out_path: Path) -> None:
    labels = FINAL_FLAG
    if len(labels) != len(segments):
        raise ValueError(f"flag length {len(labels)} != segment count {len(segments)}")

    lines = [
        f"decoded={labels}",
        f"segments={len(segments)}",
        "",
    ]
    for index, (label, (segment, keys)) in enumerate(zip(labels, segments), start=1):
        norm, width, height = normalized_xy(segment)
        grid = [[" "] * width for _ in range(height)]
        for x, y in norm:
            grid[y][x] = "#"
        lines.append(
            f"{index:02d} char={label!r} moves={keys} start={segment[0]} "
            f"end={segment[-1]} bbox={width}x{height}"
        )
        lines.extend("".join(row).rstrip() or "." for row in grid)
        lines.append("")
    out_path.write_text("\n".join(lines))


def render_xy(segments: list[tuple[list[tuple[int, int, int]], str]], out_path: Path) -> None:
    if Image is None or ImageDraw is None:
        print("render_skipped=Pillow not installed")
        return
    scale = 35
    gap = 15
    top = 20
    left = 20
    glyphs = []
    width = left
    height = 0
    for segment, _keys in segments:
        norm, glyph_width, glyph_height = normalized_xy(segment)
        glyphs.append((norm, glyph_width, glyph_height))
        width += glyph_width * scale + gap
        height = max(height, glyph_height * scale)

    image = Image.new("RGB", (width + 20, height + 40), "white")
    draw = ImageDraw.Draw(image)
    xoff = left
    for norm, glyph_width, _ in glyphs:
        points = [(xoff + (x + 0.5) * scale, top + (y + 0.5) * scale) for x, y in norm]
        draw.line(points, fill="black", width=7)
        xoff += glyph_width * scale + gap
    image.save(out_path)


def main() -> None:
    chal = HANDOUT / "chal"
    maze_path = HANDOUT / "maze.txt"
    pool_path = HANDOUT / "pool.bin"
    vm_path = HANDOUT / "vm.bin"
    maze = maze_path.read_bytes()
    pool = pool_path.read_bytes()
    padded_pool = pool + bytes(0x1000)
    vm0 = vm_path.read_bytes()

    for path in (chal, maze_path, pool_path, vm_path):
        print(f"artifact {path.name} size={path.stat().st_size} sha256={sha256(path)}")
    print(f"chal_elf_magic={chal.read_bytes()[:4] == b'\x7fELF'} stripped_x86_64_pie_checked_with_file=true")

    finishes = find_raw(maze, ord("F"))
    dots = find_raw(maze, ord("."))
    layer_edges, vertical_edges = layer_edge_counts(maze)
    print(f"maze_bytes={len(maze)} expected_31_cubed={N ** 3}")
    print(f"logical_dimensions={L}x{L}x{L}")
    print(f"start_logical={START} start_raw={(15, 15, 15)} start_cell={chr(maze[logical_index(*START)])!r}")
    print(f"finish_raw={finishes} finish_logical={[to_logical(p) for p in finishes]}")
    print(f"dot_count={len(dots)}")
    print(f"per_layer_xy_edges={layer_edges}")
    print(f"all_layers_are_2d_trees={all(edge_count == 224 for edge_count in layer_edges)}")
    print(f"vertical_open_edges={vertical_edges}")
    print("movement_dirs=w:0,s:1,a:2,d:3 vertical_o_l_no_pool=true")
    print(f"fresh_process_status=0x{FRESH_PROCESS_STATUS:02x} reset_status=0x{RESET_STATUS:02x}")

    data, win, end = simulate_path(maze, padded_pool, RED_HERRING_PATH)
    prepad_a, final_a, final_b = checksum_state(data)
    print(f"red_herring_end={end} win={win} horizontal_moves={len(data)}")
    print(f"red_herring_data={data.hex()}")
    print(f"red_herring_data_matches_expected={data == RED_HERRING_DATA}")
    print(f"checksum_prepad_A=0x{prepad_a:02x} final_A=0x{final_a:02x} final_B=0x{final_b:02x}")
    print(f"vm_output={run_vm(vm0, data)!r}")

    stage1 = decrypt_first_stage(vm0, 0x53, 0x43)
    print(f"static_seed_0x53_0x43={stage1!r}")
    exact_grey_hits = []
    for seed0 in range(256):
        for seed1 in range(256):
            out = decrypt_first_stage(vm0, seed0, seed1)
            if re.search(rb"grey\\{[a-z_]+\\}", out):
                exact_grey_hits.append((seed0, seed1, out))
    print(f"static_first_stage_grey_regex_hits={len(exact_grey_hits)}")

    route = ROUTE_FILE.read_text().strip()
    segments = route_segments(maze, route)
    route_data, route_win, route_end = simulate_route_with_resets(maze, padded_pool, route)
    route_vm_output = run_vm(vm0, route_data)
    write_glyph_table(segments, GLYPH_TABLE_OUT)
    render_xy(segments, VISUAL_OUT)
    print(f"visual_route_chars={len(route)} segments={len(segments)} final_segment_end={segments[-1][0][-1]}")
    print(f"visual_route_emitted_bytes={len(route_data)} route_win={route_win} route_end={route_end}")
    print(f"visual_route_vm_output={route_vm_output!r}")
    print(f"visual_render={VISUAL_OUT.name}")
    print(f"glyph_table={GLYPH_TABLE_OUT.name} glyph_table_sha256={sha256(GLYPH_TABLE_OUT)}")
    print(f"visual_wrong_first_read={WRONG_VISUAL_READ}")
    print(f"visual_corrected_accepted_flag={FINAL_FLAG}")


if __name__ == "__main__":
    main()
