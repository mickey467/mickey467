"""Generate the custom SVG assets used by the profile README.

Run from the repository root:  python3 scripts/build_assets.py
Every SVG in assets/ is rebuilt from the data in this file, so edit text,
numbers or colours here rather than in the SVGs themselves.

GitHub renders README SVGs through <img>, so the files can use inline CSS
animation but no scripts, web fonts or external resources.
"""

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

# ---------------------------------------------------------------- identity --
INK = "#0A0D14"
PANEL = "#0F1420"
LINE = "#1E2636"
TEXT = "#E8EDF5"
MUTED = "#8A94A8"
MINT = "#6EF2C4"
VIOLET = "#8E7CFF"
AMBER = "#FFB86B"

SANS = "'Inter','Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"

THEMES = {
    "dark": {"bg": "none", "text": TEXT, "muted": MUTED, "line": LINE, "num": "#2A3346"},
    "light": {"bg": "none", "text": "#0B1220", "muted": "#5B6578", "line": "#D5DBE6", "num": "#C9D1DE"},
}


def t(s):
    return escape(str(s))


def svg(w, h, body, style="", label=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{t(label)}">\n'
        f"<style>{style}</style>\n{body}\n</svg>\n"
    )


def defs_common():
    return f"""
<defs>
  <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{MINT}"/><stop offset="1" stop-color="{VIOLET}"/>
  </linearGradient>
  <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{MINT}" stop-opacity="0"/>
    <stop offset=".5" stop-color="{MINT}" stop-opacity=".9"/>
    <stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/>
  </linearGradient>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
    <circle cx="1.5" cy="1.5" r="1.2" fill="#ffffff" opacity=".06"/>
  </pattern>
  <radialGradient id="glow" cx=".85" cy=".2" r=".7">
    <stop offset="0" stop-color="{VIOLET}" stop-opacity=".22"/>
    <stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glow2" cx=".05" cy=".95" r=".6">
    <stop offset="0" stop-color="{MINT}" stop-opacity=".12"/>
    <stop offset="1" stop-color="{MINT}" stop-opacity="0"/>
  </radialGradient>
</defs>"""


def frame(w, h, r=18):
    return f"""
<rect width="{w}" height="{h}" rx="{r}" fill="{INK}"/>
<rect width="{w}" height="{h}" rx="{r}" fill="url(#dots)"/>
<rect width="{w}" height="{h}" rx="{r}" fill="url(#glow)"/>
<rect width="{w}" height="{h}" rx="{r}" fill="url(#glow2)"/>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{r}" fill="none" stroke="{LINE}"/>"""


BASE_STYLE = f"""
.sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}
.blink{{animation:blink 1.6s steps(2,start) infinite}}
@keyframes blink{{to{{visibility:hidden}}}}
.pulse{{animation:pulse 2.4s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
.flow{{stroke-dasharray:6 8;animation:flow 1.2s linear infinite}}
@keyframes flow{{to{{stroke-dashoffset:-28}}}}
.rise{{animation:rise .8s ease-out both}}
@keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important;opacity:1!important}}}}
"""


