"""Generate KB-26 Braun / Teenage Engineering Hardware Profile Deck.

Produces 18 Light & Dark SVGs (9 pairs) plus 3 synchronized Markdown editions:
  - README.md (Auto <picture> theme + explicit Dark / Light switch buttons)
  - DARK.md   (Forced Dark Edition)
  - LIGHT.md  (Forced Light Edition)
Pure Python stdlib. Validates strict XML well-formedness & GitHub Camo safety.
"""
from __future__ import annotations

import html
import json
import pathlib
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
BALLOT_PATH = ROOT / "data" / "ballot.json"

THEMES = {
    "light": {
        "chassis": "#EFECE6",
        "panel": "#FFFFFF",
        "recess": "#E4E0D8",
        "border": "#CCC6BC",
        "screw": "#B8B2A7",
        "screw_slot": "#7A756D",
        "ink": "#141413",
        "sub": "#57534E",
        "muted": "#78716C",
        "orange": "#FF4F17",
        "orange_soft": "#FFE8E0",
        "blue": "#1D4ED8",
        "blue_soft": "#DBEAFE",
        "amber": "#D97706",
        "green": "#16A34A",
        "green_soft": "#DCFCE7",
        "led_off": "#DCD7CE",
        "led_on": ["#BBF7D0", "#4ADE80", "#16A34A", "#FF4F17"],
    },
    "dark": {
        "chassis": "#111214",
        "panel": "#1A1C20",
        "recess": "#0D0E10",
        "border": "#2E323A",
        "screw": "#3A3E47",
        "screw_slot": "#111214",
        "ink": "#F3F2EF",
        "sub": "#B4B6BC",
        "muted": "#7C7F87",
        "orange": "#FF6230",
        "orange_soft": "#331A12",
        "blue": "#60A5FA",
        "blue_soft": "#16243B",
        "amber": "#FBBF24",
        "green": "#22C55E",
        "green_soft": "#0F291A",
        "led_off": "#25282F",
        "led_on": ["#14532D", "#16A34A", "#22C55E", "#FF6230"],
    },
}

FONTS = (
    ".sans { font-family: 'Helvetica Neue', Helvetica, Arial, system-ui, sans-serif; }\n"
    ".mono { font-family: ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace; }\n"
)


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def screws(w: int, h: int, t: dict, inset: int = 18) -> str:
    pts = [(inset, inset), (w - inset, inset), (inset, h - inset), (w - inset, h - inset)]
    out = []
    for cx, cy in pts:
        out.append(
            f'<circle cx="{cx}" cy="{cy}" r="5" fill="{t["screw"]}" stroke="{t["border"]}" stroke-width="0.8"/>'
            f'<line x1="{cx-3}" y1="{cy-2}" x2="{cx+3}" y2="{cy+2}" stroke="{t["screw_slot"]}" stroke-width="1.2" stroke-linecap="round"/>'
        )
    return "".join(out)


