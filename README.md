# Lighting, Rendering and Colour

**Lighting, render-engine and colour-management expertise for 3D: three-point and cinematic recipes, ratios, HDRI, Cycles/EEVEE/Unreal, noise and colour.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(3D lighting). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Scripts tested against Blender 5.2 LTS. Rules of thumb are starting points — judge by eye.

## What's inside

```
lighting-rendering-color/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/color-management.md` | Colour management (Blender 5.x, checked December 2026) |
| `references/compositing.md` | Compositing and passes |
| `references/engines.md` | Engines, sampling and denoising |
| `references/lighting-recipes.md` | Lighting recipes |
| `references/sources.md` | Sources |

| Script | What it does |
|---|---|
| `scripts/color_setup.py` | Set colour management by intent: photoreal, product, aces, npr, check. |
| `scripts/exposure_calc.py` | Exposure maths: EV from aperture/shutter/ISO, stop differences, shutter angle <-> exposure time. |
| `scripts/lighting_ratio.py` | Lighting ratios: ratio <-> stops, and fill/rim power from the key with inverse-square correction. |
| `scripts/three_point_light.py` | Build a three-point area-light rig (key, fill, rim) around a target, relative to the camera. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/lighting-rendering-color ~/.claude/skills/lighting-rendering-color
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/lighting-rendering-color .claude/skills/lighting-rendering-color
```

**Claude.ai / Claude desktop app**: download [`dist/lighting-rendering-color.skill`](dist/lighting-rendering-color.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Light this product like a studio packshot.

> My Cycles render is noisy and slow — fix it.

> AgX, ACES or Khronos PBR Neutral for this car render?

> Make this night city scene moody and cinematic.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
