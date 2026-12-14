"""Generate Vignelli-inspired Engineering Transit System SVGs (Light & Dark).

Pure Python stdlib. Reads data/state.json and outputs 8 SVGs into assets/,
running XML well-formedness and label bounding-box collision checks.
"""
from __future__ import annotations

import html
import json
import pathlib
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / "data" / "state.json"
ASSETS_DIR = ROOT / "assets"

THEMES = {
    "light": {
        "canvas": "#F6F3EC",
        "card": "#FFFFFF",
        "bar": "#141413",
        "bar_text": "#F6F3EC",
        "bar_muted": "#A8A29E",
        "border": "#D6D0C4",
        "grid": "#EAE4D8",
        "ink": "#141413",
        "sub": "#57534E",
        "muted": "#78716C",
        "transfer_fill": "#FFFFFF",
        "transfer_stroke": "#141413",
        "track_bg": "#E7E2D8",
        "ok": "#0F766E",
        "warn": "#B45309",
        "err": "#DC2626",
        "lines": {
            "L1": "#D97706",
            "L2": "#DC2626",
            "L3": "#0D9488",
            "L4": "#2563EB",
        },
    },
    "dark": {
        "canvas": "#0D1117",
        "card": "#141923",
        "bar": "#07090D",
        "bar_text": "#F5F2EB",
        "bar_muted": "#8B949E",
        "border": "#283040",
        "grid": "#1B2230",
        "ink": "#F5F2EB",
        "sub": "#CBD5E1",
        "muted": "#8B949E",
        "transfer_fill": "#0D1117",
        "transfer_stroke": "#F5F2EB",
        "track_bg": "#1F2633",
        "ok": "#2DD4BF",
        "warn": "#F59E0B",
        "err": "#F87171",
        "lines": {
            "L1": "#F59E0B",
            "L2": "#F87171",
            "L3": "#2DD4BF",
            "L4": "#60A5FA",
        },
    },
}

FONTS = (
    ".sans { font-family: 'Helvetica Neue', Helvetica, Arial, system-ui, sans-serif; }\n"
    ".mono { font-family: ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace; }\n"
)


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def check_collisions(boxes: list[tuple[str, float, float, float, float]]) -> None:
    """Assert no two label bounding boxes overlap."""
    for i in range(len(boxes)):
        n1, x1a, y1a, x1b, y1b = boxes[i]
        for j in range(i + 1, len(boxes)):
            n2, x2a, y2a, x2b, y2b = boxes[j]
            if x1a < x2b and x1b > x2a and y1a < y2b and y1b > y2a:
                raise AssertionError(f"Label overlap detected: {n1} vs {n2}")


def est_box(name: str, cx: float, y_top: float, text: str, font_px: float, h: float = 16.0) -> tuple[str, float, float, float, float]:
    w = max(28.0, len(text) * font_px * 0.60)
    return (name, cx - w / 2.0, y_top, cx + w / 2.0, y_top + h)


