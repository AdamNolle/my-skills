---
name: design-video
description: Authored, deterministic 60fps HTML/GSAP/FFmpeg motion, YouTube, and product showcase videos uniting CRT hardware (adamnolle.com) and cobalt sky brutalism (webworldwide.online), high-density ASCII, fine-pitch 960x540 IGN dithering, deterministic multi-physics (water, air/particles, fire/smoke, soft/rigid bodies), animated graphs/glyphs, and Apple HIG / WCAG alignment and fit discipline. Built on the HyperFrames/Playwright/FFmpeg pipeline from aaitor/skill-video-studio. Use when creating product launch videos, YouTube explainers/charts, motion studies, terminal/UI walkthroughs, or kinetic ASCII/dither/physics films.
---

# Design Video

Produce gallery-grade, deterministic HTML/GSAP/FFmpeg videos where every frame respects **alignment, optical fit, Human Interface Guidelines (clarity, deference, depth), and restrained typography**. Pairs directly with [`design-ui`](../design-ui/SKILL.md).

## Core craft mandates

1. **Alignment & Fit First (Zero Clipping, Zero Collisions):**
   - Anchor typography to explicit optical grid axes (shared left margins, consistent baseline rhythm, clean `title-safe` padding ≥ 80–120px on 1920×1080).
   - Never let procedural ASCII grids, dithered sculptures, or lens labels collide with text or clip against viewport/card edges.
   - Verify fit empirically via `hyperframes check` (`0` layout issues, `0` clipped text, `0` overlaps) and full-resolution keyframe inspection.
2. **Human Interface & Editorial Restraint (Clarity, Deference, Depth):**
   - **Deference over HUD clutter:** Remove outer frame boxes, corner timecode/FPS watermarks, and self-referential spec tables (`Font: ...`, `Matrix: ...`). Let negative space, monumental Instrument Serif headlines (`140px–188px`), and one quiet Archivo line lead.
   - **WCAG AA/AAA Contrast & Type Floor:** Hold ≥ 4.5:1 contrast on small/body text and ≥ 3:1 on large display type across every animation frame; respect readable 1080p type floors (`≥ 24–28px` for reading copy).
3. **One Cohesive Color World per Scene:**
   - **World A (`adamnolle.com` CRT Hardware):** `#f0f0f0` archival scanline paper, `#050505`/`#000000` CRT screen, `#e8e8e8` ink, `#00ff00` phosphor green (deep `#0e4f1c`/`#1ca332` shadow ramp in dense ASCII; `#207718` on light paper).
   - **World B (`webworldwide.online` Cobalt Sky & Navy Ink):** `#eef3fb` warm paper, `#1e68f0`/`#1450c8`/`#a8c8f0` cobalt sky stops, `#0e2960` navy ink, and restrained `#ec5a2b` cherry for a single italic word or grazing rim.
   - Never bleed `#00ff00` phosphor across `#1e68f0` cobalt scenes.
4. **High-Density Symmetric ASCII, Multi-Physics & YouTube/Product Graphics:**
   - **ASCII & IGN Dithering:** Use `240–280` column grids with `"  ·.:-=+*#%@"` via pre-baked glyph atlases and `960×540` IGN dithering across 6–7 graded stops.
   - **Deterministic Physics & Data Motion:** Pre-simulate water PDEs, Kármán air particles, buoyancy fire/smoke plumes, and spring-mass soft/rigid bodies into startup `Float32Array` snapshots; pair with monotone SVG spline graphs, optical glyphs, and kinetic callouts for YouTube and product videos.
   - Read [references/ascii-and-dithering.md](references/ascii-and-dithering.md) for shaders, multi-physics solvers, and CRT hardware, and [references/youtube-product-graphics.md](references/youtube-product-graphics.md) for animated charts, optical glyphs, diagrams, and YouTube storytelling systems.

## Production workflow

Read [references/hyperframes-and-alignment.md](references/hyperframes-and-alignment.md) before authoring the composition.

1. **Brief (`brief.yaml`):** Define audience, thesis, tempo-locked beats (e.g. 120 BPM → 0.5s beats), one color world per act, and sound policy.
2. **Vendor local fonts & GSAP:** Bundle `.woff2` (`Instrument Serif`, `Archivo`, `JetBrains Mono`) and `gsap.min.js` inside the project so multi-worker headless Chrome never falls back to system fonts.
3. **Compose (`index.html`):**
   - Root `<div id="root" data-composition-id="main" data-start="0" data-duration="TOTAL" data-width="1920" data-height="1080" data-fps="60">`.
   - Drive every procedural ASCII, IGN dither, spinner, and scope canvas as a pure closed-form function `renderAt(t)` via one GSAP proxy clock tween registered on `window.__timelines["main"]`.
   - Use editorial line-mask reveals (`overflow: hidden` + `yPercent: 106 → 0`, `power4.out`) and `scaleX` rule draws.
4. **Soundtrack (`bgm.mp3`):** Synthesize beat-synced Rhodes/FM chords + mechanical switch ticks mastered to `-16 LUFS` (`loudnorm`).
5. **QA Gate & Deliverables:**
   - Run `npx hyperframes check` → fix any contrast, dwell, overlap, or clipping issues until `0` runtime/layout/contrast errors.
   - Render `60fps` master (`--quality high --chroma-subsampling 444`), encode universal web MP4 (`libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart`), verify audio correlation, extract contact sheet + per-act keyframes + `1280×720` thumbnail, and visually inspect every frame.

## Attribution and lineage

The deterministic HTML/GSAP/HyperFrames composition model, Playwright capture workflow, FFmpeg mastering/contact-sheet QA pattern, and local synth soundtrack foundation in this skill build directly on **[`aaitor/skill-video-studio`](https://github.com/aaitor/skill-video-studio)** by **Aitor Argomaniz** (MIT License). Give credit when adapting or redistributing that workflow.
