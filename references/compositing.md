# Compositing and passes

## Useful passes
Combined, Denoising Data, Mist (depth haze), AO, Cryptomatte (object/material masks), Emission,
Shadow catcher (put objects on photos), Light groups (re-balance lights after render — Cycles).

## Light, subtle finishing
| Effect | Note |
|---|---|
| Glare (Fog Glow/Bloom) | Only on true highlights; threshold above 1.0 scene-linear |
| Lens distortion + slight dispersion | Very small values; sells photography |
| Vignette | Ellipse mask + blur, multiply ~0.8–0.9 |
| Mist pass | Aerial perspective, depth separation |
| Grain | Tiny amount hides banding and over-clean CG |

Blender 5.x moved the scene compositor to node groups (`scene.compositing_node_group`) and 5.3
added a compositor effects stack — script against the version (see `blender-mcp-operator`).

## Light groups (Cycles)
Assign lights to groups, render once, rebalance key/fill/practicals in comp — great for client
revisions on stills.

## Unreal
Movie Render Graph for final frames (anti-aliasing samples, EXR/ProRes, layers; 5.9 adds layered PSD
output and 180° panoramas). Path Tracer for reference stills.
