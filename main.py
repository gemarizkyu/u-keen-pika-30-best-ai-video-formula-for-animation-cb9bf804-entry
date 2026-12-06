#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Entrypoint for make.fun competition
u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.

Writes one formula text (1-1000 UTF-8 chars) to /output/entry.txt.
Deterministic: no wall clock, no randomness, no network, no secrets.
The text is embedded here so the run is fully reproducible.
"""

import os
import sys

ENTRY_TEXT = (
    "LOCK-3: one character, one sound, one look, every scene.\n"
    "FORMULA: [STYLE]+[SHEET]+seed 4242+[REF IMG]+[SCENE]+[CAMERA]+[LIGHT]+"
    "[MOTION]+[AUDIO].\n"
    "CHARACTER: Milo, small orange tabby, big green eyes, blue knitted scarf. "
    "Paste verbatim every prompt; same ref image; seed 4242; never reword.\n"
    "SOUND: Milo = warm young male, pitch +2, speed 0.95, one ElevenLabs voice ID. "
    "Rain loop -18dB; piano 72BPM, same motif. Mix: voice -12, SFX -18, music -24dB.\n"
    "QUALITY: 9:16, 1080x1920, 24fps, Pixar-style 3D, soft light, motion 0.3, "
    "slow push-in, no cuts.\n"
    "WORKFLOW: 1 sheet+seed 2 approve ref still 3 prompt S1-S3 4 frame 1 vs ref "
    "5 re-add sheet on drift 6 upscale+grade 7 mix audio 8 export.\n"
    "TOOLS: Midjourney, Runway Gen-4, ElevenLabs, CapCut.\n"
    "SCENES: S1 Milo walks in rain, lantern unlit. S2 lantern glows gold, rain "
    "turns to sparkles, same meow. S3 Milo shares light with friends under one "
    "umbrella.\n"
    "CARRY-OVER: each scene starts from the last frame before it; same sheet, "
    "seed, voices; log settings."
)


def main() -> int:
    text = ENTRY_TEXT
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} out of gate range 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