def deck_header(t: dict, m: str) -> str:
    # Speaker grille dots (6 rows x 9 cols)
    grille = "".join(
        f'<circle cx="{852 + c*14}" cy="{56 + r*14}" r="2.2" fill="{t["border"]}"/>'
        for r in range(6) for c in range(9)
    )
    # 7 signal meter bars
    eq_bars = []
    heights = [38, 62, 50, 74, 58, 42, 66]
    for i, bh in enumerate(heights):
        bx = 1018 + i * 16
        col = t["orange"] if i in (3, 6) else t["green"]
        eq_bars.append(
            f'<rect x="{bx}" y="52" width="10" height="82" rx="3" fill="{t["recess"]}"/>'
            f'<rect x="{bx}" y="{134 - bh}" width="10" height="{bh}" rx="3" fill="{col}" class="eq eq{i}"/>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-label="KB-26 Kush Bhardwaj Hardware Faceplate ({m})">
  <style>
    {FONTS}
    @keyframes knobTurn {{
      0%,100% {{ transform: rotate(-42deg); }}
      50% {{ transform: rotate(48deg); }}
    }}
    @keyframes ledBlink {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    @keyframes eqBeat {{
      0%,100% {{ transform: scaleY(0.75); }}
      50% {{ transform: scaleY(1); }}
    }}
    .knob {{ transform-origin: 760px 98px; animation: knobTurn 7s ease-in-out infinite; }}
    .led {{ animation: ledBlink 2.2s ease-in-out infinite; }}
    .eq {{ transform-box: fill-box; transform-origin: bottom center; animation: eqBeat 1.8s ease-in-out infinite; }}
    .eq1 {{ animation-delay: 0.25s; }} .eq2 {{ animation-delay: 0.5s; }}
    .eq3 {{ animation-delay: 0.15s; }} .eq4 {{ animation-delay: 0.7s; }}
    .eq5 {{ animation-delay: 0.4s; }}  .eq6 {{ animation-delay: 0.6s; }}
  </style>
  <rect x="2" y="2" width="1196" height="316" rx="22" fill="{t['chassis']}" stroke="{t['border']}" stroke-width="1.8"/>
  {screws(1200, 320, t, 20)}

  <!-- Top Stamped Model Bar -->
  <rect x="46" y="34" width="84" height="28" rx="6" fill="{t['orange']}"/>
  <text x="88" y="53" class="mono" font-size="13" font-weight="800" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">KB–26</text>

  <rect x="144" y="34" width="174" height="28" rx="14" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="161" cy="48" r="4.5" fill="{t['green']}" class="led"/>
  <text x="174" y="52.5" class="mono" font-size="10.5" font-weight="700" fill="{t['sub']}" letter-spacing="0.8">VMHUB · NOIDA</text>

  <text x="46" y="154" class="sans" font-size="76" font-weight="800" fill="{t['ink']}" letter-spacing="-3">Kush Bhardwaj</text>
  <text x="48" y="196" class="mono" font-size="14" font-weight="700" fill="{t['muted']}" letter-spacing="2.4">FRONTEND · FULL-STACK · WEBGL</text>

  <!-- Tactile Lower Control Strip -->
  <g transform="translate(46, 228)">
    <rect x="0" y="0" width="204" height="50" rx="10" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.2"/>
    <text x="16" y="20" class="mono" font-size="9.5" font-weight="700" fill="{t['muted']}">MODE</text>
    <text x="16" y="38" class="sans" font-size="14" font-weight="800" fill="{t['ink']}">{m.upper()} CHASSIS</text>

    <rect x="218" y="0" width="204" height="50" rx="10" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.2"/>
    <text x="234" y="20" class="mono" font-size="9.5" font-weight="700" fill="{t['muted']}">UNITS</text>
    <text x="234" y="38" class="sans" font-size="14" font-weight="800" fill="{t['orange']}">4 LIVE APPS</text>

    <rect x="436" y="0" width="204" height="50" rx="10" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.2"/>
    <text x="452" y="20" class="mono" font-size="9.5" font-weight="700" fill="{t['muted']}">DEGREE</text>
    <text x="452" y="38" class="sans" font-size="14" font-weight="800" fill="{t['ink']}">B.TECH CS &apos;26</text>
  </g>

  <!-- Right Instrument Panel -->
  <rect x="698" y="34" width="456" height="244" rx="16" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.3"/>
  <!-- Rotary Dial -->
  <circle cx="760" cy="98" r="42" fill="{t['recess']}" stroke="{t['border']}" stroke-width="1.5"/>
  <circle cx="760" cy="98" r="32" fill="{t['chassis']}" stroke="{t['border']}" stroke-width="1"/>
  <g class="knob">
    <rect x="757.5" y="69" width="5" height="16" rx="2.5" fill="{t['orange']}"/>
  </g>
  <text x="760" y="160" class="mono" font-size="10" font-weight="700" fill="{t['muted']}" text-anchor="middle">MOTION</text>

  <!-- Speaker Grille -->
  {grille}
  <text x="908" y="160" class="mono" font-size="10" font-weight="700" fill="{t['muted']}" text-anchor="middle">SPEAKER</text>

  <!-- EQ Signal Bars -->
  {"".join(eq_bars)}
  <text x="1072" y="160" class="mono" font-size="10" font-weight="700" fill="{t['muted']}" text-anchor="middle">SIGNAL</text>

  <!-- Recessed LCD Status Screen -->
  <rect x="720" y="182" width="412" height="74" rx="10" fill="{t['recess']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="740" y="210" class="mono" font-size="11.5" font-weight="700" fill="{t['green']}">● SYS OK</text>
  <text x="1112" y="210" class="mono" font-size="11.5" font-weight="700" fill="{t['muted']}" text-anchor="end">60 FPS</text>
  <text x="740" y="236" class="mono" font-size="13.5" font-weight="700" fill="{t['ink']}">TS · NEXT · NEST · PGVECTOR · PY</text>
</svg>
"""


def cartridge_shell(t: dict, m: str, code: str, title: str, accent: str, body: str, foot: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 300" width="580" height="300" role="img" aria-label="{esc(title)} Cartridge ({m})">
  <style>
    {BASE_ANIM}
    {FONTS}
  </style>
  <rect x="2" y="2" width="576" height="296" rx="20" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.6"/>
  <!-- Notched top ridge -->
  <rect x="190" y="2" width="200" height="10" rx="5" fill="{t['recess']}"/>
  <circle cx="28" cy="36" r="5" fill="{accent}"/>
  <text x="42" y="40.5" class="mono" font-size="11" font-weight="700" fill="{t['muted']}" letter-spacing="1.2">{esc(code)}</text>
  <text x="552" y="41" class="sans" font-size="18" font-weight="700" fill="{t['muted']}" text-anchor="end">↗</text>

  <text x="28" y="72" class="sans" font-size="25" font-weight="800" fill="{t['ink']}" letter-spacing="-0.6">{esc(title)}</text>

  <!-- Recessed Scope Window -->
  <rect x="28" y="92" width="524" height="156" rx="12" fill="{t['recess']}" stroke="{t['border']}" stroke-width="1.2"/>
  {body}

  <!-- Footer Label -->
  <text x="28" y="276" class="mono" font-size="10.5" font-weight="700" fill="{t['sub']}" letter-spacing="0.8">{esc(foot)}</text>
  <rect x="498" y="262" width="54" height="20" rx="4" fill="{accent}"/>
  <text x="525" y="275.5" class="mono" font-size="9.5" font-weight="800" fill="#FFFFFF" text-anchor="middle">LOAD</text>
</svg>
"""


BASE_ANIM = """
@keyframes waveRun { 0% { stroke-dashoffset: 560; } 100% { stroke-dashoffset: 0; } }
@keyframes vuSwing { 0%,100% { transform: rotate(-28deg); } 50% { transform: rotate(22deg); } }
@keyframes gyroSpin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
@keyframes pulseLed { 0%,100% { opacity: 1; } 50% { opacity: 0.35; } }
.wave { stroke-dasharray: 560; animation: waveRun 3.8s linear infinite; }
.vu { transform-origin: 120px 214px; animation: vuSwing 3.4s ease-in-out infinite; }
.gyro { transform-origin: 290px 170px; animation: gyroSpin 16s linear infinite; }
.pl { animation: pulseLed 2s ease-in-out infinite; }
"""


def crt_pricetrail(t: dict, m: str) -> str:
    body = (
        f'<g stroke="{t["border"]}" stroke-width="0.9" opacity="0.6">'
        f'<line x1="28" y1="130" x2="552" y2="130"/><line x1="28" y1="170" x2="552" y2="170"/><line x1="28" y1="210" x2="552" y2="210"/>'
        f'<line x1="158" y1="92" x2="158" y2="248"/><line x1="290" y1="92" x2="290" y2="248"/><line x1="422" y1="92" x2="422" y2="248"/>'
        f'</g>'
        f'<path d="M 40 132 L 106 118 L 170 156 L 242 138 L 314 196 L 386 172 L 456 212 L 540 198" fill="none" stroke="{t["orange"]}" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round" class="wave"/>'
        f'<path d="M 40 150 L 122 140 L 210 170 L 306 154 L 396 196 L 478 206 L 540 218" fill="none" stroke="{t["blue"]}" stroke-width="2" stroke-dasharray="5 5"/>'
        f'<rect x="442" y="106" width="96" height="26" rx="6" fill="{t["orange"]}"/>'
        f'<text x="490" y="123" class="mono" font-size="11" font-weight="800" fill="#FFFFFF" text-anchor="middle">↓ 18% DROP</text>'
    )
    return cartridge_shell(t, m, "CRT–01 · ECHARTS / PGVECTOR", "PriceTrail", t["orange"], body, "NESTJS · BULLMQ · ONNX")


def crt_mindtrack(t: dict, m: str) -> str:
    lv = [[0,1,2,2,3,2,1],[1,2,3,2,1,2,2],[0,1,1,2,2,3,2],[2,3,2,1,2,2,3]]
    dots = "".join(
        f'<rect x="{258 + c*38}" y="{112 + r*31}" width="30" height="23" rx="5" fill="{t["led_on"][cell]}"/>'
        for r, row in enumerate(lv) for c, cell in enumerate(row)
    )
    body = (
        # Analog VU Gauge on left
        f'<rect x="42" y="108" width="156" height="124" rx="10" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1"/>'
        f'<path d="M 66 192 A 64 64 0 0 1 174 192" fill="none" stroke="{t["border"]}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M 142 134 A 64 64 0 0 1 174 192" fill="none" stroke="{t["green"]}" stroke-width="4" stroke-linecap="round"/>'
        f'<line x1="120" y1="214" x2="120" y2="132" stroke="{t["orange"]}" stroke-width="2.6" stroke-linecap="round" class="vu"/>'
        f'<circle cx="120" cy="214" r="7" fill="{t["ink"]}"/>'
        f'<text x="120" y="125" class="mono" font-size="9.5" font-weight="700" fill="{t["muted"]}" text-anchor="middle">MOOD VU</text>'
        # 7x4 LED Matrix on right
        f'{dots}'
    )
    return cartridge_shell(t, m, "CRT–02 · RIDGE / HOLT ML", "MindTrack", t["green"], body, "NEXT.JS 15 · DRIZZLE · PGLITE")


def crt_webgl(t: dict, m: str) -> str:
    body = (
        f'<circle cx="290" cy="170" r="64" fill="none" stroke="{t["border"]}" stroke-width="1.2" stroke-dasharray="3 5"/>'
        f'<circle cx="290" cy="170" r="44" fill="none" stroke="{t["blue"]}" stroke-width="1" opacity="0.5"/>'
        f'<line x1="200" y1="170" x2="380" y2="170" stroke="{t["border"]}" stroke-width="1"/>'
        f'<line x1="290" y1="100" x2="290" y2="240" stroke="{t["border"]}" stroke-width="1"/>'
        f'<g class="gyro" stroke="{t["blue"]}" stroke-width="2" fill="none">'
        f'<polygon points="290,116 338,143 338,197 290,224 242,197 242,143"/>'
        f'<polygon points="290,132 324,151 324,189 290,208 256,189 256,151" stroke="{t["orange"]}"/>'
        f'<line x1="290" y1="116" x2="290" y2="224"/>'
        f'<line x1="242" y1="143" x2="338" y2="197"/>'
        f'</g>'
        f'<text x="46" y="118" class="mono" font-size="10" font-weight="700" fill="{t["blue"]}">60 FPS</text>'
        f'<text x="534" y="232" class="mono" font-size="10" font-weight="700" fill="{t["muted"]}" text-anchor="end">THREE.JS / R3F</text>'
    )
    return cartridge_shell(t, m, "CRT–03 · WEBGL / SHADERS", "3D Portfolio", t["blue"], body, "NEXT.JS 16 · FRAMER MOTION")


def crt_datalab(t: dict, m: str) -> str:
    hs = [22, 36, 56, 82, 106, 114, 96, 68, 44, 26, 16]
    bars = "".join(
        f'<rect x="{52 + i*43}" y="{228 - h}" width="32" height="{h}" rx="4" fill="{t["amber"] if i in (4,5,6) else t["border"]}"/>'
        for i, h in enumerate(hs)
    )
    body = (
        f'{bars}'
        f'<path d="M 52 214 C 148 214, 194 114, 286 114 C 378 114, 424 214, 514 214" fill="none" stroke="{t["orange"]}" stroke-width="2.6" stroke-linecap="round"/>'
        f'<text x="48" y="116" class="mono" font-size="10" font-weight="700" fill="{t["muted"]}">26 NOTEBOOKS</text>'
        f'<text x="534" y="116" class="mono" font-size="10" font-weight="700" fill="{t["orange"]}" text-anchor="end">p &lt; 0.05</text>'
    )
    return cartridge_shell(t, m, "CRT–04 · STATS / EDA", "Data Lab", t["amber"], body, "PYTHON · PANDAS · SCIPY · PDF")


def rack_patch(t: dict, m: str) -> str:
    jacks = [
        (165, "UI", "NEXT · THREE", t["blue"]),
        (455, "API", "NEST · FLASK", t["orange"]),
        (745, "DB", "PG · REDIS", t["green"]),
        (1035, "ML", "ONNX · SCIPY", t["amber"]),
    ]
    nodes = []
    for x, label, sub, col in jacks:
        nodes.append(
            f'<rect x="{x - 95}" y="38" width="190" height="72" rx="12" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1.3"/>'
            f'<circle cx="{x}" cy="110" r="10" fill="{t["recess"]}" stroke="{col}" stroke-width="3"/>'
            f'<circle cx="{x}" cy="110" r="3.5" fill="{col}"/>'
            f'<text x="{x}" y="68" class="sans" font-size="18" font-weight="800" fill="{t["ink"]}" text-anchor="middle">{label}</text>'
            f'<text x="{x}" y="89" class="mono" font-size="10.5" fill="{t["muted"]}" text-anchor="middle">{sub}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 184" width="1200" height="184" role="img" aria-label="Modular Stack Patchboard ({m})">
  <style>
    {FONTS}
    @keyframes sigPulse {{ to {{ stroke-dashoffset: -40; }} }}
    .sig {{ stroke-dasharray: 8 12; animation: sigPulse 1.6s linear infinite; }}
  </style>
  <rect x="2" y="2" width="1196" height="180" rx="18" fill="{t['chassis']}" stroke="{t['border']}" stroke-width="1.5"/>
  {screws(1200, 184, t, 18)}
  <!-- Catenary Patch Cables -->
  <path d="M 165 110 C 215 170, 405 170, 455 110" fill="none" stroke="{t['orange']}" stroke-width="4" stroke-linecap="round" opacity="0.88"/>
  <path d="M 455 110 C 505 168, 695 168, 745 110" fill="none" stroke="{t['green']}" stroke-width="4" stroke-linecap="round" opacity="0.88"/>
  <path d="M 745 110 C 795 168, 985 168, 1035 110" fill="none" stroke="{t['amber']}" stroke-width="4" stroke-linecap="round" opacity="0.88"/>
  <!-- Animated Signal Pulse Overlay -->
  <path d="M 165 110 C 215 170, 405 170, 455 110" fill="none" stroke="#FFFFFF" stroke-width="2" class="sig" opacity="0.7"/>
  <path d="M 455 110 C 505 168, 695 168, 745 110" fill="none" stroke="#FFFFFF" stroke-width="2" class="sig" opacity="0.7"/>
  <path d="M 745 110 C 795 168, 985 168, 1035 110" fill="none" stroke="#FFFFFF" stroke-width="2" class="sig" opacity="0.7"/>
  {"".join(nodes)}
</svg>
"""


def ballot_unit(ballot: dict, t: dict, m: str) -> str:
    opts = ballot.get("options", [])
    total = sum(int(o.get("votes", 0)) for o in opts) or 1
    colors = [t["orange"], t["blue"], t["green"]]
    rows = []
    for i, o in enumerate(opts[:3]):
        y = 58 + i * 28
        v = int(o.get("votes", 0))
        filled = max(1, round(18 * (v / total)))
        col = colors[i]
        segs = "".join(
            f'<rect x="{374 + s * 34}" y="{y - 11}" width="26" height="16" rx="3" fill="{col if s < filled else t["led_off"]}"/>'
            for s in range(18)
        )
        rows.append(
            f'<rect x="42" y="{y - 13}" width="26" height="20" rx="4" fill="{col}"/>'
            f'<text x="55" y="{y + 1}" class="mono" font-size="11" font-weight="800" fill="#FFFFFF" text-anchor="middle">{esc(o["id"])}</text>'
            f'<text x="80" y="{y + 1}" class="sans" font-size="13" font-weight="800" fill="{t["ink"]}">{esc(o["label"])}</text>'
            f'<text x="220" y="{y + 1}" class="mono" font-size="10.5" fill="{t["muted"]}">{esc(o["sub"])}</text>'
            f'{segs}'
            f'<text x="1156" y="{y + 1}" class="mono" font-size="12" font-weight="800" fill="{t["ink"]}" text-anchor="end">{v:02d}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 138" width="1200" height="138" role="img" aria-label="Hardware Build Ballot ({m})">
  <style>{FONTS}</style>
  <rect x="2" y="2" width="1196" height="134" rx="18" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.5"/>
  <text x="42" y="29" class="mono" font-size="10.5" font-weight="800" fill="{t['muted']}" letter-spacing="1.4">BUILD BALLOT · LIVE LED METER</text>
  <text x="1156" y="29" class="mono" font-size="10.5" font-weight="700" fill="{t['orange']}" text-anchor="end">{sum(int(o.get("votes", 0)) for o in opts):02d} VOTES</text>
  {"".join(rows)}
</svg>
"""


def timecode(t: dict, m: str) -> str:
    ticks = "".join(
        f'<line x1="{60 + i*27}" y1="22" x2="{60 + i*27}" y2="{34 if i % 4 == 0 else 28}" stroke="{t["border"]}" stroke-width="1.2"/>'
        for i in range(41)
    )
    stops = [
        (168, "2022", "GLA", t["muted"]),
        (464, "2024", "IS", t["blue"]),
        (760, "2025", "IM", t["amber"]),
        (1040, "2026", "VMHUB ●", t["green"]),
    ]
    marks = "".join(
        f'<circle cx="{x}" cy="54" r="6.5" fill="{col}" stroke="{t["panel"]}" stroke-width="2"/>'
        f'<text x="{x}" y="79" class="mono" font-size="11" font-weight="700" fill="{t["muted"]}" text-anchor="middle">{yr}</text>'
        f'<text x="{x}" y="97" class="sans" font-size="13.5" font-weight="800" fill="{t["ink"]}" text-anchor="middle">{lbl}</text>'
        for x, yr, lbl, col in stops
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 112" width="1200" height="112" role="img" aria-label="Timecode Journey ({m})">
  <style>
    {FONTS}
    @keyframes headSweep {{
      0%,100% {{ transform: translateX(0px); }}
      50% {{ transform: translateX(872px); }}
    }}
    .head {{ animation: headSweep 9s ease-in-out infinite; }}
  </style>
  <rect x="2" y="2" width="1196" height="108" rx="16" fill="{t['chassis']}" stroke="{t['border']}" stroke-width="1.4"/>
  {ticks}
  <line x1="168" y1="54" x2="1040" y2="54" stroke="{t['border']}" stroke-width="3" stroke-linecap="round"/>
  <rect x="166" y="16" width="4" height="44" rx="2" fill="{t['orange']}" class="head"/>
  {marks}
</svg>
"""


def chassis_foot(t: dict, m: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 58" width="1200" height="58" role="img" aria-label="KB-26 Serial Plate ({m})">
  <style>{FONTS}</style>
  <rect x="2" y="2" width="1196" height="54" rx="14" fill="{t['chassis']}" stroke="{t['border']}" stroke-width="1.3"/>
  {screws(1200, 58, t, 18)}
  <circle cx="52" cy="29" r="4" fill="{t['orange']}"/>
  <text x="66" y="33" class="mono" font-size="11" font-weight="700" fill="{t['sub']}" letter-spacing="1.4">SERIAL: KB–26 · REV 2026</text>
  <text x="1148" y="33" class="mono" font-size="11" font-weight="700" fill="{t['muted']}" text-anchor="end" letter-spacing="1.2">KUSH-Q-37 · NOIDA, IN</text>
</svg>
"""


def img_tag(stem: str, alt: str, edition: str, width: str = "100%") -> str:
    if edition == "auto":
        return (
            f'<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/{stem}-dark.svg" />'
            f'<img src="./assets/{stem}-light.svg" alt="{alt}" width="{width}" /></picture>'
        )
    return f'<img src="./assets/{stem}-{edition}.svg" alt="{alt}" width="{width}" />'


def skill_strip(edition: str) -> str:
    base = "https://skillicons.dev/icons?i=ts,js,py,java,postgres,nextjs,react,tailwind,threejs,nestjs,nodejs,express,flask,redis,mongodb,prisma,docker,githubactions,vercel,vitest&perline=10"
    if edition == "auto":
        return (
            f'<picture><source media="(prefers-color-scheme: dark)" srcset="{base}&theme=dark" />'
            f'<img src="{base}&theme=light" alt="Stack" /></picture>'
        )
    return f'<img src="{base}&theme={edition}" alt="Stack" />'


def build_readme(edition: str) -> str:
    # Theme Switcher Segmented Control (Active highlights in Signal Orange #FF4F17)
    auto_c = "FF4F17" if edition == "auto" else "57534E"
    dark_c = "FF4F17" if edition == "dark" else "1A1C20"
    light_c = "FF4F17" if edition == "light" else "D4D0C8"

    switcher = (
        f'<p align="center">\n'
        f'  <a href="https://github.com/KUSH-Q-37"><img src="https://img.shields.io/badge/AUTO-{auto_c}?style=for-the-badge" alt="Auto Theme" /></a>\n'
        f'  <a href="https://github.com/KUSH-Q-37/KUSH-Q-37/blob/main/DARK.md"><img src="https://img.shields.io/badge/DARK_MODE-{dark_c}?style=for-the-badge" alt="Dark Mode" /></a>\n'
        f'  <a href="https://github.com/KUSH-Q-37/KUSH-Q-37/blob/main/LIGHT.md"><img src="https://img.shields.io/badge/LIGHT_MODE-{light_c}?style=for-the-badge" alt="Light Mode" /></a>\n'
        f'</p>'
    )

    return f"""<div align="center">

{switcher}

{img_tag("deck-header", "KB-26 — Kush Bhardwaj", edition)}

<br />

<p align="center">
  <a href="https://kush-bhardwaj.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-141413?style=flat-square&logo=vercel&logoColor=FF4F17" alt="Portfolio" /></a>
  <a href="https://drive.google.com/file/d/1PknSb507bcUSj_iyCeuMCJZNmvIw_pl4/view?usp=drive_link"><img src="https://img.shields.io/badge/Resume-FF4F17?style=flat-square&logo=googledrive&logoColor=FFFFFF" alt="Resume" /></a>
  <a href="https://www.linkedin.com/in/kush-bhardwaj-73a65628b/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square" alt="LinkedIn" /></a>
  <a href="https://leetcode.com/u/kush968/"><img src="https://img.shields.io/badge/LeetCode-1A1C20?style=flat-square&logo=leetcode&logoColor=FBBF24" alt="LeetCode" /></a>
  <a href="https://www.hackerrank.com/profile/khush7217553287"><img src="https://img.shields.io/badge/HackerRank-16A34A?style=flat-square&logo=hackerrank&logoColor=FFFFFF" alt="HackerRank" /></a>
  <a href="https://www.kaggle.com/certification/badges/kushbhardwaj72/30"><img src="https://img.shields.io/badge/Kaggle-1D4ED8?style=flat-square&logo=kaggle&logoColor=FFFFFF" alt="Kaggle" /></a>
  <a href="https://kush-bhardwaj.vercel.app/#contact"><img src="https://img.shields.io/badge/Contact-141413?style=flat-square&logo=gmail&logoColor=FFFFFF" alt="Contact" /></a>
</p>

<br />

<p align="center">
  <a href="https://pricetrail-tau.vercel.app">{img_tag("crt-pricetrail", "PriceTrail", edition, "49%")}</a>
  <a href="https://mindtrack-eight-theta.vercel.app">{img_tag("crt-mindtrack", "MindTrack", edition, "49%")}</a>
</p>

<p align="center">
  <a href="https://kush-bhardwaj.vercel.app/">{img_tag("crt-webgl", "3D Portfolio", edition, "49%")}</a>
  <a href="https://github.com/KUSH-Q-37/Data-Science/blob/main/Data_Science_Complete_Guide.pdf">{img_tag("crt-datalab", "Data Lab", edition, "49%")}</a>
</p>

<sub>
  <a href="https://github.com/KUSH-Q-37/pricetrail">PriceTrail</a> &nbsp;·&nbsp;
  <a href="https://github.com/KUSH-Q-37/mindwell">MindTrack</a> &nbsp;·&nbsp;
  <a href="https://github.com/KUSH-Q-37/animations">3D Folio</a> &nbsp;·&nbsp;
  <a href="https://github.com/KUSH-Q-37/Data-Science">Data Lab</a> &nbsp;·&nbsp;
  <a href="https://github.com/KUSH-Q-37/Integramind">IntegraMind</a> &nbsp;·&nbsp;
  <a href="https://github.com/KUSH-Q-37/WebChats">WebChats</a>
</sub>

<br /><br />

{img_tag("rack-patch", "Stack Patchboard", edition)}

<br /><br />

{skill_strip(edition)}

<br /><br />

{img_tag("ballot-unit", "Build Ballot", edition)}

<p align="center">
  <a href="https://github.com/KUSH-Q-37/KUSH-Q-37/issues/new?title=%5BVOTE%5D+A&body=Submit+to+vote+for+CLI+DECK."><img src="https://img.shields.io/badge/VOTE_A-CLI_DECK-FF4F17?style=flat-square" alt="Vote A" /></a>
  &nbsp;
  <a href="https://github.com/KUSH-Q-37/KUSH-Q-37/issues/new?title=%5BVOTE%5D+B&body=Submit+to+vote+for+WEBGPU+LAB."><img src="https://img.shields.io/badge/VOTE_B-WEBGPU_LAB-1D4ED8?style=flat-square" alt="Vote B" /></a>
  &nbsp;
  <a href="https://github.com/KUSH-Q-37/KUSH-Q-37/issues/new?title=%5BVOTE%5D+C&body=Submit+to+vote+for+RAG+COPILOT."><img src="https://img.shields.io/badge/VOTE_C-RAG_COPILOT-16A34A?style=flat-square" alt="Vote C" /></a>
</p>

<br />

{img_tag("timecode", "2022–2026 Timecode", edition)}

<br /><br />

{img_tag("chassis-foot", "KB-26 Serial Plate", edition)}

</div>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    ballot = json.loads(BALLOT_PATH.read_text(encoding="utf-8"))
    count = 0
    for mode, theme in THEMES.items():
        svgs = {
            f"deck-header-{mode}.svg": deck_header(theme, mode),
            f"crt-pricetrail-{mode}.svg": crt_pricetrail(theme, mode),
            f"crt-mindtrack-{mode}.svg": crt_mindtrack(theme, mode),
            f"crt-webgl-{mode}.svg": crt_webgl(theme, mode),
            f"crt-datalab-{mode}.svg": crt_datalab(theme, mode),
            f"rack-patch-{mode}.svg": rack_patch(theme, mode),
            f"ballot-unit-{mode}.svg": ballot_unit(ballot, theme, mode),
            f"timecode-{mode}.svg": timecode(theme, mode),
            f"chassis-foot-{mode}.svg": chassis_foot(theme, mode),
        }
        for name, content in svgs.items():
            ET.fromstring(content)
            assert "<script" not in content.lower()
            assert "foreignobject" not in content.lower()
            assert "@import" not in content.lower()
            (ASSETS / name).write_text(content, encoding="utf-8")
            count += 1

    for fname, edition in [("README.md", "auto"), ("DARK.md", "dark"), ("LIGHT.md", "light")]:
        (ROOT / fname).write_text(build_readme(edition), encoding="utf-8")

    print(f"Generated & XML-validated {count} KB-26 SVGs + README.md / DARK.md / LIGHT.md")


if __name__ == "__main__":
    main()