# -------------------------------------------------------------------- hero --
def hero():
    W, H = 1280, 520
    # ViT patch grid with attention "heat" moving across it
    cells = []
    gx, gy, n, s, gap = 868, 136, 7, 28, 6
    import math

    for r in range(n):
        for c in range(n):
            d = math.hypot(r - 3, c - 3.4)
            delay = round((r * 0.17 + c * 0.11) % 2.4, 2)
            base = max(0.08, 0.55 - d * 0.1)
            cells.append(
                f'<rect x="{gx + c*(s+gap)}" y="{gy + r*(s+gap)}" width="{s}" height="{s}" rx="5" '
                f'fill="{MINT if (r + c) % 3 else VIOLET}" opacity="{base:.2f}" class="heat" '
                f'style="animation-delay:{delay}s"/>'
            )
    grid_w = n * (s + gap) - gap
    gx2 = gx + grid_w
    gcy = gy + grid_w / 2
    # agent column
    ax = 1206
    nodes = [gcy - 80, gcy, gcy + 80]
    links = "".join(
        f'<path d="M{gx2+6} {gcy} C {gx2+40} {gcy}, {ax-50} {y}, {ax-14} {y}" fill="none" '
        f'stroke="url(#accent)" stroke-width="1.6" class="flow" style="animation-delay:{i*.3}s"/>'
        for i, y in enumerate(nodes)
    )
    agents = "".join(
        f'<circle cx="{ax}" cy="{y}" r="13" fill="{INK}" stroke="{c}" stroke-width="2"/>'
        f'<circle cx="{ax}" cy="{y}" r="5" fill="{c}" class="pulse" style="animation-delay:{i*.5}s"/>'
        for i, (y, c) in enumerate(zip(nodes, [MINT, VIOLET, AMBER]))
    )
    style = BASE_STYLE + f"""
.heat{{animation:heat 2.4s ease-in-out infinite}}
@keyframes heat{{0%,100%{{opacity:.12}}45%{{opacity:.9}}}}
.scan{{animation:scan 4s ease-in-out infinite}}
@keyframes scan{{0%{{transform:translateX(0)}}50%{{transform:translateX({grid_w-4}px)}}100%{{transform:translateX(0)}}}}
.r1{{animation-delay:.1s}} .r2{{animation-delay:.35s}} .r3{{animation-delay:.6s}} .r4{{animation-delay:.9s}} .r5{{animation-delay:1.2s}}
"""
    chips = [
        ("TOP 20", "Egypt AIC-4 · national"),
        ("0.8001", "macro ROC-AUC · knee MRI"),
        ("96%", "fine-tuned ViT-B/16"),
    ]
    chip_svg = ""
    x = 64
    for big, small in chips:
        wbox = 214
        chip_svg += (
            f'<g class="rise r5"><rect x="{x}" y="398" width="{wbox}" height="74" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
            f'<text x="{x+18}" y="432" class="sans" font-size="26" font-weight="700" fill="{AMBER}">{t(big)}</text>'
            f'<text x="{x+18}" y="457" class="mono" font-size="13" fill="{MUTED}">{t(small)}</text></g>'
        )
        x += wbox + 14
    body = f"""{defs_common()}{frame(W, H, 22)}
<g class="mono" font-size="15" letter-spacing="2.5" fill="{MUTED}">
  <text x="64" y="74" class="rise r1">MICHEAL EHAB TAWFIK  /  AI · ML ENGINEER</text>
  <text x="{W-64}" y="74" text-anchor="end" class="rise r1">CAIRO · EG</text>
</g>
<line x1="64" y1="94" x2="{W-64}" y2="94" stroke="{LINE}"/>
<g class="sans" font-weight="800" letter-spacing="-1.5">
  <text x="62" y="172" font-size="58" fill="{TEXT}" class="rise r2">I train the models.</text>
  <text x="62" y="240" font-size="58" fill="{TEXT}" class="rise r3">Then I engineer the</text>
  <text x="62" y="308" font-size="58" fill="url(#accent)" class="rise r3">systems around them.</text>
</g>
<text x="64" y="360" class="sans rise r4" font-size="20" fill="{MUTED}">Computer vision · NLP · agentic LLM systems · backend engineering</text>
{chip_svg}
<g class="rise r4">
  <text x="{gx}" y="{gy-22}" class="mono" font-size="13" letter-spacing="2" fill="{MUTED}">PATCHES → ATTENTION → AGENTS</text>
  {''.join(cells)}
  <rect x="{gx-2}" y="{gy-8}" width="4" height="{grid_w+16}" rx="2" fill="{MINT}" opacity=".85" class="scan"/>
  {links}{agents}
</g>
<g class="rise r5">
  <circle cx="{gx+5}" cy="436" r="5" fill="{MINT}" class="blink"/>
  <text x="{gx+20}" y="441" class="mono" font-size="14" fill="{TEXT}">now: multi-agent security framework</text>
  <text x="{gx+20}" y="462" class="mono" font-size="13" fill="{MUTED}">graduation project · 8-member team</text>
</g>
"""
    return svg(W, H, body, style, "Micheal Ehab Tawfik — I train the models, then engineer the systems around them.")


# --------------------------------------------------------- section headers --
SECTIONS = [
    ("01", "about", "Engineering story", "who / how"),
    ("02", "work", "Featured engineering", "selected projects"),
    ("03", "arsenal", "Technical arsenal", "tools I reach for"),
    ("04", "record", "Results & credentials", "competitions · certs · experience"),
    ("05", "now", "Current focus", "in progress"),
    ("06", "activity", "Commit signal", "live from GitHub"),
    ("07", "contact", "Open channel", "let's talk"),
]


