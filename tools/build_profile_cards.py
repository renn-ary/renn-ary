#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "assets"

BG = "#0A0D1A"
PANEL = "#0F1528"
LINE = "#1E2B4F"
INK = "#F2ECDC"
MUTED = "#8799BE"
CYAN = "#90E0EF"
BLUE = "#94C6F4"
BRIGHT = "#78B3FF"
SLATE = "#586B94"
FONT = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',monospace"


def esc(value):
    return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def shell(width, height, body, title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title)}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{BG}"/>
    <stop offset="1" stop-color="#080C18"/>
  </linearGradient>
  <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{CYAN}"/>
    <stop offset=".5" stop-color="{BLUE}"/>
    <stop offset="1" stop-color="{BRIGHT}"/>
  </linearGradient>
  <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="5" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
</defs>
<rect width="{width}" height="{height}" rx="16" fill="url(#bg)" stroke="{LINE}" stroke-width="1.5"/>
<rect x="1" y="1" width="{width - 2}" height="3" rx="1.5" fill="url(#accent)"/>
<g font-family="{FONT}">{body}</g>
</svg>
'''


def profile_links():
    w, h = 1200, 150
    items = [
        (40, "GITHUB", "github.com/renn-ary", CYAN),
        (404, "EMAIL", "rendiasyari469@gmail.com", BLUE),
        (768, "INSTAGRAM", "@renn_aryy__", BRIGHT),
    ]
    body = [
        f'<text x="40" y="38" font-size="13" font-weight="700" fill="{MUTED}">SOCIAL TRANSMISSION</text>'
    ]
    for x, label, value, color in items:
        body += [
            f'<rect x="{x}" y="58" width="344" height="64" rx="12" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>',
            f'<circle cx="{x + 26}" cy="90" r="5" fill="{color}" filter="url(#glow)"/>',
            f'<text x="{x + 44}" y="84" font-size="13" font-weight="800" fill="{color}">{label}</text>',
            f'<text x="{x + 44}" y="108" font-size="13" fill="{INK}">{value}</text>',
        ]
    (A / "profile-links.svg").write_text(shell(w, h, "".join(body), "Tautan sosial Rendi Asyari"), encoding="utf-8")


def profile_details():
    w, h = 1200, 390
    body = [
        f'<text x="56" y="52" font-size="14" font-weight="800" fill="{CYAN}">01 / PROFIL</text>',
        f'<text x="56" y="112" font-size="28" font-weight="800" fill="{INK}">RENDI ASYARI</text>',
        f'<text x="56" y="146" font-size="17" fill="{BLUE}">Mobile Developer  /  Web Developer</text>',
        f'<line x1="56" y1="174" x2="1144" y2="174" stroke="{LINE}" stroke-width="1"/>',
        f'<text x="56" y="214" font-size="14" fill="{MUTED}">Saya tertarik membangun aplikasi yang bermanfaat melalui pemrograman</text>',
        f'<text x="56" y="238" font-size="14" fill="{MUTED}">mobile, web, dan game development. Saat ini saya mendalami IoT dan teknologi modern.</text>',
    ]
    rows = [
        ("DOMISILI", "Jombang, Jawa Timur", CYAN),
        ("ZONA WAKTU", "WIB (UTC+7)", BLUE),
        ("FOKUS", "Mobile & Web", BRIGHT),
        ("SEDANG DIPELAJARI", "IoT", SLATE),
    ]
    xs = [56, 344, 632, 920]
    for x, (label, value, color) in zip(xs, rows):
        body += [
            f'<rect x="{x}" y="270" width="248" height="82" rx="12" fill="{PANEL}" stroke="{LINE}" stroke-width="1"/>',
            f'<text x="{x + 18}" y="302" font-size="10" font-weight="700" fill="{MUTED}">{label}</text>',
            f'<text x="{x + 18}" y="331" font-size="13" font-weight="800" fill="{color}">{esc(value)}</text>',
        ]
    (A / "profile-details.svg").write_text(shell(w, h, "".join(body), "Profil Rendi Asyari"), encoding="utf-8")


def pinned():
    w, h = 1200, 430
    body = [
        f'<text x="56" y="54" font-size="14" font-weight="800" fill="{CYAN}">02 / PINNED TRANSMISSIONS</text>'
    ]
    cards = [
        (56, 82, "project-smoothing-and-filtering", "Python / OpenCV", CYAN),
        (618, 82, "Mayy-Convert-Project", "Converter / Personal Project", BLUE),
        (56, 258, "GAME-DEVELOPMENT-TECHNIQUES-SMT-V", "Game Development", BRIGHT),
        (618, 258, "Mobile_Programming_SMT_V", "Mobile Programming", SLATE),
    ]
    for x, y, name, tech, color in cards:
        body += [
            f'<rect x="{x}" y="{y}" width="526" height="146" rx="16" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>',
            f'<rect x="{x}" y="{y}" width="6" height="146" rx="3" fill="{color}"/>',
            f'<text x="{x + 28}" y="{y + 50}" font-size="16" font-weight="800" fill="{INK}">{name}</text>',
            f'<text x="{x + 28}" y="{y + 86}" font-size="12" fill="{MUTED}">{tech}</text>',
            f'<text x="{x + 28}" y="{y + 118}" font-size="11" font-weight="700" fill="{color}">github.com/renn-ary</text>',
        ]
    (A / "pinned-transmissions.svg").write_text(shell(w, h, "".join(body), "Pinned transmissions Rendi Asyari"), encoding="utf-8")


def about():
    w, h = 1200, 320
    body = [
        f'<text x="56" y="52" font-size="14" font-weight="800" fill="{CYAN}">03 / ABOUT</text>',
        f'<text x="56" y="94" font-size="22" font-weight="800" fill="{INK}">BUILDING SOFTWARE THAT EARNS ITS PLACE</text>',
        f'<text x="56" y="132" font-size="14" fill="{MUTED}">Membangun aplikasi mobile dan web, game development, serta mendalami IoT.</text>',
        f'<line x1="56" y1="164" x2="1144" y2="164" stroke="{LINE}" stroke-width="1"/>',
    ]
    stats = [
        ("31", "PUBLIC REPOSITORIES", CYAN),
        ("306", "CONTRIBUTIONS", BLUE),
        ("2024", "STARTED UNIVERSITY", BRIGHT),
        ("WIB", "UTC+7", SLATE),
    ]
    xs = [56, 344, 632, 920]
    for x, (value, label, color) in zip(xs, stats):
        body += [
            f'<text x="{x}" y="230" font-size="36" font-weight="800" fill="{color}">{value}</text>',
            f'<text x="{x}" y="260" font-size="11" font-weight="700" fill="{MUTED}">{label}</text>',
        ]
    (A / "profile-about.svg").write_text(shell(w, h, "".join(body), "Tentang Rendi Asyari"), encoding="utf-8")


def languages():
    w, h = 1200, 470
    body = [
        f'<text x="56" y="52" font-size="14" font-weight="800" fill="{CYAN}">LANGUAGES</text>',
    ]
    langs = [
        ("Python", "PHP / Laravel", CYAN),
        ("JavaScript", "Web & Mobile", BLUE),
        ("TypeScript", "React", BRIGHT),
        ("CSS", "Interface", SLATE),
    ]
    positions = [(56, 96), (628, 96), (56, 270), (628, 270)]
    for (name, detail, color), (x, y) in zip(langs, positions):
        if name == "Python":
            bar_width = 382
        elif name == "JavaScript":
            bar_width = 310
        elif name == "TypeScript":
            bar_width = 238
        else:
            bar_width = 190
        body += [
            f'<text x="{x}" y="{y}" font-size="16" font-weight="800" fill="{INK}">{name}</text>',
            f'<text x="{x + 382}" y="{y}" font-size="11" fill="{MUTED}" text-anchor="end">{esc(detail)}</text>',
            f'<rect x="{x}" y="{y + 18}" width="382" height="8" rx="4" fill="{LINE}"/>',
            f'<rect x="{x}" y="{y + 18}" width="{bar_width}" height="8" rx="4" fill="{color}"/>',
        ]
    body += [
        f'<line x1="56" y1="410" x2="1144" y2="410" stroke="{LINE}"/>',
        f'<text x="56" y="438" font-size="11" fill="{MUTED}">TOP STACK BY PUBLIC PROJECT DATA</text>',
    ]
    (A / "profile-languages.svg").write_text(shell(w, h, "".join(body), "Bahasa pemrograman Rendi Asyari"), encoding="utf-8")


def gitpush():
    w, h = 1200, 110
    body = [
        f'<text x="56" y="70" font-size="18" font-weight="800" fill="{CYAN}">$ git push origin main</text>',
        f'<circle cx="1040" cy="55" r="7" fill="{CYAN}" filter="url(#glow)"/>',
        f'<text x="1060" y="61" font-size="15" font-weight="800" fill="{INK}" text-anchor="end">EVERYTHING UP-TO-DATE</text>',
    ]
    (A / "git-push-origin-main.svg").write_text(shell(w, h, "".join(body), "Git push origin main"), encoding="utf-8")


def elpsy():
    w, h = 1200, 180
    body = [
        f'<text x="600" y="66" font-size="28" font-weight="800" fill="{CYAN}" text-anchor="middle">EL PSY KONGROO</text>',
        f'<text x="600" y="102" font-size="14" fill="{MUTED}" text-anchor="middle">Close the world, open the next.</text>',
        f'<line x1="420" y1="128" x2="780" y2="128" stroke="{LINE}" stroke-width="1"/>',
        f'<text x="600" y="154" font-size="11" fill="{SLATE}" text-anchor="middle">RENDI ASYARI / MOBILE  ·  WEB  ·  LEARNING</text>',
    ]
    (A / "el-psy-kongroo.svg").write_text(shell(w, h, "".join(body), "El Psy Kongroo"), encoding="utf-8")


def recolor_dungeon():
    source = A / "explorer-dungeon.svg"
    text = source.read_text(encoding="utf-8")
    replacements = {
        "#00FF00": CYAN,
        "#003b0f": BG,
        "#2f8f45": SLATE,
        "#163a1e": PANEL,
        "#050f07": BG,
        "#0a1f0f": PANEL,
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    source.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    A.mkdir(parents=True, exist_ok=True)
    profile_links()
    profile_details()
    pinned()
    about()
    languages()
    gitpush()
    elpsy()
    recolor_dungeon()
