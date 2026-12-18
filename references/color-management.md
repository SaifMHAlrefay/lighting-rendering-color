# Colour management (Blender 5.x, checked December 2026)

## The idea
Render in a linear **scene-referred** working space; the **view transform** maps the huge scene
range to the display. Colour picks and textures must be tagged correctly (colour maps sRGB;
normal/roughness/metallic/height **Non-Color**).

## View transforms in Blender 5.2/5.3

| View | Use |
|---|---|
| **AgX** (default since 4.0) | General photoreal; graceful highlight roll-off; desaturates very bright colours like film/cameras. Looks: `AgX - Base Contrast`, `- Medium High/High/Very High Contrast`, `- Punchy`, `- Greyscale`, lower-contrast variants |
| ACES 1.3 / ACES 2.0 (5.0+) | Matching an ACES pipeline (VFX, Unreal, Resolve); ACEScg working space available |
| Khronos PBR Neutral | Product, e-commerce, brand colours that must stay true |
| Standard | Data, UI, NPR/toon, textures — clips highlights for photoreal |
| Filmic | Deprecated; only for matching old projects |
| False Color | Exposure check (not for output) |

## Practical rules
- Never use Standard for photoreal renders.
- Grade with view transform + look + exposure first; compositor/Resolve after.
- Output: 8-bit PNG/JPEG for web (display-referred); 16-bit or EXR (scene-linear) for compositing.
- Video for social: sRGB/Rec.709 display; check gamma on phone.
- HDR delivery (Rec.2100 PQ/HLG) exists since 5.0 — only when the platform and display support it.
- 5.3 Projects can lock an OCIO config (default, ACES 1.3, ACES 2.0, custom) for a whole project.

## Matching Unreal
Unreal's default tone mapping is ACES-based (filmic); for matched looks across Blender and Unreal
use ACES views or match by reference stills, not numbers alone.
