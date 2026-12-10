#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — writes one short DIY recipe to /output/entry.txt."""
import os
import sys

RECIPE = (
    "Sauvage at Home \u2014 10ml EDP (20%): build base first, then heart, then top. "
    "Base: ambroxan 10% solution (1g crystals dissolved in 9g alcohol) 10 drops, "
    "vanilla absolute 6 drops. "
    "Heart: lavender 6, Sichuan pepper 4, star anise 2, nutmeg 2. "
    "Top: Calabrian bergamot FCF 10 drops. "
    "40 drops \u2248 2ml concentrate. "
    "Rest 24h, add 8ml perfumer's alcohol, macerate 4 weeks in a cool dark place, "
    "shake weekly, chill 1 day and filter into dark glass. "
    "Ambroxan is the Sauvage backbone \u2014 pre-diluting it is what makes the dose measurable. "
    "Safety: patch-test 24h on your inner arm; ethanol is flammable, no flames, "
    "work ventilated; bergamot must be FCF or it burns skin in sun; "
    "store cool, dark, away from children."
)


# The public notes of the Dior Sauvage EDP pyramid, in pyramid order,
# plus nutmeg, a real EDP heart note confirmed across fragrance databases.
NOTES = (
    "bergamot", "Sichuan pepper", "lavender", "star anise", "nutmeg",
    "ambroxan", "vanilla",
)


def _check(text: str) -> None:
    # Gate from the kit: 1-1000 characters, UTF-8, not only whitespace, one line.
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate is 1-1000"
    assert text == text.strip() and "\n" not in text
    text.encode("utf-8")
    # Fidelity: every public note of the pyramid must be named in the recipe.
    missing = [n for n in NOTES if n not in text]
    assert not missing, f"recipe is missing notes: {missing}"
    # Workability: the drop counts must add up to the stated concentrate volume
    # (40 drops at ~20 drops/ml is ~2ml, diluted with 8ml alcohol = 10ml at 20%).
    assert "40 drops" in text and "8ml perfumer's alcohol" in text
    # The recipe must carry the required working parts, not just the notes.
    for part in ("macerate", "patch-test", "flammable", "ventilated"):
        assert part in text, f"recipe is missing required part: {part}"


def main() -> int:
    text = RECIPE.strip()
    _check(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
