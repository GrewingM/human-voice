# human-voice

A skill for AI assistants that write text you send under your own name: emails, posts, cover letters, bios, articles. It works in English, Italian and Spanish, and it targets the structural habits that make model prose recognisable, since word lists go stale with every model release.

## What it does

- Draft: writes from your notes with rules that stop tells before they appear. Lead with the point, name who acted, give the fact instead of the adjective, end on an ask or a next step.
- Revise: edits a draft and keeps your voice. When the text is yours, it adds a short note on what changed.
- Detect: quotes each pattern it finds with a fix in a few words. It does not rewrite the text or guess who wrote it.

Patterns include contrastive binaries ("it's not X, it's Y"), staged run-ups, colon reveals, fake-insight setups, inflated significance, borrowed authority, metadiscourse ("this matters because", "honestly") and per-language phrase lists for Italian and Spanish. Each pattern is rated H or M, and an M pattern needs other tells nearby before it counts.

## Install

Claude Code and the other agents supported by the [skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add GrewingM/human-voice -g
```

Claude apps: download `human-voice.zip` from the [latest release](https://github.com/GrewingM/human-voice/releases/latest) and upload it in Customize > Skills.

OpenClaw: copy `openclaw/human-voice` into your agent's workspace skills folder.

```sh
git clone --depth 1 https://github.com/GrewingM/human-voice.git /tmp/human-voice
cp -r /tmp/human-voice/openclaw/human-voice ~/.openclaw/workspace/skills/
```

The OpenClaw version runs without humanizer, finds its script through `{baseDir}`, and only returns drafts: it never sends a message for you.

## The script

```sh
python3 skills/human-voice/scripts/ai_tells.py draft.txt --lang it
```

It reports a tell index per 100 words (under 2 is clean, over 5 is heavy) and lists each finding with its line, plus dash density, triads, stock words and sentence-length variation. It uses the standard library only. On Windows, run it with `py -X utf8`. It counts patterns; it is not an AI detector, and a low score does not mean a person wrote the text.

## With humanizer

If [humanizer](https://github.com/blader/humanizer) is installed, human-voice uses it as the general English rewrite pass and adds what it lacks: drafting rules, Italian and Spanish, checks for model metadiscourse, colon reveals, fake insight and synonym cycling, a detect mode and the script.

## Limits

The skill writes for human readers. It does not promise a pass on automated detectors, and it should not be used to hide AI authorship where disclosure is required, such as coursework, exams, or publications and employers with AI-use rules.

## Credits

The pattern catalogue draws on Wikipedia's "Signs of AI writing" (WikiProject AI Cleanup), humanizer by Siqi Chen, stop-slop by Hardik Pandya, no-ai-slop by Peter Yang, Ivo Velitchkov's catalogue of Claude prose patterns, GPTZero's AI Patterns taxonomy and Paech et al., *Antislop* (2025). Third-party licence notices are in [NOTICE.md](NOTICE.md).

## Licence

MIT. See [LICENSE](LICENSE).
