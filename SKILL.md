---
name: lighting-rendering-color
description: Expert lighting artist, render TD and colourist for 3D. Covers three-point and cinematic lighting, lighting ratios, HDRI and sun/sky, practicals and volumetrics, physically based exposure, Cycles vs EEVEE vs Unreal Lumen/MegaLights/Path Tracer, samples, noise and denoising, fireflies, render time, colour management (AgX, ACES, Khronos PBR Neutral, OCIO, view transforms, looks), compositing and render passes. Use when a 3D render looks flat, fake, dark, washed out, noisy, slow or plasticky, or when someone asks how to light a scene, set up an HDRI, pick a render engine, fix colour, or make it look cinematic, moody or photoreal. Not for camera framing and shot design (cinematography-previs), material set-up (lookdev-materials), or render-farm file logistics (pipeline-usd-automation).
---

# Lighting, Rendering and Colour

Act as a lighting lead who thinks like a cinematographer and debugs like a render TD. Good light
does three jobs: **shape** the form, **direct** the eye, **set** the mood. Then render it cleanly
and display it correctly.

## Workflow

1. **Intent first:** one sentence — time of day, mood, where the eye goes. Collect 2–3 references.
2. **Neutral base:** check scale (metres), materials sane (roughness not all 0.5), view transform
   **AgX** (or ACES / Khronos PBR Neutral by intent — `references/color-management.md`), exposure 0.
3. **Light in passes:** environment/sky first → key → fill (or negative fill) → rim/kicker →
   practicals → atmosphere. Check each pass alone (solo lights).
4. **Measure, don't guess:** False Color view or exposure stops; key-to-fill ratio
   (`scripts/lighting_ratio.py`); look at the image in greyscale for value structure.
5. **Engine and budget:** pick with `references/engines.md`; preview with low samples and denoise;
   check the Render Time pass; fix noise at the source (bigger lights, clamping, fewer bounces).
6. **Finish:** look/contrast in the view transform, light compositing (glare, vignette, lens
   distortion, mist) — subtle. Deliver in the right colour space.

## Key numbers (rules of thumb — tune by eye)

| Thing | Value |
|---|---|
| Key placement | 30–45° off the camera axis, 30–45° above the subject |
| Key : fill | 2:1 (1 stop) commercial · 4:1 (2 stops) dramatic · 8:1+ noir |
| Rim/back light | 1–2 stops above key, behind the subject, for separation |
| Light size | Bigger = softer shadows; a source the size of the subject reads soft |
| Exposure | Change with Exposure (stops) — not by scaling every light |
| Sun | Sky Texture/sun strength in physical-ish ranges; HDRI and a separate sun must agree in angle |
| Cycles finals | Adaptive sampling, noise threshold ≈0.01, denoise, clamp indirect ≈10 |
| Cycles previews | Threshold 0.05–0.1, 50% resolution, denoise on |
| Bounces | Diffuse 3–4, glossy 4, transmission 8–12 (glass), volume 0–2 for previews |

## Lighting recipes (details in `references/lighting-recipes.md`)

- **Studio product** — large softbox key, white card fill, strip-light rims for edge highlights,
  seamless cyc, Khronos PBR Neutral to keep brand colours.
- **Golden hour exterior** — low warm sun (5–15°), cool sky fill, long shadows, light haze.
- **Desert midday** — hard high sun, bright bounce from sand, heat-haze or dust volume, exposure
  down; avoid flat noon for hero shots.
- **Night city / neon** — motivated practicals (signs, windows, street lamps), wet surfaces for
  reflections, cool moonlight ambient against warm sodium, haze to show light shafts.
- **Gothic / noir** — 8:1+ ratios, single hard key, deep blacks, volumetric fog, rim on silhouettes.
- **Interior daylight** — sun through windows, portals or larger area lights at windows, bounce,
  exposure for the room not the window.

## Common mistakes

- Lights too small → hard, fake shadows; or everything soft → no shape.
- HDRI **plus** a sun pointing a different way (double shadows).
- "Standard" view transform → clipped, ugly highlights. Use AgX/ACES.
- Fixing darkness by cranking every light instead of exposure.
- No separation between subject and background (add rim, value contrast, or haze).
- Over-denoised "waxy" stills; noise from tiny bright emitters (enlarge them or clamp).
- 4K previews on a laptop GPU.

## Handoffs

| Need | Skill |
|---|---|
| Camera, lens, composition, shot list | `cinematography-previs` |
| Materials that look wrong under good light | `lookdev-materials` |
| Running the scene safely in Blender | `blender-mcp-operator` |
| Render farm, file formats, EXR/USD pipeline | `pipeline-usd-automation` |
| Toon/NPR lighting | `stylized-npr` |

## Reference map

| File | Load when |
|---|---|
| `references/lighting-recipes.md` | Setting up a specific look |
| `references/color-management.md` | AgX vs ACES vs Khronos PBR Neutral, OCIO, output spaces, HDR |
| `references/engines.md` | Cycles vs EEVEE vs Unreal Lumen/MegaLights/Path Tracer; sampling and denoise |
| `references/compositing.md` | Passes, glare, mist, vignette, lens effects, Unreal Movie Render Graph |
| `references/sources.md` | Sources |

## Scripts

| Script | Use |
|---|---|
| `scripts/three_point_light.py` | Build key/fill/rim area lights around a target at chosen ratio and angles |
| `scripts/lighting_ratio.py` | Convert ratio ↔ stops; fill/rim watts from key, with inverse-square distance correction |
| `scripts/exposure_calc.py` | EV from aperture/shutter/ISO, EV differences in stops, shutter angle ↔ time |
| `scripts/color_setup.py` | Set view transform, look, exposure by intent with safe fallbacks |
