#!/usr/bin/env python3
"""Build a three-point area-light rig (key, fill, rim) around a target, relative to the camera.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["three_point"](target="Car", ratio=4, key_power=800, key_az=40, key_el=35, distance=4)
Creates collection "Lighting_3pt" (replaces a previous one it made). Check: python three_point_light.py --selftest
"""
import math
import sys

try:
    import bpy
    from mathutils import Vector
except ImportError:
    bpy = None


def place(target, cam_dir_xy, az_deg, el_deg, dist):
    """Point on a sphere around target: azimuth measured from the camera direction (towards the
    camera = 0 deg, positive = camera-left when viewed from the camera), elevation above horizon."""
    cx, cy = cam_dir_xy
    base = math.atan2(cy, cx)
    a, e = base + math.radians(az_deg), math.radians(el_deg)
    return (target[0] + dist * math.cos(e) * math.cos(a),
            target[1] + dist * math.cos(e) * math.sin(a),
            target[2] + dist * math.sin(e))


def three_point(target=None, ratio=2.0, key_power=500.0, key_az=40.0, key_el=35.0, distance=3.0,
                rim_stops=1.0, size=None, warm_key=True):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    bpy.context.view_layer.update()
    sc = bpy.context.scene
    tobj = sc.objects.get(target) if isinstance(target, str) else target
    tpos = tuple(tobj.matrix_world.translation) if tobj else (0.0, 0.0, 0.0)
    cam = sc.camera
    cdir = ((cam.matrix_world.translation.x - tpos[0], cam.matrix_world.translation.y - tpos[1])
            if cam else (0.0, -1.0))
    if abs(cdir[0]) + abs(cdir[1]) < 1e-6:
        cdir = (0.0, -1.0)
    col = bpy.data.collections.get("Lighting_3pt")
    if col:
        for ob in list(col.objects):
            data = ob.data
            bpy.data.objects.remove(ob)
            if data and data.users == 0:
                bpy.data.lights.remove(data)
    else:
        col = bpy.data.collections.new("Lighting_3pt")
        sc.collection.children.link(col)
    size = size or max(0.5, distance * 0.5)
    rim_power = key_power * (2 ** rim_stops)
    spec = [("Key", key_az, key_el, key_power, size, (1.0, 0.93, 0.85) if warm_key else (1, 1, 1)),
            ("Fill", -key_az - 20, key_el * 0.5, key_power / ratio, size * 1.5, (0.9, 0.95, 1.0)),
            ("Rim", 180 - key_az * 0.5, key_el + 10, rim_power, size * 0.5, (1, 1, 1))]
    made = []
    for name, az, el, pw, sz, colr in spec:
        ld = bpy.data.lights.new(f"3pt_{name}", "AREA")
        ld.energy, ld.size, ld.color = pw, sz, colr
        ob = bpy.data.objects.new(f"3pt_{name}", ld)
        col.objects.link(ob)
        ob.location = place(tpos, cdir, az, el, distance)
        ob.rotation_euler = (Vector(tpos) - ob.location).to_track_quat("-Z", "Y").to_euler()
        made.append({"name": ob.name, "W": round(pw, 1), "loc": [round(v, 2) for v in ob.location]})
    return {"collection": col.name, "lights": made, "ratio": f"{ratio:g}:1"}


def selftest():
    p = place((0, 0, 0), (0, -1), 0, 0, 2)
    assert abs(p[0]) < 1e-9 and abs(p[1] + 2) < 1e-9 and abs(p[2]) < 1e-9     # towards camera
    p = place((0, 0, 0), (0, -1), 0, 90, 2)
    assert abs(p[2] - 2) < 1e-9
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    r = three_point("Cube", ratio=4, key_power=400)
    r = three_point("Cube", ratio=4, key_power=400)            # idempotent: replaces its own rig
    lights = [o for o in bpy.data.collections["Lighting_3pt"].objects]
    assert len(lights) == 3, lights
    w = {o.name: o.data.energy for o in lights}
    assert w["3pt_Fill"] == 100 and w["3pt_Rim"] == 800, w
    print("selftest ok: key 400 W, fill 100 W (4:1), rim 800 W; rerun replaces rig — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        print(three_point())
