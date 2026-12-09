#!/usr/bin/env python3
"""Madam Moiselle Perfume — make.fun bounty entry.

Writes one short DIY recipe for making Madam Moiselle perfume at home
(an original 'inspired by' recreation from the public notes) to
/output/entry.txt. The gate requires 1-280 UTF-8 characters.
"""

import os

ENTRY = (
    "Madam Moiselle: 10ml alcohol, drops: orange 4, mandarin 3, "
    "bergamot 3, orange blossom 2, Turkish rose 3, jasmine 2, "
    "ylang ylang 2, mimosa 1, patchouli 2, vetiver 2, vanilla 2, "
    "white musk 1, tonka 1, opoponax 1. "
    "Age 4 wks dark, filter. "
    "Patch-test; never undiluted; avoid eyes/kids"
)

# Scent notes covered (all 14 public notes):
#   top:   orange, mandarin, bergamot, orange blossom
#   heart: Turkish rose, jasmine, ylang ylang, mimosa
#   base:  patchouli, white musk, vanilla, vetiver, tonka, opoponax


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
