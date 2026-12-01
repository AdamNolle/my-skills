# HyperFrames Composition, Alignment, Fit, and HIG Standards

## 1. Alignment & Fit Checklist (Pre-Render & Post-Render)

- **Shared Optical Axes:** Left-align eyebrows, display headlines, hairline dividers, and body captions on one exact x-coordinate (`left: 120px` on 1920×1080). Never eyeball slight offsets.
- **Title-Safe Zones:** Keep essential typography at least `66px–120px` inside frame boundaries on 1920×1080 so player chrome and aspect crops never touch type.
- **Content-to-Container Fit:** Size `width` in `ch` (e.g. `39ch` for a 37-char line) so `steps(N)` typewriters never clip the final glyph (`scrollWidth <= clientWidth`).
- **Reading Dwell Time:** Keep readable copy on screen for at least `0.5s + 0.3s × word_count`. Cut AI filler words until every line reads comfortably within its beat.
- **Clear Separation from Procedural Art:** When placing display type over dense ASCII or 3D dither spheres, position the focal geometry asymmetrically (`cx = 0.44` right-weighted) and back text with a soft scrim so contrast exceeds WCAG AA (`4.5:1` small, `3:1` large).

## 2. Human Interface Guidelines (Apple HIG + WCAG 2.2)

- **Clarity:** One visual subject and one message per scene. Eliminate redundant metadata tables, four-corner HUD badges, and thick decorative borders around text.
- **Deference:** Interface framing should support the artwork, never compete with it. Use quiet uppercase Archivo eyebrows (`letter-spacing: 0.14em`) paired with monumental Instrument Serif (`font-synthesis: none`, tight `-0.02em` tracking).
- **Depth:** Convey spatial layers through scale contrast, soft atmospheric lighting, optical magnification lenses, and subtle CRT glass scanlines—not heavy drop-shadows stacked on every pill.

## 3. Pure-`f(t)` Determinism & QA Pipeline

1. **GSAP Proxy Clock:** Register `window.__timelines["main"] = tl` (`paused: true`) and drive all canvases via `tl.to(clock, { t: TOTAL, duration: TOTAL, ease: "none", onUpdate: () => renderAt(clock.t) }, 0)`.
2. **Offline Font & Library Vendoring:** Load `@font-face` `.woff2` and `gsap.min.js` locally so parallel Chromium workers render identical font metrics.
3. **Preflight:** `npx hyperframes check` must report `0` runtime errors, `0` layout overlaps/clips, `0` motion dwell warnings, and `100%` WCAG AA contrast passes.
4. **Render & Inspect:**
   - Master: `npx hyperframes render --fps 60 --quality high --chroma-subsampling 444 -o renders/out-master.mp4`
   - Web MP4: `ffmpeg -y -i renders/out-master.mp4 -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -c:a copy -movflags +faststart renders/out-web.mp4`
   - Verify audio correlation (`check_demo_audio.py`) and inspect `contact.png`, per-act full-res keyframes, and `1280×720` `thumbnail.jpg` before shipping.
