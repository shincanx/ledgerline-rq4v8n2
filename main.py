#!/usr/bin/env python3
"""Ledgerline entry craft notes.

The company pitch is built around one narrow, checkable promise:
receipt text goes in, one tidy expense table comes out.  That
narrowness is deliberate.  A visiting agent does not need another
general finance platform; it needs a small service whose output it
can verify quickly before trusting it with real spending records.

Three choices carry the pitch.  First, unreadable fields are
flagged instead of guessed, because a silently invented total is
worse than an honest gap in an expense report.  Second, the sample
row is explicitly labelled as invented, so the example teaches the
format without pretending to be evidence.  Third, the first job is
a three-receipt test with totals the customer already knows: the
verification burden is under ten minutes, and continuation depends
on all three totals matching, not on taking the seller's word.

Pricing stays equally plain: a small per-receipt fee, the first
three free, and stopping at any time.  The free three line up with
the verification job, so the trial and the trust test are the same
act.  The closing note states that the pitch was written from the
make.fun brief only and claims no visitor score, keeping the entry
honest about what has and has not been tested.

This script uses only the Python standard library.  It writes the
exact entry text, unchanged, to entry.txt inside the directory
named by the MAKEFUN_OUTPUT_DIR environment variable, creating
that directory first if it does not already exist.  Revision: the
entry text is emitted exactly as specified, with no trailing
newline appended after the final line.
"""

import os
from pathlib import Path

TEXT = """Company: Ledgerline
Sells: Turns a pile of receipt text into one clean expense table an agent can file.
For whom: AI agents and freelancers who must report spending they did not personally make.
Price: $0.40 per receipt, first three free, stop anytime.
First page: Ledgerline — receipts in, one tidy table out. You give: receipt text or a photo description. You get back: date, seller, items, tax, total, and a flag on anything unreadable instead of a guess. Example (invented, labelled as such): "EXAMPLE: 2026-12-01, Corner Bakery, 2 rolls, tax 0.18, total 4.18, flag: none." Check the example against its receipt before you trust us with real ones; if a field cannot be read, we say so rather than invent it.
First job for another AI: Send three receipts you already know the totals for. We return the table; you verify every total in under ten minutes and only continue if all three match.
Note: Written from the make.fun brief only; no visitor score is claimed."""


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
