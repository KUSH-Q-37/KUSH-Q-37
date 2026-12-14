"""Refresh live deployment pings and multi-account GitHub repo counts."""
from __future__ import annotations

import datetime
import json
import os
import pathlib
import urllib.error
import urllib.request

from generate_transit import STATE_PATH, main as render_svgs

HDRS = {"User-Agent": "KUSH-Q-37-TransitSync/1.0"}
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
if TOKEN:
    HDRS["Authorization"] = f"Bearer {TOKEN}"


def ping_url(url: str) -> int | None:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            return resp.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return None


def fetch_account(login: str) -> dict | None:
    req = urllib.request.Request(f"https://api.github.com/users/{login}", headers=HDRS)
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return {
                "public_repos": data.get("public_repos"),
                "followers": data.get("followers"),
            }
    except Exception:
        return None


def main() -> None:
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))

    for dep in state.get("deployments", []):
        st = ping_url(dep["url"])
        if st is not None:
            dep["status"] = st

    for login in list(state.get("accounts", {}).keys()):
        info = fetch_account(login)
        if info is not None:
            state["accounts"][login] = info

    ist = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
    state["last_updated_ist"] = datetime.datetime.now(ist).strftime("%Y-%m-%d %H:%M IST")
    STATE_PATH.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    render_svgs()
    print("Updated live state and regenerated SVGs:", state["last_updated_ist"])


if __name__ == "__main__":
    main()
