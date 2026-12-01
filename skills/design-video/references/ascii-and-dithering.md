# High-Density ASCII, Fine-Pitch IGN Dithering, and CRT Hardware

## 1. Fine-Pitch Dithering (`960×540` IGN + 7-Stop Grading)

Render offscreen/canvas buffers at **`960×540` (`2×2` screen pixels at 1080p)** upscaled with `imageSmoothingEnabled = false` and `image-rendering: pixelated`, using **Interleaved Gradient Noise (IGN)** across 6–7 perceptually graded stops:

```js
function ign(x, y) {
  const f = 52.9829189 * ((0.06711056 * x + 0.00583715 * y) % 1);
  return f - Math.floor(f);
}
```

- Grade each color world across **6–7 smooth tonal stops** rather than harsh 3-color jumps.
- Modulate light, 3D SDF/trefoil geometry, or wave phase smoothly over `t`—never unseeded per-frame noise.

## 2. Pretty, Active, High-Density ASCII (`260×112` · Symmetric Ramp + Contours)

Dense ASCII looks cheap when it uses cluttered alphabet-soup ramps (`fjrxnuvcz...`) or clips large surfaces into solid blocks of `$$$$`. To make ASCII look sculptural, alive, and refined:

- **Use a clean symmetric glyph ramp** rather than noisy lowercase/bracket clutter:
  `const RAMP_CLEAN = "  ·.:-=+*#%@";`
- **Target `240–280` columns × `100–116` rows** (`~7px × 9.5px` cells = `25,000–32,000` cells on 1080p) using a **pre-baked offscreen glyph atlas** (`drawImage` per cell across 6–8 tonal colors) for razor-sharp rendering and high throughput.
- **Keep dynamic range unclipped + add living structure:** Preserve negative space inside shadows, layer **animated topographic elevation contours** (`Math.sin(height * 18 - t * 2.4)`), **z-buffered 3D orbital rings/ribbons**, and **traveling specular sweeps** so every ASCII scene breathes and moves gracefully.

## 3. Authentic `adamnolle.com` CRT Hardware

- Light archival `#f0f0f0` with subtle `4px` horizontal scanline texture (`rgba(0,0,0,0.028)`).
- One authoritative `#000000` CRT chassis (`border: 2px solid #000000; box-shadow: 14px 14px 0 rgba(0,0,0,0.18)`), square `#00ff00` power LED, and triple horizontal hairline rules.
- Vertical CRT power-on aperture sweep (`scaleY: 0.04 → 1`), live high-density ASCII gyroscope inside the glass, `steps(N)` prompt typing, Braille spinner + progress meter, and `#00ff00` primary / `#ffffff` outlined secondary actions with tactile press physics.