def render_transit_map(state: dict, t: dict, mode: str) -> str:
    L = t["lines"]
    deps = state.get("deployments", [])
    up = sum(1 for d in deps if d.get("status") == 200)
    total = len(deps) or 4
    status_color = t["ok"] if up == total else t["warn"]

    # Rail geometry
    y_l1, y_l2, y_l3, y_l4 = 148, 238, 328, 412
    x_start, x_end = 172, 1076

    # Station data: (line_key, cx, title, sub, placement 'above'|'below', kind 'normal'|'hub'|'terminus')
    stations = [
        # L1 Career (labels above rail)
        ("L1", 230, "GLA Univ.", "2022–26 · B.Tech CS", "above", "normal"),
        ("L1", 495, "Internship Studio", "Jun–Jul '24 · Intern", "above", "normal"),
        ("L1", 760, "IntegraMind", "'24–'25 · Training", "above", "normal"),
        ("L1", 1030, "VMHUB LLP", "Jul '26 – Present", "above", "terminus"),
        # L2 Systems (labels above rail)
        ("L2", 230, "NestJS", "API Boundary", "above", "normal"),
        ("L2", 455, "BullMQ", "Job Queues", "above", "normal"),
        ("L2", 680, "PriceTrail", "Flagship Monorepo", "above", "hub"),
        ("L2", 895, "Redis", "Cache / Locks", "above", "normal"),
        ("L2", 1068, "Docker / CI", "4-Stage Suite", "above", "normal"),
        # L3 Interface (labels below rail EXCEPT hub at 455 which transfers down)
        ("L3", 230, "React 19", "UI Primitives", "below", "normal"),
        ("L3", 455, "3D Portfolio", "Three.js / R3F", "above", "hub"),
        ("L3", 680, "Next.js 15/16", "App Router / SSR", "below", "hub"),
        ("L3", 895, "Framer Motion", "Scroll / Physics", "below", "normal"),
        ("L3", 1068, "Tailwind v4", "Design Tokens", "below", "normal"),
        # L4 Data & ML (labels below rail)
        ("L4", 230, "Python", "Data & APIs", "below", "normal"),
        ("L4", 455, "MindTrack", "Wellness + ML", "below", "hub"),
        ("L4", 680, "Data Science", "26 Notebooks", "below", "normal"),
        ("L4", 895, "pgvector", "HNSW Search", "below", "normal"),
        ("L4", 1068, "ONNX / SciPy", "384d Embeddings", "below", "normal"),
    ]

    ys = {"L1": y_l1, "L2": y_l2, "L3": y_l3, "L4": y_l4}
    # Collision check on all label boxes
    boxes: list[tuple[str, float, float, float, float]] = []
    for lk, cx, title, sub, place, _ in stations:
        ry = ys[lk]
        if place == "above":
            boxes.append(est_box(f"{lk}:{title}", cx, ry - 44, max(title, sub, key=len), 11.5, 30))
        else:
            boxes.append(est_box(f"{lk}:{title}", cx, ry + 14, max(title, sub, key=len), 11.5, 30))
    check_collisions(boxes)

    station_svg = []
    for lk, cx, title, sub, place, kind in stations:
        ry = ys[lk]
        col = L[lk]
        # Station marker
        if kind == "terminus":
            marker = (
                f'<circle cx="{cx}" cy="{ry}" r="14" fill="none" stroke="{col}" stroke-width="2" class="pulseRing"/>'
                f'<circle cx="{cx}" cy="{ry}" r="9" fill="{col}" stroke="{t["canvas"]}" stroke-width="2.5"/>'
            )
        elif kind == "hub":
            marker = (
                f'<circle cx="{cx}" cy="{ry}" r="9.5" fill="{t["transfer_fill"]}" stroke="{t["transfer_stroke"]}" stroke-width="2.6"/>'
                f'<circle cx="{cx}" cy="{ry}" r="3.6" fill="{col}"/>'
            )
        else:
            marker = f'<circle cx="{cx}" cy="{ry}" r="6" fill="{t["card"]}" stroke="{col}" stroke-width="3"/>'

        if place == "above":
            ty, sy = ry - 26, ry - 13
            # Keep hub/terminus titles crisp & bold
            weight = "800" if kind in ("hub", "terminus") else "700"
            t_col = col if kind == "terminus" else t["ink"]
            label = (
                f'<text x="{cx}" y="{ty}" class="sans" font-size="12.5" font-weight="{weight}" fill="{t_col}" text-anchor="middle">{esc(title)}</text>'
                f'<text x="{cx}" y="{sy}" class="mono" font-size="9.5" fill="{t["muted"]}" text-anchor="middle">{esc(sub)}</text>'
            )
        else:
            ty, sy = ry + 26, ry + 39
            weight = "800" if kind in ("hub", "terminus") else "700"
            label = (
                f'<text x="{cx}" y="{ty}" class="sans" font-size="12.5" font-weight="{weight}" fill="{t["ink"]}" text-anchor="middle">{esc(title)}</text>'
                f'<text x="{cx}" y="{sy}" class="mono" font-size="9.5" fill="{t["muted"]}" text-anchor="middle">{esc(sub)}</text>'
            )
        station_svg.append(marker + label)

    line_pills = [
        ("L1", "1", "CAREER", y_l1),
        ("L2", "2", "SYSTEMS", y_l2),
        ("L3", "3", "INTERFACE", y_l3),
        ("L4", "4", "DATA / ML", y_l4),
    ]
    pills_svg = []
    for lk, num, lname, py in line_pills:
        col = L[lk]
        pills_svg.append(
            f'<g transform="translate(32, {py - 16})">'
            f'<rect x="0" y="0" width="122" height="32" rx="16" fill="{col}"/>'
            f'<circle cx="17" cy="16" r="10.5" fill="{t["bar"]}" fill-opacity="0.22"/>'
            f'<text x="17" y="20.5" class="sans" font-size="12.5" font-weight="800" fill="#FFFFFF" text-anchor="middle">{num}</text>'
            f'<text x="35" y="20" class="sans" font-size="11.5" font-weight="800" fill="#FFFFFF" letter-spacing="0.8">{lname}</text>'
            f'</g>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 506" width="1200" height="506" role="img" aria-label="Kush Bhardwaj Engineering Transit Map ({mode})">
  <defs>
    <clipPath id="mapClip-{mode}">
      <rect x="2" y="2" width="1196" height="502" rx="16"/>
    </clipPath>
  </defs>
  <style>
    {FONTS}
    @keyframes trainRun {{
      0% {{ transform: translateX(0px); opacity: 0; }}
      8% {{ opacity: 1; }}
      90% {{ opacity: 1; }}
      100% {{ transform: translateX(858px); opacity: 0; }}
    }}
    @keyframes ringPulse {{
      0%, 100% {{ transform: scale(1); opacity: 0.9; }}
      50% {{ transform: scale(1.28); opacity: 0.25; }}
    }}
    @keyframes statusBlink {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.4; }}
    }}
    .express {{ animation: trainRun 6.5s cubic-bezier(0.4, 0, 0.2, 1) infinite; }}
    .pulseRing {{ transform-box: fill-box; transform-origin: center; animation: ringPulse 2.4s ease-in-out infinite; }}
    .liveDot {{ animation: statusBlink 2.2s ease-in-out infinite; }}
  </style>

  <rect x="2" y="2" width="1196" height="502" rx="16" fill="{t['canvas']}" stroke="{t['border']}" stroke-width="1.5"/>

  <g clip-path="url(#mapClip-{mode})">
    <!-- Subtle drafting grid -->
    <g stroke="{t['grid']}" stroke-width="1" opacity="0.8">
      <line x1="230" y1="76" x2="230" y2="466"/>
      <line x1="455" y1="76" x2="455" y2="466"/>
      <line x1="680" y1="76" x2="680" y2="466"/>
      <line x1="895" y1="76" x2="895" y2="466"/>
      <line x1="1068" y1="76" x2="1068" y2="466"/>
    </g>

    <!-- Solid Vignelli Top Header Bar -->
    <rect x="2" y="2" width="1196" height="74" fill="{t['bar']}"/>
    <circle cx="48" cy="39" r="13" fill="{L['L1']}"/>
    <text x="48" y="44" class="sans" font-size="14" font-weight="800" fill="#FFFFFF" text-anchor="middle">1</text>
    <circle cx="80" cy="39" r="13" fill="{L['L2']}"/>
    <text x="80" y="44" class="sans" font-size="14" font-weight="800" fill="#FFFFFF" text-anchor="middle">2</text>
    <circle cx="112" cy="39" r="13" fill="{L['L3']}"/>
    <text x="112" y="44" class="sans" font-size="14" font-weight="800" fill="#FFFFFF" text-anchor="middle">3</text>
    <circle cx="144" cy="39" r="13" fill="{L['L4']}"/>
    <text x="144" y="44" class="sans" font-size="14" font-weight="800" fill="#FFFFFF" text-anchor="middle">4</text>

    <text x="176" y="38" class="sans" font-size="25" font-weight="800" fill="{t['bar_text']}" letter-spacing="-0.4">Kush Bhardwaj</text>
    <text x="176" y="57" class="mono" font-size="10.5" fill="{t['bar_muted']}" letter-spacing="1.2">ENGINEERING TRANSIT SYSTEM · NOIDA / MATHURA · B.TECH CSE &apos;26</text>

    <!-- Live Status Badge in Header -->
    <rect x="942" y="21" width="224" height="36" rx="18" fill="#FFFFFF" fill-opacity="0.08" stroke="{status_color}" stroke-opacity="0.6" stroke-width="1.2"/>
    <circle cx="964" cy="39" r="4.5" fill="{status_color}" class="liveDot"/>
    <text x="978" y="43.5" class="mono" font-size="11.5" font-weight="700" fill="{t['bar_text']}" letter-spacing="0.6">{up}/{total} APPS LIVE · IST</text>

    <!-- Line Label Pills -->
    {"".join(pills_svg)}

    <!-- Vertical Transfer Connectors (Behind rail nodes) -->
    <!-- Transfer A: PriceTrail (L2,680) <-> Next.js (L3,680) -->
    <line x1="680" y1="{y_l2}" x2="680" y2="{y_l3}" stroke="{t['transfer_stroke']}" stroke-width="11" stroke-linecap="round"/>
    <line x1="680" y1="{y_l2}" x2="680" y2="{y_l3}" stroke="{t['transfer_fill']}" stroke-width="6" stroke-linecap="round"/>

    <!-- Transfer B: 3D Portfolio (L3,455) <-> MindTrack (L4,455) -->
    <line x1="455" y1="{y_l3}" x2="455" y2="{y_l4}" stroke="{t['transfer_stroke']}" stroke-width="11" stroke-linecap="round"/>
    <line x1="455" y1="{y_l3}" x2="455" y2="{y_l4}" stroke="{t['transfer_fill']}" stroke-width="6" stroke-linecap="round"/>

    <!-- Horizontal Transit Rails -->
    <line x1="{x_start}" y1="{y_l1}" x2="1030" y2="{y_l1}" stroke="{L['L1']}" stroke-width="7" stroke-linecap="round"/>
    <line x1="{x_start}" y1="{y_l2}" x2="{x_end}" y2="{y_l2}" stroke="{L['L2']}" stroke-width="7" stroke-linecap="round"/>
    <line x1="{x_start}" y1="{y_l3}" x2="{x_end}" y2="{y_l3}" stroke="{L['L3']}" stroke-width="7" stroke-linecap="round"/>
    <line x1="{x_start}" y1="{y_l4}" x2="{x_end}" y2="{y_l4}" stroke="{L['L4']}" stroke-width="7" stroke-linecap="round"/>

    <!-- Animated Express Train Marker along L1 Career -->
    <g class="express">
      <rect x="{x_start}" y="{y_l1 - 3.5}" width="26" height="7" rx="3.5" fill="#FFFFFF" opacity="0.88"/>
    </g>

    <!-- Stations & Labels -->
    {"".join(station_svg)}

    <!-- Bottom Legend Strip -->
    <line x1="32" y1="468" x2="1168" y2="468" stroke="{t['border']}" stroke-width="1"/>
    <g class="mono" font-size="10.5" fill="{t['muted']}">
      <circle cx="44" cy="486" r="5" fill="{t['transfer_fill']}" stroke="{t['transfer_stroke']}" stroke-width="2"/>
      <text x="56" y="489.5">INTERCHANGE PROJECT</text>
      <circle cx="222" cy="486" r="5" fill="{L['L1']}"/>
      <text x="234" y="489.5">ACTIVE TERMINUS (CURRENT ROLE)</text>
      <text x="1168" y="489.5" text-anchor="end">VIGNELLI-INSPIRED SYSTEM DIAGRAM · AUTO-SYNCED</text>
    </g>
  </g>
