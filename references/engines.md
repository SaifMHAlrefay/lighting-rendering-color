# Engines, sampling and denoising

| Engine | Strength | Weakness | Use |
|---|---|---|---|
| Cycles (path tracer) | Accurate GI, glass, caustics-ish, volumes; adaptive sampling; texture cache (5.2) | Slower; noise | Finals, archviz, product, glass |
| EEVEE (Next) | Fast raster + ray-traced effects, good for motion and stylised; Raycast node (5.1); panoramic cams (5.3) | Approximate GI, light leaks, transparency limits | Previews, motion design, NPR, long animations |
| Workbench | Instant | No real lighting | Layout, checks |
| Unreal Lumen | Real-time GI and reflections | Noise/lag at extremes | Games, real-time archviz, previs |
| Unreal MegaLights (5.8 production-ready) | Many shadowed lights | Scalability tuning | Night cities, interiors |
| Unreal Path Tracer | Reference-quality stills | Slow | Final stills, ground truth |

## Cycles noise playbook
1. Adaptive sampling on; threshold 0.01 finals / 0.05–0.1 previews.
2. Denoise: OpenImageDenoise (quality) or OptiX (speed, NVIDIA). Use albedo+normal passes.
3. Fireflies: clamp indirect ≈10 (direct 0 or high), filter glossy ≈0.5–1, disable caustics unless
   needed, bigger lights, avoid tiny super-bright emitters.
4. Light paths: reduce for previews; glass needs transmission bounces (8–12).
5. Many lights: light tree on (default).
6. Big scenes: texture cache (5.2), Simplify texture limit, persistent data for animations.
7. Render Time pass (5.0) shows what is slow.

## EEVEE playbook
- Shadows and ray tracing quality where needed; light probes for indirect; check light leaks;
  increase samples for motion blur and soft shadows.

## Denoising animation
Per-frame denoising can flicker: raise samples in problem areas, use temporal-stable denoising when
available, or render a bit cleaner and denoise in comp.
