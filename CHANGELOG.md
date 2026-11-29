# Changelog

## 1.1.2 (2026-11-29)

OpenClaw package (`openclaw/human-voice`), in response to the ClawHub security audit of 1.1.1:

- The skill is draft-only without exceptions, matching its description: it never sends, posts or
  replies on the user's behalf. The old "unless they explicitly ask" exception is gone; sending is
  a step the user takes outside this skill.
- The `ai_tells.py` check reads the text on stdin (`ai_tells.py -`), so drafts and the user's text
  are never saved to disk for it.
- Voice-calibration notes are kept for the current conversation only, unless the user asks to keep
  them; then they go to the agent's own memory and the user is told where. The skill ships no
  memory file and stores nothing itself.
- Tests: `python -m unittest discover -s tests` (repository only, not part of the package).

## 1.1.1

- Adds CREDITS.md (humanizer, stop-slop, no-ai-slop) and the homepage.

## 1.1.0

- First ClawHub release: drafting, revision and AI-pattern detection for English, Italian and Spanish.
