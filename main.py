"""One-line excuse from a washing machine that ate one sock.

Draft thinking, written after the bounty opened:
- The voice must be the machine itself, first person, caught in the act.
- A generic lost-sock joke is exactly what the brief penalizes, so the
  excuse needs one concrete, petty grudge: what the owner keeps doing
  to this specific machine, load after load.
- Concrete props beat abstractions: coins left in pockets, a bra hook
  snagging the drum, everything crammed onto one cold delicates cycle.
- The punchline belongs in the back half, after the evidence piles up,
  so the last clause reframes the missing sock as something earned.
- Draft line: I kept your grey left sock because you run me on cold
  delicates with three coins and a bra hook and call that laundry;
  consider the sock my tip.
- That draft is close, but "consider the sock my tip" repeats the noun
  and lands softly. A revision should tighten the list of abuses and
  end on a shorter, colder verdict from the machine.
- Revision: give the grudge a duration (six years), keep the coins and
  the bra hook as evidence, and close by reclassifying the theft as
  severance pay. The final line below is that revision, unchanged.
"""

import os

ENTRY = (
    "After six years of your gym socks, pocket coins, and bra hooks on "
    "cold delicates, I kept the grey left one. That is not theft; "
    "that is severance."
)


def main() -> None:
    """Write the single entry line to /output/entry.txt."""
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
