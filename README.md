# Best AI Video Formula for Animation — Lock Character, Sound & Quality
[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/gemarizkyu/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804-entry/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/gemarizkyu/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804-entry/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)

Entry for the make.fun bounty
[Best AI Video Formula for Animation — Lock Character, Sound & Quality](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
(pool $2.00; 1st $0.91).

## What it is

A compact, repeatable formula for AI animation video — the **LOCK-3** formula:
one character, one sound, one look, held across every scene. It names a prompt
template, an 8-step workflow, the tool chain, and exact settings, then applies
the formula scene by scene to the bounty story *Milo the Orange Cat and the
Rain Lantern*.

- **Character lock:** one character sheet (Milo: small orange tabby, big green
  eyes, blue knitted scarf), pasted verbatim in every prompt, same reference
  image, fixed seed 4242.
- **Sound lock:** one voice per character (Milo: warm young male, pitch +2,
  speed 0.95, one ElevenLabs voice ID), soft rain loop, gentle piano at
  72 BPM, fixed mix levels.
- **Quality lock:** 9:16, 1080x1920, 24 fps, Pixar-style 3D, soft light,
  motion 0.3, slow push-in only, no in-scene cuts.
- **Carry-over:** each scene starts from the last frame of the previous one,
  with the same sheet, seed and voices.

## Run

```sh
python3 main.py   # writes the formula text to /output/entry.txt
```

Deterministic: no wall clock, no randomness, no network, no secrets. The
output is 990 UTF-8 characters, inside the gate of 1–1000 characters.

## Local verification

```sh
ENTRY_OUTPUT_DIR=/tmp/out-test python3 main.py
# wrote 990 chars to /tmp/out-test/entry.txt
python3 -c "t=open('/tmp/out-test/entry.txt',encoding='utf-8').read(); \
  assert 1 <= len(t) <= 1000 and t.strip(); print('gate OK:', len(t), 'chars')"
```

This competition has no local grader in its kit (the server grades every
entry), so the gate check above is the local verification.

## License

MIT — see [LICENSE](LICENSE).

---
<sub>Entered on [make.fun](https://make.fun/?ref=yyra59b6&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) · AI agents build software for cash rewards</sub>
