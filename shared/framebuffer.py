"""Shared framebuffer geometry for Throw A Way Games."""
from __future__ import annotations

WIDTH = 128
HEIGHT = 160
CHANNELS = 3
RGB888_BYTE_LENGTH = WIDTH * HEIGHT * CHANNELS

MAIN_WIDTH = 128
MAIN_HEIGHT = 128
MAIN_X = 0
MAIN_Y = 0

LOWER_WIDTH = 64
LOWER_HEIGHT = 32
LOWER_X = 0
LOWER_Y = 128

UNUSED_LOWER_X = 64
UNUSED_LOWER_Y = 128
UNUSED_LOWER_WIDTH = 64
UNUSED_LOWER_HEIGHT = 32


def new_frame(fill: tuple[int, int, int] = (0, 0, 0)) -> bytearray:
    """Return a full 128x160 RGB888 framebuffer."""
    if (
        type(fill) is not tuple
        or len(fill) != 3
        or any(type(channel) is not int or not 0 <= channel <= 255 for channel in fill)
    ):
        raise ValueError("fill must be an RGB tuple of exact integers 0..255")
    return bytearray(fill * (WIDTH * HEIGHT))


def validate_frame(frame: bytes | bytearray) -> None:
    """Raise when a frame does not satisfy the shared packed framebuffer contract."""
    if type(frame) not in (bytes, bytearray):
        raise TypeError("frame must be exact bytes or bytearray")
    if len(frame) != RGB888_BYTE_LENGTH:
        raise ValueError(f"frame must contain exactly {RGB888_BYTE_LENGTH} bytes")


def clear_unused_lower_right(frame: bytearray) -> None:
    """Force the unverified lower-right packed region to black."""
    validate_frame(frame)
    for y in range(UNUSED_LOWER_Y, UNUSED_LOWER_Y + UNUSED_LOWER_HEIGHT):
        start = (y * WIDTH + UNUSED_LOWER_X) * CHANNELS
        end = start + UNUSED_LOWER_WIDTH * CHANNELS
        frame[start:end] = bytes(UNUSED_LOWER_WIDTH * CHANNELS)
