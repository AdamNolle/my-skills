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
- **Keep dynamic range unclipped + add living structure:** Preserve negative space inside shadows, layer **animated topographic elevation contours** (`Math.sin(height * 18 - t * 2.4)`), **shallow-water wave PDE ripples**, and **traveling specular sweeps** so every ASCII scene breathes and moves gracefully.

## 3. Deterministic Multi-Physics Engines (Water, Air, Fire/Smoke & Soft Body)

HyperFrames spawns multiple out-of-order browser workers during capture, so **physics must be 100% deterministic at any arbitrary seek time `t`**: step each lightweight solver once at startup into `Float32Array` snapshots (`30Hz`, total cost ~5–25 ms), then sample/interpolate between frames `s0` and `s1` inside `renderAt(t)`.

- **Shallow-Water Wave PDE (`240×135` @ `30Hz`):**
  - Integrate `h_next = (2*h - h_prev + c² * laplacian(h)) * damp` with scripted beat droplet impulses and reflective edges.
  - **Crucial:** Bilinearly interpolate *both* surface height `h` and gradients `(gx, gy)` across the 4 neighboring grid cells so `960×540` specular Fresnel glints (`pow(max(0, dot(N, H)), 16)`) render completely silky without square grid faceting.
- **Aerodynamic Air & Kármán Vortex Particles (`1,400+` tracers):**
  - Advect particles (`RK2`) through divergence-free potential flow around a cylinder obstacle plus alternating shed Kármán eddies downstream.
  - Stamp 4-step velocity motion trails into the `256×110` symmetric ASCII density grid so air streamlines and trailing vortices read vividly in phosphor green `#00ff00`.
- **Fire & Smoke Buoyancy Convection (`144×81` Semi-Lagrangian PDE):**
  - Pre-warm 60 ticks so a rolling plume already fills frame 0. Step upward thermal buoyancy (`F_y = heat * 1.45 + smoke * 0.42`), multi-frequency curl turbulence, Laplacian cooling (`0.946`), and smoke soot conversion.
  - Quantize across a 7-stop Obsidian → Slate Smoke → Cherry (`#ec5a2b`) → Solar Amber → Incandescent Ivory IGN ramp, layered with rising symmetric-ASCII sparks.
- **Hard & Soft-Body Coupling (`9×7` Spring-Mass Lattice + Rigid Impulsers):**
  - Integrate structural, shear, and bend Hooke springs + viscous damping (`8` substeps per tick) interacting via elastic impulse collisions with rotating faceted rigid blocks/spheres and a floor plane.
  - Render soft-body metaball contours + compression strain heatmap quantized in World B IGN alongside crisp `1.5px` vector spring joints.

## 4. Authentic `adamnolle.com` CRT Hardware

- Light archival `#f0f0f0` with subtle `4px` horizontal scanline texture (`rgba(0,0,0,0.028)`).
- One authoritative `#000000` CRT chassis (`border: 2px solid #000000; box-shadow: 14px 14px 0 rgba(0,0,0,0.18)`), square `#00ff00` power LED, and triple horizontal hairline rules.
- Pair clean **Instrument Serif** / **Archivo** headings with crisp `JetBrains Mono` command telemetry (avoid clunky ASCII block-letter banners) and a live 2×2 multi-physics telemetry quad or split IGN/ASCII viewport inside the CRT glass, `steps(N)` prompt typing, Braille spinner + progress meter, and `#00ff00` primary / `#ffffff` outlined secondary actions.