def header(num, key, title, cap, theme):
    th = THEMES[theme]
    W, H = 1280, 120
    style = BASE_STYLE + """
.sw{animation:sw 3.5s ease-in-out infinite}
@keyframes sw{0%{transform:translateX(-260px)}100%{transform:translateX(1280px)}}
"""
    body = f"""{defs_common()}
<text x="0" y="96" class="sans" font-size="96" font-weight="800" fill="none" stroke="{th['num']}" stroke-width="1.5" letter-spacing="-4">{num}</text>
<text x="150" y="62" class="mono" font-size="15" letter-spacing="3" fill="{MINT if theme == 'dark' else '#0E9F74'}">§{num} · {t(key.upper())}</text>
<text x="150" y="100" class="sans" font-size="36" font-weight="750" fill="{th['text']}" letter-spacing="-.5">{t(title)}</text>
<text x="{W}" y="100" text-anchor="end" class="mono" font-size="15" fill="{th['muted']}">{t(cap)}</text>
<rect x="0" y="116" width="{W}" height="1.5" fill="{th['line']}"/>
<rect x="0" y="115" width="240" height="3" rx="1.5" fill="url(#sweep)" class="sw"/>
"""
    return svg(W, H, body, style, f"{num} {title}")


# ----------------------------------------------------------- project cards --
PROJECTS = [
    {
        "slug": "knee-mri",
        "idx": "P/01",
        "kind": "MEDICAL IMAGING · AGENTIC AI · RSNA KAGGLE",
        "title": "Agentic Knee MRI Analysis & Reporting",
        "lines": [
            "12-label abnormality detector over sagittal, coronal & axial DICOM series,",
            "wrapped in a LangGraph agent that writes evidence-cited radiology reports.",
        ],
        "stack": "DINOv2-336 · LoRA · multi-view fusion · LangGraph · 4× MCP · FAISS RAG",
        "metric": "0.8001",
        "mlabel": ["gold 5-fold OOF", "macro ROC-AUC"],
    },
    {
        "slug": "uav-tracker",
        "idx": "P/02",
        "kind": "COMPUTER VISION · EGYPT AIC-4 NATIONAL COMPETITION",
        "title": "UAV Aerial Object Tracker",
        "lines": [
            "Lightweight single-object tracker for drone footage: fast motion,",
            "occlusion, tiny targets — under <10M params, <20 GFLOPs, <30 ms.",
        ],
        "stack": "SGLAtrack · DeiT ViT backbone · UAV123 · DTB70 · UAVTrack112",
        "metric": "TOP 20",
        "mlabel": ["national ranking", "AUC = 0.766"],
    },
    {
        "slug": "vuln-agents",
        "idx": "P/03",
        "kind": "MULTI-AGENT SYSTEMS · SECURITY · GRADUATION PROJECT",
        "title": "Autonomous Vulnerability Remediation",
        "lines": [
            "Agents that find vulnerabilities, generate patches, then independently",
            "verify them in a sandbox — a human approves before anything merges.",
        ],
        "stack": "PydanticAI · A2A · MCP · FastAPI · pgvector · Neo4j · Redis · Docker",
        "metric": "3 agents",
        "mlabel": ["specialised agents", "knowledge · fix · verify"],
    },
    {
        "slug": "monuments",
        "idx": "P/04",
        "kind": "VISION TRANSFORMERS · RAG · DEPLOYED ON HUGGING FACE",
        "title": "Egyptian Monument Guide",
        "lines": [
            "ViT re-implemented from the paper's equations, then a fine-tuned ViT-B/16",
            "routes by confidence into a grounded FAISS + LLaMA 3.3 70B narrator.",
        ],
        "stack": "PyTorch · ViT-B/16 · SentenceTransformers · FAISS · NVIDIA NIM · Gradio",
        "metric": "96%",
        "mlabel": ["test accuracy", "22 classes · 5 epochs"],
    },
    {
        "slug": "bella",
        "idx": "P/05",
        "kind": "EMBEDDED SYSTEMS · VOICE AI · TM4C123 + BLUETOOTH",
        "title": "Bella: Voice-Controlled Home Assistant",
        "lines": [
            "Speak to switch real appliances: local Whisper STT, a tool-calling agent,",
            "bare-metal TM4C123 firmware over HC-05, replies spoken back with Piper.",
        ],
        "stack": "Faster-Whisper · Piper · OpenRouter LLM · Pydantic · PySerial · PySide6 · C",
        "metric": "11 tools",
        "mlabel": ["ACK-confirmed tools", "42 pytest tests"],
    },
]


