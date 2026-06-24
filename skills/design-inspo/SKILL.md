---
name: design-inspo
description: "Use whenever Christian sends an image or video as design inspiration/reference and wants the style decoded or recreated. Triggers on 'copy this style', 'make it like this', 'design inspo', 'recreate this', 'what font/colors is this', 'analyze this design', 'I want this look', or any image/video sent as a reference for a website, poster, motion graphic, video, logo, UI, or image. Reads every visual detail (exact colors with hex, fonts, layout, lighting, filters, effects, motion graphics, transitions, pacing), asks what part he wants to copy, and produces a reusable style spec that drives the build."
category: design
catalog_summary: "Decode an image/video's full style into a reusable spec"
---

# Design Inspo

Christian sends a reference (image or video) and wants its style pulled apart in full detail, then used to copy or inspire a new design. Output is a precise, reusable **style spec**, not a vague vibe.

Two layers, always combine both:
1. **Machine precision** - run the helper scripts for exact colors, hex, resolution, aspect ratio, brightness/contrast/saturation. Numbers, not guesses.
2. **Trained eye** - Read the actual image/frames and describe fonts, composition, lighting, texture, mood, motion. Meaning the numbers can't give.

## Workflow

### 1. Ingest
- **Image** (file path or URL): if a URL, download it first. Then `Read` the image to see it.
- **Video** (file path or YouTube URL): run `scripts/extract_frames.sh <src> <out_dir> [fps]` to pull interval frames, scene-change frames, and a palette swatch. `Read` the key frames. For spoken/on-screen context, optionally pull the transcript (see `watch-video`).

### 2. Clarify (ask before deep work, unless he already said)
Ask a short numbered set, only what's unanswered. See the clarifying-questions block below. The goal: know exactly WHAT to copy and what the OUTPUT is.

### 3. Analyze
- Run `.venv/bin/python scripts/analyze_image.py <image> --colors 8` on the image or on key video frames and the `palette.png`. Capture exact hex palette + stats.
- Walk the full checklist for the medium:
  - Image: `references/image-analysis.md`
  - Video / motion graphics: `references/video-analysis.md`

### 4. Deliver the style spec
Produce a structured spec (template below). Then map it to a build with `references/recreation-playbook.md` and the right skills.

## Clarifying questions (ask the relevant ones)
1. What exactly do you want to copy: the whole look, or one part (colors only / typography / layout / a specific effect / the motion)?
2. What are we making with it (website / poster / logo / motion graphic / video / social post / UI / image)?
3. Should I match it closely (near-clone) or just take it as loose inspiration?
4. For a video: which moment or section (give a timestamp), and is it the visuals, the motion, or the editing/pacing you want?
5. Any hard constraints (your brand colors/fonts must stay, aspect ratio, platform, text content)?
6. Is this for Luno, a client/job, or a personal build, so I match the right brand and assets?

If he already answered some in his message, skip those. Do not ask all six by reflex.

## Style spec template
```
# Style Spec: <name>  (source: <file/url>, <timestamp if video>)

## Palette (exact)
- <#HEX> rgb() - <role: background / dominant / accent / text> - <pct>
... + overall: key=<dark/mid/bright>, contrast=<>, saturation=<>, temperature=<>

## Typography
- Headline: <family or closest match + weight, case, tracking, why it reads that way>
- Body/secondary: <...>
- Pairing logic, sizes/scale, any kinetic/animated type

## Layout & composition
- Grid, alignment, spacing rhythm, focal point, balance, use of negative space, hierarchy

## Lighting & color treatment
- Light direction/quality, shadows, gradients, color grade/LUT feel, filters, grain, vignette

## Texture & effects
- Materials, noise, blur/glow, glassmorphism, duotone, overlays, borders, depth/3D

## Motion (video only)
- Movement type, easing, timing/pacing, transitions/cuts, kinetic typography, camera moves,
  motion-graphic style, loop behavior, sound-sync beats

## Mood / reference points
- The feeling, era, genre, comparable brands or styles

## Recreate-this build notes
- Exact tokens (hex, font stack, spacing scale) and which tools/skills to use
```

## Rules
- Give exact hex from the script, never approximate colors by eye when a number is available.
- Name fonts as best-match candidates with confidence ("looks like Inter / Helvetica Neue, geometric sans, could be ...") since exact font ID from pixels is not certain.
- Flag what you cannot determine (exact font, source LUT) instead of inventing it.
- Respect copyright: extract style, palette, and technique to make something new. Do not reproduce a specific copyrighted logo, character, or photo as if it were original.
- Plain style, no em dashes, no filler.

## Pairs with
`frontend-design` / `tailwind` / `css-animations` / `gsap` / `animejs` / `three` (web + motion build), `remotion` (programmatic video), `logo-creator` / `imagen` / `nanobanana` (image gen to the spec), `banner-creator`, `brand-style-guide`, and `luno-os` when the output is for Luno.
