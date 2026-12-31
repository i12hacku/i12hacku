"""Generates the profile README SVGs (light + dark) into ./assets and ./assets/dark.

Edit the CONTENT section below, then run:  python build.py
"""
from pathlib import Path
from textwrap import wrap
from html import escape

# ───────────────────────── CONTENT ─────────────────────────
NAME = "Pulitha Mohotti"
TAGLINE = "Freelance Full Stack & IoT Developer."
LOCATION = "SRI LANKA — REMOTE"
SITE = "pulithamohotti.com"
GITHUB = "pulithamohotti"

FOCUS = "web apps · mobile apps · IoT solutions · automation"
STATUS = "available for freelance · contracts · collaboration"
FOOT_TAGS = ["WEB", "MOBILE", "IOT", "AUTOMATION"]

BIO = [
    ("freelance full stack & IoT developer based in Sri Lanka.", "bone", 16),
    ("building websites, web apps, mobile apps and connected devices.", "bone", 16),
    ("bridging software and hardware — from sensors to the cloud to your phone.", "muted", 15),
]
WHOAMI_ROWS = [
    ("OFFERS", "web apps · mobile apps · IoT solutions · automation", "bone"),
    ("INTO", "automation · embedded systems · cloud · web security", "bone"),
    ("STATUS", STATUS, "accent"),
    ("STATS", "3+ years · 10+ projects shipped · 4 tech domains", "bone"),
]

PROJECTS = [
    ("TRACEON",
     "See your public IP, where it geolocates, who routes it, and whether your browser leaks it. Runs entirely in the browser.",
     "JAVASCRIPT · NETWORKING · PRIVACY · WEB  —  traceonip.web.app"),
    ("DOM SENTINEL",
     "Chrome DevTools extension that finds leaked secrets, weak security headers, insecure cookies and DOM-XSS hints on any page.",
     "CHROME EXTENSION · DEVTOOLS · WEB SECURITY"),
    ("STACKLENS",
     "Browser extension that detects 280+ technologies a website is built with, with evidence and an exportable report.",
     "BROWSER EXTENSION · FINGERPRINTING · TOOLING"),
    ("DR. DANIEL ESTHETIXS",
     "Sleek, professional website for a cosmetic and medical clinic, showcasing services, patient concerns and expert care with a modern, user-friendly design.",
     "TYPESCRIPT · JAVASCRIPT · TAILWIND · FIREBASE  —  danielesthetixs.web.app"),
    ("KS SUPER LINE",
     "School bus platform with real-time vehicle tracking and smart attendance, connecting drivers, parents and administrators.",
     "JAVASCRIPT · FIREBASE · REAL-TIME · TRACKING"),
    ("DAMBULU FURNITURE HOUSE",
     "Responsive furniture catalogue and admin site built for a client business.",
     "WEB · FIREBASE · CLIENT WORK  —  dambulufurniturehome.web.app"),
]

TIMELINE = [  # (label, caption)  — alternates above / below the axis
    ("START", "first lines of code"),
    ("HARDWARE", "arduino · nodemcu · raspberry pi"),
    ("DETZ GLOBAL", "full stack & IoT developer · RIA AI"),
    ("TOOLS", "traceon · dom sentinel · stacklens"),
]
TIMELINE_NOW = ("NOW", "freelance · open to new work")

EXPERIENCE = [
    ("NOW", "Freelance · Full Stack & IoT Developer",
     ["business websites, dashboards, API platforms, mobile apps and IoT products",
      "working with clients in Sri Lanka and worldwide, from first idea to launch"]),
    ("PREV", "DETZ Global Pvt Ltd · Full Stack & IoT Developer",
     ["built end-to-end products: frontend, backend services and device integrations",
      "worked on RIA AI — an AI-enabled smart home system"]),
    ("CORE", "Smart Systems & Automation · IoT & Embedded",
     ["prototypes and production workflows with Arduino, NodeMCU, ESP32, Raspberry Pi",
      "sensors, PCB design, cloud services and real-time data"]),
]

