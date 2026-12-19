"""Lavender at the Kitchen Window: an original Libre-inspired recipe.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when the local grader sets it). Pure standard library.
"""

import os

ENTRY = """Lavender at the Kitchen Window — my original kitchen take inspired by Libre's public notes, not its formula. One 20.00 g bottle; weigh on a 0.01 g scale, using fragrance oils/accords for each note.

Top: mandarin 0.50 g, blackcurrant 0.10 g, petitgrain 0.20 g.
Heart: lavender 0.80 g, orange blossom 0.40 g, jasmine 0.30 g.
Base: musk 0.20 g, vanilla 0.30 g, cedar 0.10 g, ambergris accord 0.10 g.
Carrier: perfumer's alcohol 17.00 g.

Weigh base, then heart, then top into a small glass; add the alcohol, swirl 30 seconds, and funnel into a spray bottle. Cap, label with the date, and macerate 14 days in a dark cupboard away from flames, shaking gently every few days, then spray.

Safety: patch-test one dab inside your elbow and wait 24 hours; do not use it if skin itches or reddens.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
