#!/usr/bin/env python3
"""Deterministic engineering & Baseline TIFF 6.0 verification suite."""
import math
import struct


def sdof_transmissibility(r: float, zeta: float) -> float:
    num = 1.0 + (2.0 * zeta * r) ** 2
    den = (1.0 - r ** 2) ** 2 + (2.0 * zeta * r) ** 2
    return math.sqrt(num / den)


def verify_sdof_crossover() -> None:
    r_cross = math.sqrt(2.0)
    for z in [0.02, 0.05, 0.15, 0.35, 0.65]:
        t_val = sdof_transmissibility(r_cross, z)
        assert abs(t_val - 1.0) < 1e-12, f"T mismatch at zeta={z}: {t_val}"


def verify_darcy_weisbach_laminar() -> None:
    for re in [100.0, 500.0, 1200.0, 2100.0]:
        f = 64.0 / re
        assert abs(f * re - 64.0) < 1e-12, f"f*Re mismatch at Re={re}"


def build_minimal_tiff_ifd(dpi: int = 300) -> bytes:
    header = struct.pack("<2sHI", b"II", 42, 8)
    tag_xres = struct.pack("<HHII", 282, 5, 1, 26)
    rational_300 = struct.pack("<II", dpi, 1)
    return header + struct.pack("<H", 1) + tag_xres + struct.pack("<I", 0) + rational_300


def verify_tiff_header_and_dpi() -> None:
    buf = build_minimal_tiff_ifd(300)
    assert buf[:4] == bytes.fromhex("49492A00"), "Invalid Little-Endian TIFF magic"
    tag, dtype, count, val_off = struct.unpack("<HHII", buf[10:22])
    assert (tag, dtype, count) == (282, 5, 1), "Unexpected IFD Tag 282 entry"
    num, den = struct.unpack("<II", buf[val_off : val_off + 8])
    assert num == 300 and den == 1 and (num / den) == 300.0, "DPI mismatch"


if __name__ == "__main__":
    verify_sdof_crossover()
    verify_darcy_weisbach_laminar()
    verify_tiff_header_and_dpi()
    print("[PASS] All deterministic engineering invariants verified.")