STACK = [  # (category, title, items)
    ("LANGUAGES", "Programming Languages", "C · C++ · Python · JavaScript · TypeScript · PHP"),
    ("FRONTEND", "Frontend Development", "HTML5 · CSS3 · React · Bootstrap · Tailwind CSS"),
    ("BACKEND", "Backend Development", "Node.js · PHP · Python · REST APIs"),
    ("DATA & CLOUD", "Databases & Cloud", "MySQL · Microsoft SQL Server · Firebase · Cloud Firestore"),
    ("MOBILE", "Mobile Development", "Flutter · React Native · Android"),
    ("IOT & TOOLS", "IoT & Development Tools",
     "Arduino · NodeMCU · ESP32 · Raspberry Pi · Sensors · PCB Design · Git · Docker · Linux · Postman · Figma"),
]

FOOT_LINE = "probably wiring something up, probably past midnight"
YEAR = "2026"
# ───────────────────────────────────────────────────────────

THEMES = {
    "light": dict(bone="#1A1A1A", muted="#6E6E6E", dim="#9A9A9A", rule="#C8C8C8", accent="#3A3A3A", ghost="#D6D6D6"),
    "dark":  dict(bone="#E6E6E6", muted="#8A8A8A", dim="#5E5E5E", rule="#3A3A3A", accent="#C4C4C4", ghost="#262626"),
}

BASE_CSS = """
    .mono { font-family: ui-monospace, "SFMono-Regular", "SF Mono", Menlo, Consolas, "Liberation Mono", monospace; }
    .draw { stroke-dasharray: 1200; stroke-dashoffset: 1200; animation: draw 1.4s cubic-bezier(.6,0,.2,1) forwards; }
    @keyframes draw { to { stroke-dashoffset: 0; } }
    .rise { opacity: 0; animation: rise .8s cubic-bezier(.2,.7,.2,1) forwards; }
    @keyframes rise { from { opacity:0; transform:translateY(10px); } to { opacity:1; transform:translateY(0); } }
    .fade { opacity: 0; animation: fade .7s ease forwards; }
    @keyframes fade { to { opacity: 1; } }
    .pulse { animation: pulse 2.4s ease-in-out infinite; }
    @keyframes pulse { 0%,100%{opacity:1} 50%{opacity:.35} }
    .ring { animation: ring 2.4s ease-out infinite; transform-box: fill-box; transform-origin: center; }
    @keyframes ring { 0%{transform:scale(.4);opacity:.8} 80%,100%{transform:scale(3);opacity:0} }
""" + "".join(f"    .a{i}{{animation-delay:{i*0.12:.2f}s}}\n" for i in range(1, 16)) + """
    @media (prefers-reduced-motion: reduce) {
      .draw,.rise,.fade,.pulse,.ring { animation: none; }
      .draw { stroke-dashoffset: 0; } .rise,.fade { opacity: 1; } .ring { opacity: 0; }
    }
"""


