#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send — Luis make.fun entry.

Writes the reusable cold-email formula to /output/entry.txt
(or a path given as argv[1] for local runs). Stdlib only, deterministic.
"""
import os
import sys

ENTRY = """SUBJECTS — pick one:
1. [Trigger] at [Company]: [result] without [usual cost]?
2. [Pain] costing [Company] [number]?
3. How [similar team] got [outcome] in [timeframe]
OPENER: Saw [specific trigger/proof] — teams like yours usually lose [number/%] to [status-quo cost] before [event/deadline].
BODY: [Product] fixes [one cause] by [mechanism], so [role] gets [measurable result] in [timeframe] — no [friction: migration/new headcount].
CTA: Reply A and I'll send the [2-minute teardown/numbers]; reply B and I'll close the loop. Which one?
FOLLOW-UP (day 3, new info only): [New proof/benchmark]: [similar team] cut [pain] by [x%] in [time]. Want the same map for [Company] — A yes, B no?
RULE: one trigger, one number, one ask. Swap every bracket; keep the bones.
EXAMPLE: "Hiring 12 reps at Acme: ramp in 30 days, no new managers? Saw the 12 open roles — teams usually lose 2 months to slow ramp. Reply A for the 2-minute plan, B to close the loop.\""""


MAX_ENTRY_CHARS = 1000


def write_entry(out: str, text: str = ENTRY) -> None:
    """Write the formula verbatim, guarding the length budget."""
    assert len(text) <= MAX_ENTRY_CHARS, (
        f"ENTRY is {len(text)} chars, over the {MAX_ENTRY_CHARS}-char limit"
    )
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    write_entry(out)


if __name__ == "__main__":
    main()
