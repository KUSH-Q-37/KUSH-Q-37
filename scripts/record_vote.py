"""Record a vote from '[VOTE] A/B/C' Issue title and regenerate KB-26 SVGs."""
from __future__ import annotations

import json
import os
import re

from generate_deck import BALLOT_PATH, main as render_all


def main() -> None:
    title = os.environ.get("ISSUE_TITLE", "").strip()
    m = re.match(r"^\[VOTE\]\s*([ABC])\b", title, re.I)
    if not m:
        print(f"Ignoring non-vote issue title: {title!r}")
        return

    choice = m.group(1).upper()
    ballot = json.loads(BALLOT_PATH.read_text(encoding="utf-8"))
    for opt in ballot.get("options", []):
        if opt.get("id") == choice:
            opt["votes"] = int(opt.get("votes", 0)) + 1
            print(f"Vote recorded for {choice}: {opt['votes']}")
            break

    BALLOT_PATH.write_text(json.dumps(ballot, indent=2) + "\n", encoding="utf-8")
    render_all()


if __name__ == "__main__":
    main()
