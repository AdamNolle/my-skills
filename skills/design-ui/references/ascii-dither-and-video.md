# ASCII, Ordered Dithering, Terminals, and Video Composition

Procedural ASCII fields, dithering, hardware CRT terminals, and authored HTML/GSAP videos should feel like gallery-grade cinema—never cheap templates, HUD clutter, or chunky retro sprites. Let generous negative space, restrained editorial typography, high-density ASCII, and fine-pitch dithering do the work.

## 1. Anti-clutter & typographic restraint

- **Kill template chrome:** Never wrap entire videos in persistent rectangle borders, four-corner HUD telemetry (`FPS`, `ACT 01 / 05`), or self-referential spec tables (`Typeface: Instrument Serif`, `Grid: 8×8`) unless the subject is genuinely a diagnostic monitor. Every word on screen must earn its pixels.
- **Monumental scale + quiet metadata:** Pair large **Instrument Serif** headlines (`140px–190px` on 1080p, `line-height: 0.90`, negative tracking `-0.02em`) with a single quiet **Archivo** line (`18px–22px`, uppercase condensed or clean sentence case) and abundant breathing room.
- **No cartoon box stacking:** Reserve crisp brutalist borders and offset shadows (`box-shadow: 10px 10px 0`) for the primary hardware frame (such as an `adamnolle.com` CRT bezel), not every small badge, label, and footer caption.
- **Editorial line-mask reveals:** Wrap each display line in an `overflow: hidden` container and animate `yPercent: 106 → 0` with `0.10s` stagger (`power4.out`) plus `scaleX: 0 → 1` rule draws.

## 2. Signature color worlds (`adamnolle.com` & `webworldwide.online`)

Keep each scene committed to **one cohesive color world**:

- **World A — CRT Hardware (`adamnolle.com`):** `#f0f0f0` archival scanline paper, `#070707` void, `#000000` CRT screen, `#e6e6e6` crisp ink, `#00ff00` phosphor green (with deep `#1a8c2a` / `#0b3b14` mid-shadow ramp inside 3D ASCII, and `#207718` on light paper).
- **World B — Cobalt Sky & Navy Ink (`webworldwide.online`):** `#eef3fb` warm paper, `#1e68f0` / `#1450c8` / `#a8c8f0` cobalt sky tones, `#0e2960` deep blueprint navy ink, and restrained `#ec5a2b` cherry for a single italic word or specular grazing rim.

Never bleed `#00ff00` CRT phosphor across `#1e68f0` cobalt sky scenes, and keep display typography crisp vector text on its own plane.

## 3. High-quality fine-pitch dithering (`960×540` IGN + Bayer)

Coarse `4×4` pixel blocks (`480×270`) and small `4×4`/`8×8` repeating checkerboards look cheap on smooth 3D curves. For printmaking-grade dithering on 1080p:

- **Render at `960×540` (`2×2` screen pixels) or native `1920×1080` (`1×1`):** Upscale with `imageSmoothingEnabled = false` and `image-rendering: pixelated` so dots stay crisp without coarse stair-stepping, while `2×2` cells survive H.264 4:2:0 encoding cleanly.
- **Prefer Interleaved Gradient Noise (IGN) or 16×16 Bayer over small checkerboards:** IGN eliminates repetitive tartan/plaid patterns across smooth gradients and 3D spheres:

```js
// Spatial Interleaved Gradient Noise (Jimenez 2014) in [0, 1)
function ign(x, y) {
  const f = 52.9829189 * ((0.06711056 * x + 0.00583715 * y) % 1);
  return f - Math.floor(f);
}

// Smooth multi-stop quantization across N discrete palette tones
function ditherStop(scalar, x, y, palette) {
  const n = palette.length - 1;
  const scaled = Math.max(0, Math.min(1, scalar)) * n;
  const base = Math.floor(scaled);
  const frac = scaled - base;
  return frac > ign(x, y) ? palette[Math.min(n, base + 1)] : palette[base];
}
```

- **Use 5–7 perceptually graded stops** per world (e.g. `#091c45 → #0e2960 → #1450c8 → #1e68f0 → #72a9f7 → #dce9fc → #ffffff`) instead of harsh 3-color primary jumps.
- **Temporal coherence:** Modulate light, 3D geometry, or wave phase smoothly—never re-seed random noise per frame.

## 4. Hyper-dense ASCII motion (`180–240` columns)

Sparse 80-column ASCII looks blocky in 1080p video. Treat ASCII as silkscreen micro-typography:

- **Grid density:** Target **`200–240` columns × `76–92` rows** (`8px–10px` monospace, tight line-height `1.04`) on full-bleed 1080p canvases so curved silhouettes, continents, and shadows render with photographic smoothness.
- **68-character calibrated luminance ramp:**

```js
const RAMP_68 = " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$";
```

- **Lighting & depth:** Combine Lambertian diffuse, Fresnel grazing rim, and soft ambient occlusion inside the 3D shader so dense glyphs sculpt real volume.

## 5. Hardware CRT terminals (`adamnolle.com`)

Give the terminal generous negative space around one authoritative `#000000` CRT bezel (`border: 2px solid #000000; box-shadow: 12px 12px 0 rgba(0,0,0,0.18)` on `#f0f0f0`):

- Square `#00ff00` power LED + triple hairline header rules + subtle CRT scanlines.
- Vertical CRT power-on aperture sweep (`0.22s`), live dense spinning ASCII globe inside the CRT glass, `steps(N)` deterministic command typing, Braille spinner + dithered block progress bar, and crisp brutalist action buttons (`#00ff00` primary + `#ffffff` outline secondary) with tactile press physics.

## 6. Video composition & QA (`skill-video-studio`)

Building on [`aaitor/skill-video-studio`](https://github.com/aaitor/skill-video-studio) (**Playwright** + **HyperFrames** + **FFmpeg**):

- Register paused timeline `window.__timelines["main"]` and drive **all** procedural canvases from one GSAP clock proxy (`tl.to(clock, { t: TOTAL, duration: TOTAL, ease: "none", onUpdate: () => renderAt(clock.t) }, 0)`) so multi-worker rendering is 100% deterministic.
- Master audio to `-16 LUFS`, run `npx hyperframes check`, render `60fps` `--chroma-subsampling 444` master + `yuv420p` web MP4 (`-crf 16`), and visually inspect keyframes and a 1280×720 thumbnail before handoff.
