# Lighting recipes

Each recipe: purpose → lights → ratios → atmosphere → view transform → pitfalls.

## 1. Three-point (portrait, character, product baseline)
- Key: area light, size ≈ subject height, 30–45° off camera axis, 30–45° up.
- Fill: opposite side, larger and dimmer (2:1 to 4:1), or a white bounce card; or **negative fill**
  (black card) for drama.
- Rim/back: behind and above, 1–2 stops over the key, narrow spread.
- Background: separate light or gradient so the subject separates in value.

## 2. Studio product / packshot
- Seamless cyc (curved backdrop), large overhead softbox key, two strip lights for edge highlights,
  white cards for fill, black cards to carve form on glossy surfaces.
- Glossy products are lit by **reflections**: design what is reflected (light shapes, cards).
- Khronos PBR Neutral view transform keeps brand colours; AgX desaturates bright saturated colours.

## 3. Automotive studio
- Long strip lights or a large overhead "light ceiling" for continuous reflection lines along the body.
- Low camera near headlight height; black or white cyc; rims with a small kicker.
- See `product-automotive-viz` for car-specific set-ups.

## 4. Exterior — golden hour
- Sun 5–15° elevation, warm (≈3000–4000 K look); sky fill cool; long shadows give depth.
- Add light haze/volume or mist pass for aerial perspective.

## 5. Exterior — desert / Gulf midday
- High hard sun, strong ground bounce; reduce exposure ~1–2 stops vs overcast; add dust/haze for
  depth; shade structures and glass reflections carry the read. Prefer morning/late afternoon for hero.

## 6. Night city / neon
- Practicals first: windows, signage, street lamps, car lights. Many shadowed lights → Unreal
  MegaLights or Cycles light tree.
- Wet ground (low roughness, puddle masks) doubles the light; haze shows beams.
- Colour contrast: warm practicals vs cool moonlight/sky.

## 7. Gothic / noir
- One hard key (moon or lamp), ratios 8:1+, deep shadow, rim on silhouettes, volumetric fog with
  low density and anisotropy for god-rays, sodium-orange practicals against blue moonlight.

## 8. Interior daylight
- Sun + sky through windows; enlarge/portal window lights for faster convergence; exposure for the
  interior; avoid blown windows by grading, not by darkening the room.

## 9. Overcast / soft
- Large uniform sky, low contrast, rely on ambient occlusion and material detail; add a weak
  directional for slight modelling.

## Checks
- Greyscale check: does the value structure read without colour?
- Squint test: is the subject the brightest or highest-contrast area?
- Solo each light: does each have a job?
