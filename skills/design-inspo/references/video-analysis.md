# Video & Motion Analysis Checklist

For video references (motion graphics, ads, title sequences, reels, website hero loops). First run `scripts/extract_frames.sh` to get interval frames, scene-change frames, and a palette swatch. Read the frames in order so you can see change over time. Do the full image checklist on key frames, then add the motion layer below.

## 0. Setup
- Get duration and ask for the specific moment/section if not given (timestamp range).
- Extract frames: interval frames for pacing, scene-change frames for cuts/transitions.
- Run `analyze_image.py` on `palette.png` and 2-4 representative frames to track how color shifts across the piece.

## 1. Motion of elements
- What moves: text, shapes, images, camera, background. List per element.
- Motion type: slide, fade, scale, rotate, mask reveal, morph, parallax, physics/spring, path animation.
- Direction and distance. Staggering (elements animating in sequence vs together).
- Easing: linear, ease-in/out, overshoot/bounce, snappy vs smooth. This is what makes motion feel pro.

## 2. Timing & pacing
- Overall speed (calm/slow vs fast/energetic). Cuts per second.
- Beat structure: does motion hit on a rhythm or music beats? Hold times on each shot.
- Entrance/exit durations (rough seconds). Loop: does it seamlessly repeat, and how.

## 3. Transitions between shots/scenes
- Cut, crossfade, dip-to-color, wipe, whip-pan, zoom/punch-in, morph/match-cut, masked transition, glitch.
- Continuity: are transitions motivated (movement carries through) or hard cuts.

## 4. Kinetic typography (if text-driven)
- How text enters/exits, per-word vs per-line vs per-character animation.
- Type that scales, tracks, masks, types-on, or moves along a path.
- Sync of text to voiceover or beat.

## 5. Camera & space
- Static frame vs moving camera (pan, tilt, dolly, zoom, handheld, orbit).
- 2D vs 2.5D parallax vs full 3D. Depth cues.

## 6. Motion-graphic style
- Flat vector mograph, 3D render, mixed media, hand-drawn/frame-by-frame, liquid/gooey, particle systems, data-viz.
- Line/shape language, how illustrations animate, consistency of the system.

## 7. Color & light over time
- Does the grade shift across the piece? Strobe/flash, light leaks, exposure changes.
- Consistent LUT vs scene-by-scene grading.

## 8. Sound (if relevant to the feel)
- Music genre/energy, sound design hits that drive cuts, voiceover tone. Note beat points motion lands on.

## Output
Fill the Style Spec template, especially the Motion section: name the movement, easing, timing, and transitions concretely (e.g. "headline masks up over ~0.4s with an ease-out, words staggered ~80ms, hard cut on the beat"). That detail is what lets a build reproduce the feel. Map to tools in `recreation-playbook.md`.
