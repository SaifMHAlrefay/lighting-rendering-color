#!/usr/bin/env python3
"""Set colour management by intent: photoreal, product, aces, npr, check.

In Blender:  ns = {}; exec(open(PATH).read(), ns); ns["color_setup"]("product", exposure=0.0)
Check:       python color_setup.py --selftest
"""
import sys

try:
    import bpy
except ImportError:
    bpy = None

INTENTS = {
    "photoreal": [("AgX", "AgX - Base Contrast"), ("AgX", "None"), ("Filmic", "None")],
    "punchy": [("AgX", "AgX - Punchy"), ("AgX", "AgX - High Contrast")],
    "product": [("Khronos PBR Neutral", "None"), ("AgX", "AgX - Base Contrast")],
    "aces": [("ACES 2.0", "None"), ("ACES 1.3", "None"), ("AgX", "None")],
    "npr": [("Standard", "None")],
    "check": [("False Color", "None")],
}


def candidates(intent):
    if intent not in INTENTS:
        raise ValueError(f"intent must be one of {sorted(INTENTS)}")
    return INTENTS[intent]


def color_setup(intent="photoreal", exposure=0.0, gamma=1.0, scene=None):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    vs = (scene or bpy.context.scene).view_settings
    last = None
    for view, look in candidates(intent):
        try:
            vs.view_transform = view
            vs.look = look
            vs.exposure, vs.gamma = exposure, gamma
            return {"view": vs.view_transform, "look": vs.look, "exposure": vs.exposure}
        except (TypeError, ValueError) as e:
            last = e
    raise RuntimeError(f"no view transform available for {intent}: {last}")


def selftest():
    assert candidates("product")[0][0] == "Khronos PBR Neutral"
    try:
        candidates("bogus")
        raise AssertionError
    except ValueError:
        pass
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    assert color_setup("product")["view"] == "Khronos PBR Neutral"
    r = color_setup("punchy", exposure=0.5)
    assert r["look"] == "AgX - Punchy" and r["exposure"] == 0.5
    assert color_setup("aces")["view"].startswith("ACES")
    print("selftest ok: product -> Khronos PBR Neutral, punchy -> AgX Punchy, aces -> ACES — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        print(color_setup(sys.argv[-1] if len(sys.argv) > 1 else "photoreal"))
