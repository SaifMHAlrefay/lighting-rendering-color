#!/usr/bin/env python3
"""Lighting ratios: ratio <-> stops, and fill/rim power from the key with inverse-square correction.

    python lighting_ratio.py --key 400 --ratio 4 --key-dist 2 --fill-dist 3 --rim-stops 1 --rim-dist 2.5
    python lighting_ratio.py --selftest
Ratio here = key illuminance : fill illuminance at the subject (2:1 = 1 stop, 4:1 = 2 stops).
"""
import argparse
import math
import sys


def ratio_to_stops(ratio):
    return math.log2(ratio)


def stops_to_ratio(stops):
    return 2 ** stops


def power_for_illuminance_ratio(key_power, ratio, key_dist, other_dist):
    """Power for another light so its illuminance at the subject is key/ratio (same light type/size)."""
    return key_power / ratio * (other_dist / key_dist) ** 2


def plan(key_power, ratio, key_dist, fill_dist, rim_stops, rim_dist):
    fill = power_for_illuminance_ratio(key_power, ratio, key_dist, fill_dist)
    rim = power_for_illuminance_ratio(key_power, 1 / stops_to_ratio(rim_stops), key_dist, rim_dist)
    return {"key_W": key_power, "fill_W": round(fill, 1), "rim_W": round(rim, 1),
            "ratio": f"{ratio:g}:1 ({ratio_to_stops(ratio):.2f} stops)"}


def selftest():
    assert abs(ratio_to_stops(4) - 2) < 1e-12 and stops_to_ratio(3) == 8
    p = plan(400, 4, 2, 2, 1, 2)
    assert p["fill_W"] == 100.0 and p["rim_W"] == 800.0, p
    p2 = plan(400, 2, 2, 4, 0, 2)
    assert p2["fill_W"] == 800.0, p2          # twice as far -> 4x power for the same illuminance
    print("selftest ok: 4:1 = 2 stops; fill 100 W, rim +1 stop 800 W; distance doubling -> 4x power")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--key", type=float, default=500, help="key light power (W)")
    ap.add_argument("--ratio", type=float, default=2, help="key:fill ratio, e.g. 2, 4, 8")
    ap.add_argument("--key-dist", type=float, default=2.0)
    ap.add_argument("--fill-dist", type=float, default=2.0)
    ap.add_argument("--rim-stops", type=float, default=1.0, help="rim brighter than key by N stops")
    ap.add_argument("--rim-dist", type=float, default=2.0)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    print(plan(a.key, a.ratio, a.key_dist, a.fill_dist, a.rim_stops, a.rim_dist))


if __name__ == "__main__":
    sys.exit(main())
