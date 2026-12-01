# YouTube & Product Video Graphics (Graphs, Glyphs & Motion Systems)

An add-on system for producing high-retention **YouTube essays, product launch films, benchmark comparisons, and developer walkthroughs** in the `adamnolle.com` (CRT Archival) and `webworldwide.online` (Cobalt Paper) aesthetic.

## 1. Publication-Grade Animated Graphs & Charts

Every chart follows Apple HIG clarity and Swiss typographic restraint—no boxy Excel gridlines, tiny angled tick labels, or default library chrome.

### Spline Line & IGN-Dithered Area Charts
- **Smooth data topology:** Fit a monotone cubic Bezier or Catmull-Rom path through `(x_i, y_i)` control points in a viewBox-aligned `<svg>` (`vector-effect="non-scaling-stroke"`).
- **Line-draw entrance:** Measure exact `path.getTotalLength()` at startup, set `strokeDasharray = L`, and tween `strokeDashoffset: L → 0` over `0.9s–1.4s` (`power3.out`).
- **IGN area fill (Signature Look):** Instead of generic linear transparency gradients under the curve, fill the under-curve region on a paired `960×540` canvas using Interleaved Gradient Noise across 5 sky/phosphor stops fading cleanly into `--paper` or `--void`.
- **Tabular live tracking dot + readout pill:** Sync a glowing tracking node `(px, py)` at `path.getPointAtLength(progress * L)` with `font-variant-numeric: tabular-nums` readout pills so numbers never jitter horizontally.

### Bar Comparisons & Benchmark Deltas
- Keep to **2–5 primary bars max** at `>= 28px` labels (1080p readable on mobile YouTube!).
- Anchor bars to one clean `2px` baseline rule; animate `scaleX` or `scaleY` with staggered `0.08s` offsets (`power4.out`).
- Highlight the winning bar in `--cherry` (`#ec5a2b` / `#b04708` for small text on `#eef3fb`) or `--phosphor` (`#00ff00` on dark CRT) and muted secondary bars in translucent cobalt/slate.

### Node-Edge Architecture & Dataflow Diagrams
- Build crisp rectilinear or large-radius orthogonal SVG connectors (`stroke-width: 2`, muted `rgba(14,41,96,0.28)` or `rgba(0,255,0,0.32)`).
- Drive **travelling signal pulses** along the path deterministically inside `renderAt(t)` via `path.getPointAtLength(((t * speed + offset) % 1) * L)` with high-contrast core markers—avoiding cheesy bouncing arrows.

## 2. Custom Optical Glyphs & Vector Marks

- **Unified stroke & grid grammar:** Draw custom glyphs (compass crosshairs, waveform bars, status dots, lock/shield/bolt marks, directional chevrons, aperture ticks) on an integer `24×24` or `32×32` viewBox with uniform `1.75px–2px` stroke weights, sharp square caps in World A CRT or crisp geometric joins in World B Cobalt.
- **Kinetic reticle & callout pins:** Reveal zoomed UI regions using subtle thin corner brackets (`14px` arms, `1.5px` stroke) + a single dotted leader line to an editorial `Archivo` / `JetBrains Mono` badge—zero thick neon glow boxes.
- **Spinner & telemetry glyphs:** Animate Braille spinners (`"⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"`) deterministically via `BRAILLE[Math.floor(t * 12) % BRAILLE.length]` inside `renderAt(t)`.

## 3. YouTube & Product Storytelling Building Blocks

- **0–3s Hook Frame:** Open mid-motion with a bold `150px–184px` Instrument Serif + italic Cherry/Phosphor thesis paired against an active IGN/ASCII visual—no slow fade-in from black or logo bumper before value.
- **Chapter Transition Cards:** Use asymmetric IGN halftone curtain wipes (`340ms`) or vertical rule expansions (`scaleY` / `scaleX`) rather than generic cross-dissolves.
- **Product UI Spotlight (Deference + Depth):** Stage app mockups or terminals inside a dark/archival frame (`box-shadow: 14px 14px 0 rgba(0,0,0,0.18)` or subtle `0 24px 60px rgba(14,41,96,0.16)`), spotlighting **one** cursor target or command at a time with smooth `1.0 → 1.18` zoom-pan keyframes.
- **Lower-Third & Comparison Splits:** Keep lower-thirds anchored to the main `left: 120px` optical rail, max 2 short lines (speaker/feature name in `Instrument Serif` or bold `Archivo` + role/metric in `JetBrains Mono`).
- **High-CTR `1280×720` Thumbnail Companion (`thumbnail.html`):** Compose in `1280×720` sharing the hero color world and visual signature (max **3–4 words** at `>= 132px` Instrument Serif, zero clutter), exported cleanly as high-quality JPEG/PNG.
