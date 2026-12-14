"""Record a vote from a GitHub Issue title like '[VOTE] A' and regenerate SVGs."""
from __future__ import annotations

import json
import os
import re

from generate_transit import STATE_PATH, main as render_svgs


def main() -> None:
    title = os.environ.get("ISSUE_TITLE", "").strip()
    m = re.match(r"^\[VOTE\]\s*([ABC])\b", title, re.I)
    if not m:
        print(f"Ignoring non-vote issue title: {title!r}")
        return

    choice = m.group(1).upper()
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    for opt in state.get("poll", {}).get("options", []):
        if opt.get("id") == choice:
            opt["votes"] = int(opt.get("votes", 0)) + 1
            print(f"Recorded vote for option {choice} (new total: {opt['votes']})")
            break

    STATE_PATH.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    render_svgs()


if __name__ == "__main__":
    main()
