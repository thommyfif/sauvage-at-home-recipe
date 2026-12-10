#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes a single original DIY recipe for a Dior Sauvage-inspired fresh-spicy
scent to /output/entry.txt (UTF-8, 1-1000 chars). The recipe is an
inspired-by formula built from Sauvage's public notes, with measurable
proportions, a maceration and dilution process, and the safety notes a home
blender needs. No network, no input files, fully deterministic.
"""

import os

RECIPE = """Sauvage at Home - Fresh-Spicy EDP (10 ml, about 18%)

CONCENTRATE (36 drops, amber 10 ml bottle)
Top: Calabrian bergamot essential oil (bergaptene-free / FCF if you can find it), 12 drops.
Heart: lavender essential oil, 8 drops; Sichuan pepper oil, 4 drops; star anise oil, 3 drops.
Base: ambroxan 10% dilution, 6 drops; vanilla oleoresin, 3 drops.

METHOD
1. Add base first, then heart, then top; swirl gently, never shake hard.
2. Macerate sealed in the dark for 14 days; swirl every 2-3 days.
3. Add 8 ml perfumer's alcohol (190 proof) to reach 10 ml, about 18% EDP. Rest 48 hours, chill 24 hours, filter through a coffee filter if cloudy.
4. Spray on skin, not clothes; lasts 4-6 hours.

SAFETY: patch-test one diluted drop on your inner arm, wait 24 hours. Alcohol is flammable - no flames, mix with ventilation. Bergamot is phototoxic even FCF: keep sprayed skin out of sun for 12 hours. Store upright, cool and dark; use within 6 months."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe is {len(text)} chars, must be 1-1000")
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
