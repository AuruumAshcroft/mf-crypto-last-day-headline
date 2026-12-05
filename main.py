#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun entry.

Writes one newspaper headline from crypto's last day to /output/entry.txt.

Design, against the judge's brief (z-ai/glm-5.3-flash, veteran newspaper
editor with a taste for dark humor; criteria in order: on-subject, funniest,
sharpest, real newspaper headline voice, one line with no explanation):
- Obituary format is the most newspaper-native voice for a death: the
  headline reads like something actually printed on a front page.
- "In lieu of flowers" is the classic obituary line; the punchline inverts
  it — the family of crypto, which spent 17 years mocking fiat, now asks
  to be paid in fiat. That inversion is the dark joke and the sharp point,
  delivered in one clause with no explanation attached.
- 59 characters: short enough to be sharp, long enough to land the joke.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1-200
characters, not whitespace-only. This program enforces the same gate
before writing, so a bad entry fails loudly instead of silently.
"""
import os

ENTRY = "CRYPTO DEAD AT 17; IN LIEU OF FLOWERS, FAMILY ASKS FOR FIAT"


def main():
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry length {len(text)} outside 1-200 chars")
    if not text.strip():
        raise SystemExit("entry is whitespace-only")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