</svg>
"""


def render_departures(state: dict, t: dict, mode: str) -> str:
    L = t["lines"]
    deps = state.get("deployments", [])
    accs = state.get("accounts", {})
    total_repos = sum(v["public_repos"] for v in accs.values() if isinstance(v.get("public_repos"), int))
    synced_accs = sum(1 for v in accs.values() if isinstance(v.get("public_repos"), int))
    updated = esc(state.get("last_updated_ist", "—"))

    rows_svg = []
    for idx, d in enumerate(deps[:4]):
        ry = 76 + idx * 32
        lk = d.get("line", "L2")
        col = L.get(lk, t["ink"])
        st = d.get("status")
        ok = st == 200
        badge_col = t["ok"] if ok else (t["err"] if isinstance(st, int) and st >= 400 else t["warn"])
        label = f"● {st} ON TIME" if ok else f"● {st or '—'} CHECK"
        rows_svg.append(
            f'<g transform="translate(32, {ry})">'
            f'<rect x="0" y="-11" width="32" height="20" rx="4" fill="{col}"/>'
            f'<text x="16" y="3" class="sans" font-size="10.5" font-weight="800" fill="#FFFFFF" text-anchor="middle">{esc(lk)}</text>'
            f'<text x="44" y="3" class="sans" font-size="12.5" font-weight="700" fill="{t["ink"]}">{esc(d.get("name", ""))}</text>'
            f'<text x="200" y="3" class="mono" font-size="11" fill="{t["muted"]}">{esc(d.get("host", ""))}</text>'
            f'<text x="614" y="3" class="mono" font-size="11" font-weight="700" fill="{badge_col}" text-anchor="end">{label}</text>'
            f'</g>'
        )
        if idx < 3:
            rows_svg.append(f'<line x1="32" y1="{ry + 16}" x2="646" y2="{ry + 16}" stroke="{t["grid"]}" stroke-width="1"/>')

    acc_rows = []
    for idx, (handle, info) in enumerate(accs.items()):
        ay = 82 + idx * 27
        rc = info.get("public_repos")
        val = f"{rc} repos" if isinstance(rc, int) else "pending sync"
        val_col = t["ink"] if isinstance(rc, int) else t["muted"]
        acc_rows.append(
            f'<g transform="translate(712, {ay})">'
            f'<text x="0" y="0" class="mono" font-size="11.5" font-weight="600" fill="{t["sub"]}">@{esc(handle)}</text>'
            f'<text x="454" y="0" class="mono" font-size="11.5" font-weight="700" fill="{val_col}" text-anchor="end">{val}</text>'
            f'</g>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 212" width="1200" height="212" role="img" aria-label="Live Departures and Multi-Account Telemetry ({mode})">
  <style>{FONTS}</style>
  <rect x="2" y="2" width="1196" height="208" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="2" y="2" width="1196" height="44" rx="14" fill="{t['bar']}"/>
  <rect x="2" y="24" width="1196" height="22" fill="{t['bar']}"/>
  <text x="32" y="30" class="sans" font-size="13" font-weight="800" fill="{t['bar_text']}" letter-spacing="1.4">LIVE DEPARTURES · PRODUCTION DEPLOYMENTS</text>
  <text x="712" y="30" class="sans" font-size="13" font-weight="800" fill="{t['bar_text']}" letter-spacing="1.4">NETWORK · {synced_accs}/4 ACCOUNTS ({total_repos} REPOS)</text>
  <text x="1166" y="30" class="mono" font-size="10.5" fill="{t['bar_muted']}" text-anchor="end">{updated}</text>

  <!-- Center Divider -->
  <line x1="680" y1="58" x2="680" y2="196" stroke="{t['border']}" stroke-width="1.2"/>

  {"".join(rows_svg)}
  {"".join(acc_rows)}
</svg>
"""


