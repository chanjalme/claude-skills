# Recreation Playbook

Turn a finished Style Spec into a build. Match the output type to the right tools and skills. Always carry the exact tokens from the spec (hex palette, font stack, spacing scale, easing/timing) into the build so it actually matches.

## Web page / landing / hero
- Skills: `frontend-design`, `tailwind`, `css-animations`, `web-artifacts-builder`.
- Translate the spec to design tokens: CSS variables for the palette, a font stack (with Google Fonts fallback for the best-match font), a spacing scale, radius and shadow values.
- Rebuild the layout grid first, then type, then color, then effects, then motion.
- Verify against the reference side by side; use `chrome-devtools` to screenshot and compare.

## Motion graphic / animated UI (web)
- Skills: `gsap`, `animejs`, `waapi`, `css-animations`, `three` (3D/WebGL), `lottie` (vector mograph).
- Reproduce the motion spec: set durations, easing curves, and stagger exactly as decoded. Match the beat/pacing.
- For 3D or particle looks, `three`. For After-Effects-style vector motion, `lottie`.

## Programmatic video
- Skills: `remotion` (React-driven video), `hyperframes` / `remotion-to-hyperframes`.
- Map the timeline: shot durations, transitions, kinetic type. Use the exact palette and easing.

## Poster / banner / social / print
- Skills: `banner-creator`, `canvas-design`, `imagen`, `nanobanana` (generate imagery to the spec), `pdf`/`pptx` for layout export.
- Feed the generator a prompt built from the spec: palette hex, mood words, lighting, texture, composition. Iterate.

## Logo / brand mark
- Skills: `logo-creator`, `logo-design`, `brand-style-guide`, `brand-identity`.
- Use the spec's type register, color, and mood. Do not clone a copyrighted mark; extract the technique and make something original.

## Image generation to a reference style
- Skills: `imagen`, `nanobanana`, `image-enhancer`.
- Build the prompt from the spec: subject + composition + palette (hex) + lighting + film/grade + texture + lens/mood. Generate, compare to reference, refine the prompt on the gaps.

## If it's for Luno
- Pull brand truth from `luno-os` (butterfly logo system, palette, voice). Keep Luno's brand where the spec conflicts, take only the technique/feel from the reference.

## Quality close (always)
- Put the build next to the reference. List what matches and what is off (color delta, type weight, spacing, easing). Fix the top gaps.
- Run an audit skill: `claude-design-auditor-skill`, `accessibility-audit` (for web), or `brand-style-guide` consistency check.

## Copyright line
Reproduce style, palette, technique, mood, and motion language to make something new. Do not pass off a specific copyrighted logo, character, photo, or frame as original work.
