# Edition 05 — Multi-Physics, ASCII & IGN Dithering Showcase

Reproducible `1920×1080 @ 60fps` HyperFrames + GSAP reference composition for [`skills/design-video`](../../skills/design-video/SKILL.md) and [`skills/design-ui`](../../skills/design-ui/SKILL.md).

## What's Inside

- `index.html` — 8-scene, 30.0-second deterministic film uniting **adamnolle.com** CRT hardware (`#00ff00` phosphor / `#f0f0f0` archival paper) and **webworldwide.online** cobalt sky (`#1e68f0` / `#eef3fb` / `#ec5a2b`):
  1. **S1 (`0.0–3.6s`):** `960×540` IGN fluted toroidal monolith
  2. **S2 (`3.6–7.3s`):** `256×110` symmetric ASCII aerodynamic airflow & 1,400 Kármán vortex particles
  3. **S3 (`7.3–11.0s`):** `256×110` symmetric ASCII `240×135` shallow-water wave-equation PDE
  4. **S4 (`11.0–14.8s`):** Dual water physics (`960×540` cobalt IGN caustics + travelling ASCII optical aperture lens)
  5. **S5 (`14.8–18.6s`):** `192×108` Eulerian buoyancy fire & rising smoke plume (`960×540` IGN + ascending ASCII embers)
  6. **S6 (`18.6–22.4s`):** `9×7` Hooke spring-mass soft-body + 3 rigid impactors (`960×540` IGN strain quantization)
  7. **S7 (`22.4–26.5s`):** `Design Terminal` CRT chassis with live `2×2` multi-physics telemetry quad
  8. **S8 (`26.5–30.0s`):** Serene IGN horizon wave finale
- `thumbnail.html` & `renders/thumbnail.jpg` — `1280×720` companion YouTube thumbnail
- `build_audio.py` & `bgm.mp3` — Deterministic 120 BPM Rhodes/FM synthesizer soundtrack (`-16 LUFS`)
- `fonts/` & `fonts.css` & `gsap.min.js` — Local vendored assets for multi-worker determinism

## Commands to Verify & Render

```bash
# 1. Regenerate soundtrack (optional; bgm.mp3 is included)
python build_audio.py

# 2. Verify layout, WCAG contrast, audio, and runtime determinism
npx hyperframes check

# 3. Render 60fps high-quality master and web yuv420p MP4
npx hyperframes render --fps 60 --quality high --chroma-subsampling 444 -o renders/out-master.mp4
ffmpeg -y -i renders/out-master.mp4 -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -c:a copy -movflags +faststart renders/out-web.mp4
```

## Credit

Pipeline workflow (`#root[data-composition-id]`, `hyperframes`, audio sync verification, and FM synth master pattern) builds on **[`aaitor/skill-video-studio`](https://github.com/aaitor/skill-video-studio)** (MIT) by **Aitor Argomaniz**.