def card(p):
    W, H = 1280, 330
    style = BASE_STYLE + """
.sw{animation:sw 5s linear infinite}
@keyframes sw{from{transform:translateX(-300px)}to{transform:translateX(1280px)}}
"""
    lines = "".join(
        f'<text x="56" y="{168 + i*30}" class="sans" font-size="20" fill="{MUTED}">{t(l)}</text>'
        for i, l in enumerate(p["lines"])
    )
    mfs = 76 if len(p["metric"]) <= 6 else 62
    body = f"""{defs_common()}{frame(W, H)}
<text x="56" y="62" class="mono" font-size="15" letter-spacing="2.5" fill="{MINT}">{t(p['idx'])}</text>
<text x="128" y="62" class="mono" font-size="15" letter-spacing="2.5" fill="{MUTED}">{t(p['kind'])}</text>
<text x="56" y="120" class="sans" font-size="40" font-weight="800" letter-spacing="-1" fill="{TEXT}">{t(p['title'])}</text>
{lines}
<rect x="56" y="244" width="820" height="42" rx="10" fill="{PANEL}" stroke="{LINE}"/>
<text x="74" y="271" class="mono" font-size="15" fill="{TEXT}">{t(p['stack'])}</text>
<line x1="930" y1="48" x2="930" y2="{H-48}" stroke="{LINE}"/>
<text x="{W-56}" y="168" text-anchor="end" class="sans" font-size="{mfs}" font-weight="800" letter-spacing="-2" fill="{AMBER}">{t(p['metric'])}</text>
<text x="{W-56}" y="214" text-anchor="end" class="mono" font-size="16" fill="{TEXT}">{t(p['mlabel'][0])}</text>
<text x="{W-56}" y="240" text-anchor="end" class="mono" font-size="16" fill="{MUTED}">{t(p['mlabel'][1])}</text>
<text x="{W-56}" y="286" text-anchor="end" class="mono" font-size="14" fill="{MINT}">open notes ↓</text>
<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<g clip-path="url(#c)"><rect x="0" y="{H-3}" width="300" height="3" fill="url(#sweep)" class="sw"/></g>
"""
    return svg(W, H, body, style, p["title"])


# -------------------------------------------- knee MRI architecture diagram --
def knee_flow():
    W, H = 1280, 520
    cy = 240
    style = BASE_STYLE
    def box(x, y, w, h, title, sub, color=TEXT, stroke=LINE):
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{PANEL}" stroke="{stroke}"/>'
        s += f'<text x="{x+18}" y="{y+32}" class="sans" font-size="18" font-weight="700" fill="{color}">{t(title)}</text>'
        for i, line in enumerate(sub):
            s += f'<text x="{x+18}" y="{y+58+i*22}" class="mono" font-size="14" fill="{MUTED}">{t(line)}</text>'
        return s
    def link(d, delay=0, color="url(#accent)"):
        return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" class="flow" style="animation-delay:{delay}s"/>'

    servers = [
        ("DICOM metadata", "series · acquisition"),
        ("Model inference", "Model G · 12 labels"),
        ("FAISS medical RAG", "916 chunks · 9 PDFs"),
        ("MRI viewer control", "slice · series nav"),
    ]
    srv = ""
    for i, (a, b) in enumerate(servers):
        y = 80 + i * 84
        srv += box(796, y, 230, 68, a, [b])
        srv += link(f"M736 {cy} C 766 {cy}, 766 {y+34}, 796 {y+34}", i * 0.25)
        srv += f'<circle cx="796" cy="{y+34}" r="4" fill="{MINT}" class="pulse" style="animation-delay:{i*.4}s"/>'

    body = f"""{defs_common()}{frame(W, H)}
<text x="40" y="44" class="mono" font-size="14" letter-spacing="2.5" fill="{MUTED}">P/01 · SYSTEM MAP</text>
<text x="{W-40}" y="44" text-anchor="end" class="mono" font-size="14" fill="{MUTED}">validated with 60+ pytest tests</text>
{box(40, cy-75, 200, 150, "DICOM study", ["sagittal", "coronal", "axial", "→ 2.5D slices"])}
{link(f"M240 {cy} L 290 {cy}")}
{box(290, cy-95, 220, 190, "Model G", ["DINOv2-336 + LoRA", "label-specific", "view attention", "+ MRI metadata", "5-fold ensemble"], AMBER, "#3a3020")}
{link(f"M510 {cy} L 540 {cy}", .3)}
{box(540, cy-58, 196, 116, "LangGraph agent", ["plans tool calls", "pauses for missing", "demographics"], MINT, "#1d3b33")}
{srv}
{link(f"M1026 {cy} L 1060 {cy}", .6)}
{box(1060, cy-100, 180, 200, "Report", ["Study Info", "Findings", "Impression", "Evidence ⟶ cited", "", "+ scoped chat"], TEXT)}
<text x="40" y="{H-48}" class="mono" font-size="14" fill="{MUTED}">58 gold-labelled studies → confidence-weighted LLM soft labels for the rest; gold kept for validation.</text>
<text x="40" y="{H-24}" class="mono" font-size="14" fill="{MUTED}">4 MCP servers · agent resumes after asking the user · follow-up chat drives the MRI viewer.</text>
"""
    return svg(W, H, body, style, "Knee MRI system architecture")


