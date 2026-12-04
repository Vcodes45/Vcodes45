"""Generate the transparent pixel astronaut GIF using only Python 3 and FFmpeg."""

from __future__ import annotations

import math
import struct
import subprocess
import tempfile
import zlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "astronaut.gif"
SCALE = 5
SIZE = 32
FRAMES = 16

INK = (37, 45, 57, 255)
WHITE = (240, 242, 241, 255)
SILVER = (176, 188, 198, 255)
SHADE = (105, 119, 135, 255)
VISOR = (58, 75, 94, 255)
HIGHLIGHT = (211, 230, 236, 255)
ACCENT = (143, 175, 190, 255)
TRANSPARENT = (0, 0, 0, 0)


def png(path: Path, pixels: list[list[tuple[int, int, int, int]]]) -> None:
    width = len(pixels[0])
    height = len(pixels)
    scanlines = b"".join(b"\x00" + b"".join(bytes(px) for px in row) for row in pixels)

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    path.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(scanlines, 9))
        + chunk(b"IEND", b"")
    )


def frame(index: int) -> list[list[tuple[int, int, int, int]]]:
    grid = [[TRANSPARENT for _ in range(SIZE)] for _ in range(SIZE)]
    bob = round(math.sin(index * 2 * math.pi / FRAMES) * 1.5)
    arm = -1 if index in (2, 3, 4, 5, 10, 11) else 0

    def rect(x0: int, y0: int, x1: int, y1: int, color: tuple[int, int, int, int]) -> None:
        for y in range(max(0, y0), min(SIZE, y1)):
            for x in range(max(0, x0), min(SIZE, x1)):
                grid[y][x] = color

    def dot(x: int, y: int, color: tuple[int, int, int, int]) -> None:
        if 0 <= x < SIZE and 0 <= y < SIZE:
            grid[y][x] = color

    # Distant stars drift at different phases so the movement is visible but quiet.
    for x, y, phase in ((3, 7, 0), (27, 5, 5), (4, 25, 9), (28, 23, 13)):
        if (index + phase) % FRAMES < 9:
            dot(x, y, SILVER)
            if (index + phase) % FRAMES in (3, 4):
                dot(x - 1, y, SHADE)
                dot(x + 1, y, SHADE)
                dot(x, y - 1, SHADE)
                dot(x, y + 1, SHADE)

    def body(x0: int, y0: int, x1: int, y1: int, color: tuple[int, int, int, int]) -> None:
        rect(x0, y0 + bob, x1, y1 + bob, color)

    # Backpack and tether.
    body(7, 13, 10, 22, INK)
    body(6, 15, 8, 20, SILVER)
    body(5, 19, 7, 21, SHADE)
    dot(4, 21 + bob, SHADE)

    # Helmet shell, dark outline, reflective visor.
    body(12, 4, 20, 5, INK)
    body(10, 5, 22, 7, INK)
    body(9, 7, 23, 13, INK)
    body(10, 13, 22, 15, INK)
    body(11, 5, 21, 7, WHITE)
    body(10, 7, 22, 12, WHITE)
    body(11, 12, 21, 14, SILVER)
    body(12, 7, 21, 12, VISOR)
    body(13, 8, 17, 9, HIGHLIGHT)
    dot(18, 8 + bob, ACCENT)
    body(13, 12, 19, 14, SHADE)

    # Suit, chest panel, articulated legs, and boots.
    body(11, 15, 21, 23, INK)
    body(12, 15, 20, 22, WHITE)
    body(13, 20, 19, 23, SILVER)
    body(14, 16, 18, 19, SHADE)
    body(15, 17, 17, 18, ACCENT)
    body(11, 22, 15, 27, INK)
    body(17, 22, 21, 27, INK)
    body(12, 22, 14, 26, SILVER)
    body(18, 22, 20, 26, SILVER)
    body(10, 26, 15, 28, SHADE)
    body(17, 26, 22, 28, SHADE)

    # Left arm stays by the torso; the right hand waves.
    body(8, 16, 12, 19, INK)
    body(8, 17, 11, 20, WHITE)
    body(7, 19, 10, 22, INK)
    body(8, 20, 10, 22, SILVER)
    body(20, 16 + arm, 24, 19 + arm, INK)
    body(21, 17 + arm, 24, 19 + arm, WHITE)
    body(23, 13 + arm, 26, 18 + arm, INK)
    body(24, 14 + arm, 26, 17 + arm, SILVER)
    body(24, 12 + arm, 27, 15 + arm, WHITE)

    return [
        [grid[y // SCALE][x // SCALE] for x in range(SIZE * SCALE)]
        for y in range(SIZE * SCALE)
    ]


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temporary:
        temp = Path(temporary)
        for index in range(FRAMES):
            png(temp / f"frame_{index:02d}.png", frame(index))
        subprocess.run(
            [
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                "-framerate", "8", "-i", str(temp / "frame_%02d.png"),
                "-filter_complex", "[0:v]split[a][b];[a]palettegen=reserve_transparent=1[p];[b][p]paletteuse=alpha_threshold=128",
                "-loop", "0", str(OUTPUT),
            ],
            check=True,
        )
    print(f"Generated {OUTPUT} ({OUTPUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