def svg(w, h, label, body, theme):
    t = THEMES[theme]
    vars_ = "; ".join(f"--{k}: {v}" for k, v in t.items())
    return (f'<svg viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'aria-label="{escape(label)}">\n  <style>\n    :root {{ {vars_}; }}\n{BASE_CSS}  </style>\n{body}\n</svg>\n')


def T(x, y, s, size, color, cls="", ls=None, anchor=None, weight=None):
    a = f' letter-spacing="{ls}"' if ls is not None else ""
    a += f' text-anchor="{anchor}"' if anchor else ""
    a += f' font-weight="{weight}"' if weight else ""
    return f'  <text class="mono {cls}" x="{x}" y="{y}" font-size="{size}" fill="var(--{color})"{a}>{escape(s)}</text>'


def header():
    b = [
        '  <line class="draw a1" x1="48" y1="58" x2="952" y2="58" stroke="var(--rule)"/>',
        T(48, 44, "PORTFOLIO — INDEX Nº 002", 11, "muted", "fade a1", 3.5),
        T(952, 44, LOCATION, 11, "muted", "fade a1", 3.5, "end"),
        T(46, 176, NAME, 72, "bone", "rise a2", -2),
        T(48, 214, TAGLINE, 19, "muted", "fade a4"),
        T(48, 274, "offer  ▸", 12.5, "dim", "fade a6", 1),
        T(128, 274, FOCUS, 12.5, "accent", "fade a6", 1),
        T(48, 300, STATUS, 12.5, "dim", "fade a7", 1),
        '  <line class="draw a8" x1="48" y1="342" x2="952" y2="342" stroke="var(--rule)"/>',
    ]
    x = 48
    for i, tag in enumerate(FOOT_TAGS):
        if i:
            b.append(T(x, 374, "·", 11.5, "accent", "fade a9"))
            x += 30
        b.append(T(x, 374, tag, 11.5, "muted", "fade a9", 3))
        x += len(tag) * 10 + 30
    b.append(T(952, 374, SITE.upper(), 11.5, "muted", "fade a9", 3, "end"))
    return 1000, 400, f"{NAME} — {TAGLINE}", "\n".join(b)


def section(num, title, path):
    def make():
        b = [
            T(48, 68, num, 52, "ghost", "fade a1"),
            T(128, 58, title, 14, "accent", "fade a1", 6),
            T(952, 58, path, 11, "muted", "fade a1", 2, "end"),
            f'  <line class="draw a1" x1="{140 + len(title) * 14.4:.0f}" y1="53" x2="{952 - len(path) * 8.6 - 24:.0f}" y2="53" stroke="var(--rule)"/>',
        ]
        return 1000, 92, f"Section {num} — {title}", "\n".join(b)
    return make


def whoami():
    b, y = [], 32
    for i, (line, color, size) in enumerate(BIO):
        b.append(T(48, y, line, size, color, f"rise a{i+1}"))
        y += 28
    y += 0
    b.append(f'  <line class="rise a4" x1="48" y1="{y}" x2="952" y2="{y}" stroke="var(--rule)" opacity=".6"/>')
    y += 32
    for i, (k, v, color) in enumerate(WHOAMI_ROWS):
        b.append(T(48, y, k, 11, "muted", f"rise a{i+4}", 2.5))
        b.append(T(154, y, v, 15, color, f"rise a{i+4}"))
        y += 34
    return 1000, y - 12, "whoami — bio, focus, status", "\n".join(b)


def projects():
    b, y = [], 20
    for i, (name, desc, meta) in enumerate(PROJECTS):
        lines = wrap(desc, 118)
        g = [T(48, 24, f"{i+1:02d} / {name}", 17, "bone", weight=700, ls=.8)]
        ly = 49
        for ln in lines:
            g.append(T(48, ly, ln, 12, "muted"))
            ly += 19
        g.append(T(48, ly, meta, 11, "accent", ls=.6))
        ly += 17
        g.append(f'  <line x1="48" y1="{ly}" x2="952" y2="{ly}" stroke="var(--rule)"/>')
        b.append(f'  <g transform="translate(0 {y})"><g class="rise a{i+1}">\n' + "\n".join("  " + s for s in g) + "\n  </g></g>")
        y += ly + 26
    return 1000, y, "Projects: " + ", ".join(p[0] for p in PROJECTS), "\n".join(b)


def timeline():
    W = 1200
    b = [
        f'  <line x1="48" y1="40" x2="{W-48}" y2="40" stroke="var(--rule)"/>',
        T(48, 28, "THE ROUTE SO FAR", 11, "muted", ls=3.5),
        T(W - 48, 28, "FIG. 04", 11, "muted", ls=3.5, anchor="end"),
        f'  <line class="draw" x1="48" y1="125" x2="{W-42}" y2="125" stroke="var(--rule)"/>',
    ]
    pts = TIMELINE + [TIMELINE_NOW]
    xs = [110 + i * (950 - 110) / (len(pts) - 1) for i in range(len(pts))]
    for i, ((label, cap), x) in enumerate(zip(pts, xs)):
        up = i % 2 == 0
        now = i == len(pts) - 1
        dot = (f'    <circle class="ring" cx="{x:.0f}" cy="125" r="4" stroke="var(--accent)" fill="none"/>\n'
               f'    <circle class="pulse" cx="{x:.0f}" cy="125" r="4.5" fill="var(--accent)"/>') if now else \
              f'    <circle cx="{x:.0f}" cy="125" r="4" fill="var(--bone)"/>'
        stem = (f'    <line x1="{x:.0f}" y1="121" x2="{x:.0f}" y2="96" stroke="var(--rule)"/>' if up else
                f'    <line x1="{x:.0f}" y1="129" x2="{x:.0f}" y2="154" stroke="var(--rule)"/>')
        ly, cy = (74, 90) if up else (172, 188)
        b.append(f'  <g class="rise a{i*2+2}">\n{dot}\n{stem}\n'
                 f'  {T(round(x), ly, label, 11, "accent", ls=2, anchor="middle")}\n'
                 f'  {T(round(x), cy, cap, 10.5, "bone", ls=1, anchor="middle")}\n  </g>')
    b.append(f'  <g class="rise a{len(pts)*2+2}">\n    <circle cx="{W-48}" cy="125" r="3" fill="var(--dim)"/>\n'
             f'  {T(W-48, 105, "NEXT →", 10, "dim", ls=2, anchor="end")}\n'
             f'  {T(W-48, 150, "your project?", 13, "dim", anchor="end")}\n  </g>')
    return W, 220, "Timeline: " + ", ".join(p[0] for p in pts), "\n".join(b)


def experience():
    b, y = ['  <line x1="120" y1="14" x2="120" y2="{H}" stroke="var(--rule)" opacity=".5"/>'], 42
    for i, (when, title, lines) in enumerate(EXPERIENCE):
        g = [T(48, y, when, 12, "accent", ls=2), T(136, y, title, 15, "bone")]
        ly = y + 26
        for ln in lines:
            g.append(T(136, ly, ln, 14, "muted"))
            ly += 22
        b.append(f'  <g class="rise a{i*2+1}">\n' + "\n".join("  " + s for s in g) + "\n  </g>")
        y = ly + 20
    H = y - 30
    b[0] = b[0].replace("{H}", str(H))
    return 1000, H + 10, "Experience: " + ", ".join(e[1] for e in EXPERIENCE), "\n".join(b)


def stack():
    """Two columns, thin horizontal separators, small uppercase labels — no cards."""
    colx, colw, lh = (48, 524), 428, 22
    cells = []
    for i, (cat, title, items) in enumerate(STACK):
        lines = [""]
        for tok in items.split(" · "):          # break only between items
            cand = f"{lines[-1]} · {tok}" if lines[-1] else tok
            if len(cand) <= 50 or not lines[-1]:
                lines[-1] = cand
            else:
                lines.append(tok)
        cells.append((i, cat, title, lines))
    b, y = [], 0
    for r in range(0, len(cells), 2):
        row = cells[r:r + 2]
        h = 62 + lh * max(len(c[3]) for c in row) + 18
        b.append(f'  <line class="draw a{r + 1}" x1="48" y1="{y + 1}" x2="952" y2="{y + 1}" stroke="var(--rule)"/>')
        for (i, cat, title, lines), x in zip(row, colx):
            g = [T(x, y + 30, f"{i + 1:02d} / {cat}", 11, "muted", ls=2.5),
                 T(x, y + 54, title, 15, "bone", weight=700)]
            for j, ln in enumerate(lines):
                g.append(T(x, y + 80 + j * lh, ln, 13.5, "accent"))
            b.append(f'  <g class="rise a{i + 2}">\n' + "\n".join("  " + s for s in g) + "\n  </g>")
        y += h
    b.append(f'  <line class="draw a8" x1="48" y1="{y + 1}" x2="952" y2="{y + 1}" stroke="var(--rule)"/>')
    return 1000, y + 4, "Stack: " + ", ".join(s[1] for s in STACK), "\n".join(b)


def fetch_contributions():
    """Public contribution calendar → [(date, count, level)] (cached to assets/contributions.json)."""
    import json, re, urllib.request
    cache = Path(__file__).parent / "assets" / "contributions.json"
    try:
        req = urllib.request.Request(f"https://github.com/users/{GITHUB}/contributions",
                                     headers={"User-Agent": "Mozilla/5.0"})
        page = urllib.request.urlopen(req, timeout=20).read().decode("utf-8")
        cells = {m[1]: (m[0], int(m[2])) for m in re.findall(
            r'data-date="([\d-]+)" id="(contribution-day-component-[\d-]+)" data-level="(\d)"', page)}
        counts = {}
        for cid, text in re.findall(r'<tool-tip[^>]*for="(contribution-day-component-[\d-]+)"[^>]*>([^<]+)', page):
            n = re.match(r"\s*(\d+) contribution", text)
            counts[cid] = int(n[1]) if n else 0
        days = sorted((d, counts.get(cid, 0), lvl) for cid, (d, lvl) in cells.items())
        if days:
            cache.parent.mkdir(parents=True, exist_ok=True)
            cache.write_text(json.dumps(days), encoding="utf-8")
            return days
    except Exception as e:
        print("contributions fetch failed, using cache:", e)
    return [tuple(d) for d in json.loads(cache.read_text(encoding="utf-8"))] if cache.exists() else []


CONTRIB = None


def telemetry():
    global CONTRIB
    if CONTRIB is None:
        CONTRIB = fetch_contributions()
    from datetime import date
    days = CONTRIB
    W, P, C = 1000, 17, 13           # width, cell pitch, cell size
    x0, y0 = 48, 92
    b = [
        '  <line class="draw a1" x1="48" y1="40" x2="952" y2="40" stroke="var(--rule)"/>',
        T(48, 28, "ACTIVITY — LAST 52 WEEKS", 11, "muted", "fade a1", 3.5),
        T(952, 28, f"github.com/{GITHUB}", 11, "muted", "fade a1", 2, "end"),
    ]
    if not days:
        b.append(T(48, 120, "no data yet — run build.py with network access", 13, "dim"))
        return W, 160, "Contribution telemetry", "\n".join(b)

    first = date.fromisoformat(days[0][0])
    pad = (first.weekday() + 1) % 7          # GitHub weeks start on Sunday
    shade = ["var(--ghost)", "var(--bone)", "var(--bone)", "var(--bone)", "var(--bone)"]
    alpha = [1, .28, .5, .75, 1]
    last_month = None
    for i, (d, n, lvl) in enumerate(days):
        k = i + pad
        col, row = divmod(k, 7)
        x, y = x0 + col * P, y0 + row * P
        dt = date.fromisoformat(d)
        if row == 0 or i == 0:
            if dt.month != last_month and col < 51:
                b.append(T(x, y0 - 12, dt.strftime("%b").upper(), 10, "muted", "fade a2", 1.5))
                last_month = dt.month
        b.append(f'  <rect class="fade" style="animation-delay:{.3 + col * .025:.3f}s" x="{x}" y="{y}" '
                 f'width="{C}" height="{C}" rx="2" fill="{shade[lvl]}" fill-opacity="{alpha[lvl]}">'
                 f'<title>{n} on {d}</title></rect>')
    gy = y0 + 7 * P + 8

    counts = [n for _, n, _ in days]
    total = sum(counts)
    active = sum(1 for n in counts if n)
    longest = run = 0
    for n in counts:
        run = run + 1 if n else 0
        longest = max(longest, run)
    cur, i = 0, len(counts) - 1
    if counts[i] == 0:      # today may not have commits yet
        i -= 1
    while i >= 0 and counts[i]:
        cur += 1
        i -= 1
    best_n, best_d = max(((n, d) for d, n, _ in days), default=(0, ""))
    best = date.fromisoformat(best_d).strftime("%b %d").upper() if best_n else "—"

    # legend
    lx = 952 - 5 * P - 40
    b.append(T(lx - 10, gy + 14, "less", 10, "muted", "fade a8", 1, "end"))
    for j in range(5):
        b.append(f'  <rect class="fade a8" x="{lx + j * P}" y="{gy + 3}" width="{C}" height="{C}" rx="2" '
                 f'fill="{shade[j]}" fill-opacity="{alpha[j]}"/>')
    b.append(T(lx + 5 * P + 6, gy + 14, "more", 10, "muted", "fade a8", 1))
    b.append(T(48, gy + 14, f"synced {days[-1][0]}", 10, "dim", "fade a8", 1.5))

    sy = gy + 48
    b.append(f'  <line class="draw a9" x1="48" y1="{sy - 22}" x2="952" y2="{sy - 22}" stroke="var(--rule)"/>')
    stats = [("CONTRIBUTIONS", f"{total:,}"), ("ACTIVE DAYS", f"{active}"), ("CURRENT STREAK", f"{cur}d"),
             ("LONGEST STREAK", f"{longest}d"), ("BEST DAY", f"{best_n} · {best}")]
    sw = 904 / len(stats)
    for j, (k, v) in enumerate(stats):
        x = 48 + j * sw
        b.append(T(round(x), sy, k, 10.5, "muted", f"rise a{10 + j}", 2.5))
        b.append(T(round(x), sy + 30, v, 22, "bone", f"rise a{10 + j}"))
    return W, sy + 48, f"Contribution telemetry: {total} contributions in the last year", "\n".join(b)


def footer():
    b = [
        '  <line class="draw" x1="48" y1="24" x2="952" y2="24" stroke="var(--rule)"/>',
        '  <circle class="ring" cx="60" cy="64" r="5" stroke="var(--accent)" stroke-width="1" fill="none"/>',
        '  <circle class="pulse" cx="60" cy="64" r="4" fill="var(--accent)"/>',
        T(82, 62, "STATUS — BUILDING", 12, "bone", ls=3),
        T(82, 82, FOOT_LINE, 11, "muted", ls=1.5),
        T(952, 66, f"{SITE}  ·  Sri Lanka  ·  © {YEAR}", 14, "muted", anchor="end"),
    ]
    return 1000, 110, f"Status: building. {SITE}", "\n".join(b)


FILES = {
    "header": header,
    "s01": section("01", "WHOAMI", "~/01-whoami"), "whoami": whoami,
    "s02": section("02", "PROJECTS", "~/02-projects"), "projects": projects,
    "s03": section("03", "TELEMETRY", "~/03-telemetry"), "telemetry": telemetry,
    "s04": section("04", "THE ROUTE", "~/04-route"), "timeline": timeline, "experience": experience,
    "s05": section("05", "STACK", "~/05-stack"), "stack": stack,
    "footer": footer,
}

if __name__ == "__main__":
    root = Path(__file__).parent / "assets"
    for theme, out in (("light", root), ("dark", root / "dark")):
        out.mkdir(parents=True, exist_ok=True)
        for name, fn in FILES.items():
            w, h, label, body = fn()
            (out / f"{name}.svg").write_text(svg(w, h, label, body, theme), encoding="utf-8")
    print(f"wrote {len(FILES) * 2} SVGs to {root}")