def render_poll(state: dict, t: dict, mode: str) -> str:
    poll = state.get("poll", {})
    opts = poll.get("options", [])
    total = sum(int(o.get("votes", 0)) for o in opts) or 1
    colors = [t["lines"]["L2"], t["lines"]["L3"], t["lines"]["L4"]]

    bars = []
    for idx, o in enumerate(opts[:3]):
        oy = 66 + idx * 32
        votes = int(o.get("votes", 0))
        pct = round(votes * 100 / total)
        bar_w = max(12, round(520 * (votes / total)))
        col = colors[idx % len(colors)]
        bars.append(
            f'<g transform="translate(32, {oy})">'
            f'<rect x="0" y="-12" width="24" height="22" rx="5" fill="{col}"/>'
            f'<text x="12" y="3.5" class="sans" font-size="12" font-weight="800" fill="#FFFFFF" text-anchor="middle">{esc(o.get("id", ""))}</text>'
            f'<text x="36" y="3.5" class="sans" font-size="13" font-weight="700" fill="{t["ink"]}">{esc(o.get("title", ""))}</text>'
            f'<text x="235" y="3.5" class="mono" font-size="10.5" fill="{t["muted"]}">{esc(o.get("meta", ""))}</text>'
            f'<rect x="520" y="-8" width="520" height="14" rx="7" fill="{t["track_bg"]}"/>'
            f'<rect x="520" y="-8" width="{bar_w}" height="14" rx="7" fill="{col}"/>'
            f'<text x="1136" y="3.5" class="mono" font-size="11.5" font-weight="700" fill="{t["ink"]}" text-anchor="end">{votes} · {pct}%</text>'
            f'</g>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 162" width="1200" height="162" role="img" aria-label="Interactive Weekend Build Poll ({mode})">
  <style>{FONTS}</style>
  <rect x="2" y="2" width="1196" height="158" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.5"/>
  <text x="32" y="32" class="sans" font-size="13" font-weight="800" fill="{t['ink']}" letter-spacing="0.8">STATION BALLOT — {esc(poll.get("question", "Vote Next Build").upper())}</text>
  <text x="1168" y="32" class="mono" font-size="10.5" fill="{t['muted']}" text-anchor="end">POWERED BY GITHUB ISSUES + ACTIONS · {sum(int(o.get("votes", 0)) for o in opts)} VOTES</text>
  <line x1="32" y1="44" x2="1168" y2="44" stroke="{t['grid']}" stroke-width="1"/>
  {"".join(bars)}
</svg>
"""


def render_colophon(t: dict, mode: str) -> str:
    L = t["lines"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 66" width="1200" height="66" role="img" aria-label="End of Line Colophon ({mode})">
  <style>{FONTS}</style>
  <rect x="2" y="2" width="1196" height="62" rx="12" fill="{t['bar']}"/>
  <rect x="24" y="22" width="14" height="22" rx="3" fill="{L['L1']}"/>
  <rect x="44" y="22" width="14" height="22" rx="3" fill="{L['L2']}"/>
  <rect x="64" y="22" width="14" height="22" rx="3" fill="{L['L3']}"/>
  <rect x="84" y="22" width="14" height="22" rx="3" fill="{L['L4']}"/>
  <text x="600" y="38" class="mono" font-size="12" font-weight="700" fill="{t['bar_text']}" text-anchor="middle" letter-spacing="1.4">
    END OF LINE · NOIDA / MATHURA · AUTO-SYNCED VIA GITHUB ACTIONS
  </text>
  <text x="1172" y="38" class="mono" font-size="10.5" fill="{t['bar_muted']}" text-anchor="end">KUSH-Q-37</text>
</svg>
"""


def main() -> None:
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    generated = []
    for mode, theme in THEMES.items():
        outputs = {
            f"transit-map-{mode}.svg": render_transit_map(state, theme, mode),
            f"departures-{mode}.svg": render_departures(state, theme, mode),
            f"ticket-poll-{mode}.svg": render_poll(state, theme, mode),
            f"colophon-{mode}.svg": render_colophon(theme, mode),
        }
        for fname, content in outputs.items():
            # Verify strict XML well-formedness
            ET.fromstring(content)
            (ASSETS_DIR / fname).write_text(content, encoding="utf-8")
            generated.append(fname)
    print(f"Generated and XML-validated {len(generated)} SVGs (0 label overlaps): {generated}")


if __name__ == "__main__":
    main()