# ------------------------------------------------------------ numbers band --
def numbers():
    W, H = 1280, 170
    items = [
        ("TOP 20", "AIC-4 national AI", "competition"),
        ("0.8001", "knee MRI macro", "ROC-AUC (OOF)"),
        ("0.902", "mAP@0.5 · YOLOv11m", "clamp detection"),
        ("<30 ms", "UAV tracker", "latency budget"),
        ("4", "certifications", "NVIDIA DLI · PyTorch · Claude"),
    ]
    cw = W / len(items)
    style = BASE_STYLE + "".join(f".d{i}{{animation-delay:{.15*i:.2f}s}}" for i in range(len(items)))
    cells = ""
    for i, (big, a, b) in enumerate(items):
        x = i * cw
        cells += f'<g class="rise d{i}">'
        if i:
            cells += f'<line x1="{x}" y1="34" x2="{x}" y2="{H-34}" stroke="{LINE}"/>'
        cells += (
            f'<text x="{x+cw/2}" y="82" text-anchor="middle" class="sans" font-size="44" font-weight="800" '
            f'letter-spacing="-1" fill="{AMBER if i % 2 == 0 else MINT}">{t(big)}</text>'
            f'<text x="{x+cw/2}" y="114" text-anchor="middle" class="mono" font-size="15" fill="{TEXT}">{t(a)}</text>'
            f'<text x="{x+cw/2}" y="136" text-anchor="middle" class="mono" font-size="15" fill="{MUTED}">{t(b)}</text></g>'
        )
    body = f"{defs_common()}{frame(W, H)}{cells}"
    return svg(W, H, body, style, "Key results")


# ---------------------------------------------------------------- timeline --
def timeline():
    W, H = 1280, 330
    events = [
        ("2024–25", "Embedded portfolio", ["regulated DC PSU PCB", "solar tracker +30%"], MUTED),
        ("Summer '25", "NTI · Data Analytics", ["5+ dashboards", "reporting time −40%"], TEXT),
        ("Jan–Feb '26", "ITI × NVIDIA DLI", ["Generative AI trainee", "35-hour program"], MINT),
        ("2026", "AIC-4 · Kaggle", ["Top 20 nationally", "AUC 0.766"], AMBER),
        ("2026", "RSNA Knee MRI", ["0.8001 macro AUC", "agentic reporting"], AMBER),
        ("2026 →", "Graduation project", ["multi-agent security", "implementation phase"], VIOLET),
    ]
    style = BASE_STYLE + "".join(f".e{i}{{animation-delay:{.2*i:.1f}s}}" for i in range(len(events)))
    x0, x1, y = 140, W - 140, 120
    step = (x1 - x0) / (len(events) - 1)
    body = f"""{defs_common()}{frame(W, H)}
<text x="40" y="52" class="mono" font-size="14" letter-spacing="2.5" fill="{MUTED}">TRAJECTORY</text>
<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{LINE}" stroke-width="2"/>
<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="url(#accent)" stroke-width="2" class="flow"/>
"""
    for i, (when, what, sub, c) in enumerate(events):
        x = x0 + i * step
        body += f'<g class="rise e{i}">'
        body += f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}" stroke="{c}" stroke-width="2"/>'
        body += f'<circle cx="{x}" cy="{y}" r="3.5" fill="{c}" class="pulse" style="animation-delay:{i*.3}s"/>'
        body += f'<text x="{x}" y="{y-26}" text-anchor="middle" class="mono" font-size="14" fill="{MUTED}">{t(when)}</text>'
        body += f'<text x="{x}" y="{y+46}" text-anchor="middle" class="sans" font-size="18" font-weight="700" fill="{TEXT}">{t(what)}</text>'
        for j, s in enumerate(sub):
            body += f'<text x="{x}" y="{y+74+j*22}" text-anchor="middle" class="mono" font-size="13.5" fill="{MUTED}">{t(s)}</text>'
        body += "</g>"
    body += f'<text x="40" y="{H-28}" class="mono" font-size="13.5" fill="{MUTED}">B.Eng. Computer Engineering · Ain Shams University · expected June 2027</text>'
    return svg(W, H, body, style, "Career timeline")


