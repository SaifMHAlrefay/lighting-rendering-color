#!/usr/bin/env python3
"""Exposure maths: EV from aperture/shutter/ISO, stop differences, shutter angle <-> exposure time.

    python exposure_calc.py --fnumber 2.8 --shutter 1/50 --iso 400
    python exposure_calc.py --angle 180 --fps 24
    python exposure_calc.py --selftest
EV100 = log2(N^2 / t) - log2(ISO/100). Blender's Exposure slider is in stops (+1 = twice as bright).
"""
import argparse
import math
import sys
from fractions import Fraction


def parse_time(s):
    return float(Fraction(s))


def ev100(n, t, iso=100):
    return math.log2(n * n / t) - math.log2(iso / 100)


def shutter_time(angle_deg, fps):
    """Exposure time per frame from shutter angle (180 deg at 24 fps = 1/48 s)."""
    return (angle_deg / 360.0) / fps


def blender_shutter(angle_deg):
    """Blender Motion Blur 'Shutter' value is the fraction of the frame: 180 deg -> 0.5."""
    return angle_deg / 360.0


def stops_between(ev_a, ev_b):
    return ev_b - ev_a


def selftest():
    assert abs(ev100(1, 1) - 0) < 1e-9
    assert abs(ev100(16, 1 / 100) - math.log2(25600)) < 1e-9      # sunny-16 ≈ EV 14.6
    assert abs(ev100(2.8, 1 / 50, 400) - (math.log2(2.8 ** 2 * 50) - 2)) < 1e-9
    assert abs(shutter_time(180, 24) - 1 / 48) < 1e-12 and blender_shutter(90) == 0.25
    print(f"selftest ok: sunny-16 EV100 {ev100(16, 1/100):.2f}; 180 deg @24 fps = 1/48 s; Blender shutter 0.5")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fnumber", type=float)
    ap.add_argument("--shutter", type=str, help="seconds, e.g. 1/50")
    ap.add_argument("--iso", type=float, default=100)
    ap.add_argument("--angle", type=float, help="shutter angle in degrees")
    ap.add_argument("--fps", type=float, default=24)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.fnumber and a.shutter:
        print(f"EV100 = {ev100(a.fnumber, parse_time(a.shutter), a.iso):.2f}")
    if a.angle:
        t = shutter_time(a.angle, a.fps)
        print(f"{a.angle:g} deg at {a.fps:g} fps = 1/{1/t:.0f} s; Blender Motion Blur Shutter = {blender_shutter(a.angle):.3f}")


if __name__ == "__main__":
    sys.exit(main())
