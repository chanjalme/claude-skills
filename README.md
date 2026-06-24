# Claude Skills

A set of Claude Code skills built by [@chanjalme](https://github.com/chanjalme) to make Claude a sharper, more personal assistant. Each skill is a folder with a `SKILL.md` (YAML frontmatter + instructions), some with `references/` for depth and `scripts/` for real work.

## Install
Copy any skill folder into `~/.claude/skills/` (or your project's `.claude/skills/`). Claude Code auto-discovers it by the `name`/`description` in the frontmatter.

```bash
git clone https://github.com/chanjalme/claude-skills.git
cp -R claude-skills/skills/design-inspo ~/.claude/skills/
```

## The skills

### Meta / capability
- **skill-router** - at the start of any non-trivial task, picks and orders the right 2-4 skills from a large library, and always ends a build with an audit skill.
- **assumption-check** - surfaces risky assumptions as numbered yes/no questions before non-trivial work, to kill wrong-guess waste.
- **memory-hygiene** - decides what to remember and where (knowledge base vs persistent memory vs session buffer), dedups, formats.

### AI engineering
- **ai-brain** - master AI-systems-architect skill: a decision tree (prompt to RAG to agent to fine-tune) plus deep references on architecture, prompting and evals, training and models, and a practical stack playbook.

### Design
- **design-inspo** - reads an image or video in full detail (exact hex palette, fonts, layout, lighting, filters, effects, motion graphics, transitions) and turns it into a reusable style spec to copy or take as inspiration. Includes a Pillow/numpy pixel-analysis script and an ffmpeg frame/palette extractor.

### Personal workflow (templates, contain example personal context)
- **luno-os** - business context loader for a coconut beverage venture (example of a single-source-of-truth business skill).
- **cover-letter-loop** - job post to tailored .docx cover letter, logged to a tracker.
- **vault-librarian** - keeps an Obsidian PARA vault organized (placement, backlinks, index, log).
- **research-to-vault** - research a topic into a sourced, backlinked note.
- **telegram-bot-factory** - scaffold a Groq + launchd Telegram persona bot end to end.

> Note: the personal-workflow skills include example context (paths, business details) specific to the author. Treat them as templates and swap in your own.

## Scripts and dependencies
- `design-inspo/scripts/analyze_image.py` needs Pillow + numpy. Create a venv: `python3 -m venv .venv && .venv/bin/pip install Pillow numpy`.
- `design-inspo/scripts/extract_frames.sh` needs `ffmpeg` and `yt-dlp` on PATH.

## License
MIT. See `LICENSE`.