# ------------------------------------------------------------ now terminal --
def now():
    W, H = 1280, 330
    lines = [
        ("$", "status --now", TEXT),
        ("▸", "building   multi-agent vulnerability remediation framework — design done, implementing", MINT),
        ("▸", "competing  AIC-4 UAV single-object tracker under hard latency / FLOP budgets", AMBER),
        ("▸", "deepening  agent protocols: MCP · A2A · PydanticAI · Claude API tool use", VIOLET),
        ("▸", "seeking    AI engineering · computer vision · NLP internship", TEXT),
    ]
    style = BASE_STYLE + "".join(
        f".l{i}{{animation:show 12s steps(1) {0.9*i:.1f}s infinite backwards}}" for i in range(len(lines))
    ) + "@keyframes show{0%{opacity:0}1%{opacity:1}96%{opacity:1}100%{opacity:0}}"
    body = f"""{defs_common()}
<rect width="{W}" height="{H}" rx="18" fill="{INK}"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{LINE}"/>
<rect x="1" y="1" width="{W-2}" height="46" rx="17" fill="{PANEL}"/>
<rect x="1" y="30" width="{W-2}" height="17" fill="{PANEL}"/>
<circle cx="32" cy="24" r="7" fill="#FF5F57"/><circle cx="56" cy="24" r="7" fill="#FEBC2E"/><circle cx="80" cy="24" r="7" fill="#28C840"/>
<text x="{W/2}" y="29" text-anchor="middle" class="mono" font-size="14" fill="{MUTED}">micheal@lab: ~/now</text>
"""
    for i, (p, s, c) in enumerate(lines):
        y = 100 + i * 44
        body += (
            f'<g class="l{i}"><text x="40" y="{y}" class="mono" font-size="19" fill="{MINT if p == "$" else c}">{t(p)}</text>'
            f'<text x="70" y="{y}" class="mono" font-size="19" fill="{c if p != "$" else TEXT}">{t(s)}</text></g>'
        )
    body += f'<rect x="70" y="{100 + len(lines)*44 - 18}" width="11" height="22" fill="{MINT}" class="blink"/>'
    return svg(W, H, body, style, "Current focus")


# ----------------------------------------------------------------- buttons --
BUTTONS = [
    ("linkedin", "LinkedIn", "in"),
    ("email", "Email", "@"),
    ("portfolio", "Portfolio", "◐"),
    ("huggingface", "Hugging Face", "HF"),
    ("github", "GitHub", "</>"),
]


def button(key, label, glyph):
    w = 64 + len(label) * 11 + 40
    H = 52
    style = BASE_STYLE
    body = f"""{defs_common()}
<rect x=".75" y=".75" width="{w-1.5}" height="{H-1.5}" rx="26" fill="{INK}" stroke="url(#accent)" stroke-width="1.5"/>
<circle cx="27" cy="26" r="15" fill="{PANEL}" stroke="{LINE}"/>
<text x="27" y="31" text-anchor="middle" class="mono" font-size="{13 if len(glyph) < 3 else 10}" font-weight="700" fill="{MINT}">{t(glyph)}</text>
<text x="52" y="32" class="sans" font-size="17" font-weight="650" fill="{TEXT}">{t(label)}</text>
<text x="{w-22}" y="32" text-anchor="middle" class="sans" font-size="16" fill="{MUTED}">↗</text>
"""
    return svg(w, H, body, style, label)


# -------------------------------------------------------------------- main --
def main():
    OUT.mkdir(exist_ok=True)
    files = {
        "hero.svg": hero(),
        "numbers.svg": numbers(),
        "knee-flow.svg": knee_flow(),
        "timeline.svg": timeline(),
        "now.svg": now(),
    }
    for num, key, title, cap in SECTIONS:
        for theme in THEMES:
            files[f"h-{key}-{theme}.svg"] = header(num, key, title, cap, theme)
    for p in PROJECTS:
        files[f"card-{p['slug']}.svg"] = card(p)
    for key, label, glyph in BUTTONS:
        files[f"btn-{key}.svg"] = button(key, label, glyph)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"wrote {len(files)} files to {OUT}")


if __name__ == "__main__":
    main()
