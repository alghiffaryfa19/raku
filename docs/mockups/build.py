#!/usr/bin/env python3
"""Generates the Raku DESIGN MOCKUP pages (HTML) next to this file.
Numbers come from docs/design/raku.md; section 11 there lists the mockup-derived geometry.
Run: python3 build.py   then   ./render.sh
"""
import math, os

OUT = os.path.dirname(os.path.abspath(__file__))
_uid = [0]


def uid(p="g"):
    _uid[0] += 1
    return f"{p}{_uid[0]}"


# ---------- geometry helpers ----------
def superellipse(size=60, n=4.6, steps=160):
    a = size / 2
    pts = []
    for i in range(steps):
        t = 2 * math.pi * i / steps
        c, s = math.cos(t), math.sin(t)
        x = a + a * math.copysign(abs(c) ** (2 / n), c)
        y = a + a * math.copysign(abs(s) ** (2 / n), s)
        pts.append(f"{x:.2f},{y:.2f}")
    return "M" + " L".join(pts) + "Z"


SQ = superellipse()


def box(x, y, w, h, cls="", inner="", style=""):
    return f'<div class="abs {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{inner}</div>'


def txt(x, y, w, cls, s, style="", h=None):
    hh = f"height:{h}px;" if h else ""
    return f'<div class="abs {cls}" style="left:{x}px;top:{y}px;width:{w}px;{hh}{style}">{s}</div>'


# ---------- icons (original art; 60x60 plate, superellipse n=4.6) ----------
W = "#fff"
GLYPH = {
    "phone": ('#3fa76a', '#2c8a55', f'<path d="M19 16c3-2 5 0 6 3l1.5 4c.5 1.5-.5 2.5-2 3.5 1.5 4 4 6.5 8 8 1-1.5 2-2.5 3.5-2l4 1.5c3 1 5 3 3 6-2 3-6 3-11 1C21 38 14 31 13 21c-.5-3 2-4 6-5z" fill="#fff"/>'),
    "messages": ('#35b6b0', '#1d948f', f'<path d="M30 14c-9 0-16 6-16 13.5 0 4 2 7.5 5 10-.5 3-2 5-4 6.5 4 0 7-1.5 9-3.2 2 .6 4 .9 6 .9 9 0 16-6 16-13.5S39 14 30 14z" fill="#fff"/>'),
    "browser": ('#3b82d6', '#2562b5', f'<circle cx="30" cy="30" r="15" fill="none" stroke="#fff" stroke-width="3"/><ellipse cx="30" cy="30" rx="6.5" ry="15" fill="none" stroke="#fff" stroke-width="1.75"/><path d="M15 30h30M18 22h24M18 38h24" stroke="#fff" stroke-width="1.75" stroke-linecap="round"/>'),
    "camera": ('#8a847a', '#5f5a52', f'<rect x="12" y="19" width="36" height="25" rx="7" fill="#fff"/><path d="M22 19l3-5h10l3 5z" fill="#fff"/><circle cx="30" cy="31.5" r="8" fill="#5f5a52"/><circle cx="30" cy="31.5" r="4.5" fill="#d97757"/>'),
    "photos": ('#f3eee3', '#e2dccd', '<g style="mix-blend-mode:multiply"><circle cx="30" cy="20" r="9" fill="#f2a33a"/><circle cx="40" cy="30" r="9" fill="#e5665a"/><circle cx="30" cy="40" r="9" fill="#3aa9d9"/><circle cx="20" cy="30" r="9" fill="#58bf7f"/></g>'),
    "clock": ('#2b2926', '#1a1816', '<circle cx="30" cy="30" r="17" fill="#f5f2ea"/><path d="M30 19v11l7 4" fill="none" stroke="#2b2926" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="30" cy="30" r="1.8" fill="#d97757"/>'),
    "calendar": ('#fbf9f4', '#efeadf', '<rect x="10" y="10" width="40" height="40" rx="7" fill="none"/><text x="30" y="19" text-anchor="middle" font-family="Inter,sans-serif" font-size="8" font-weight="700" fill="#d97757">THU</text><text x="30" y="43" text-anchor="middle" font-family="Source Serif 4,Georgia,serif" font-size="25" font-weight="600" fill="#2b2926">19</text>'),
    "notes": ('#f2c14e', '#e0a62e', '<rect x="15" y="13" width="30" height="35" rx="5" fill="#fffaf0"/><path d="M21 22h18M21 29h18M21 36h11" stroke="#c9a24a" stroke-width="1.75" stroke-linecap="round"/>'),
    "weather": ('#4aa8e8', '#2a7fc4', '<circle cx="23" cy="24" r="7.5" fill="#ffd45e"/><path d="M22 42a8 8 0 0 1 1-16 11 11 0 0 1 21 3 6.5 6.5 0 0 1-1 13z" fill="#fff"/>'),
    "files": ('#4f8fe8', '#2f6bc6', '<path d="M12 22a3 3 0 0 1 3-3h9l4 4h17a3 3 0 0 1 3 3v17a3 3 0 0 1-3 3H15a3 3 0 0 1-3-3z" fill="#fff"/><path d="M12 28h36" stroke="#4f8fe8" stroke-width="1.75"/>'),
    "settings": ('#8d8a84', '#6a675f', '<g fill="#fff"><circle cx="30" cy="30" r="12"/>' + "".join(f'<rect x="27" y="11" width="6" height="8" rx="2" transform="rotate({a} 30 30)"/>' for a in range(0, 360, 45)) + '</g><circle cx="30" cy="30" r="5" fill="#6a675f"/>'),
    "music": ('#e5665a', '#c8453b', '<path d="M24 38V19l18-4v19" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/><circle cx="20.5" cy="39" r="5" fill="#fff"/><circle cx="38.5" cy="35" r="5" fill="#fff"/>'),
    "maps": ('#6cbf84', '#46a064', '<path d="M12 18l12-4 12 4 12-4v28l-12 4-12-4-12 4z" fill="#fff"/><path d="M24 14v28M36 18v28" stroke="#6cbf84" stroke-width="1.75"/><circle cx="36" cy="25" r="5" fill="#d97757"/><circle cx="36" cy="25" r="1.8" fill="#fff"/>'),
    "terminal": ('#2b2926', '#171513', '<path d="M17 22l9 8-9 8" fill="none" stroke="#e8906f" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M31 40h13" stroke="#f3efe6" stroke-width="3.2" stroke-linecap="round"/>'),
    "store": ('#4b8bea', '#2f66c9', '<path d="M17 24h26l2 20a3 3 0 0 1-3 3H18a3 3 0 0 1-3-3z" fill="#fff"/><path d="M23 28v-4a7 7 0 0 1 14 0v4" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/>'),
    "calculator": ('#4a4640', '#2b2926', '<rect x="14" y="12" width="32" height="36" rx="6" fill="#f3efe6"/><rect x="18" y="16" width="24" height="8" rx="2" fill="#4a4640"/><g fill="#d97757"><circle cx="21" cy="32" r="2.6"/><circle cx="30" cy="32" r="2.6"/><circle cx="39" cy="32" r="2.6"/><circle cx="21" cy="41" r="2.6"/><circle cx="30" cy="41" r="2.6"/><circle cx="39" cy="41" r="2.6"/></g>'),
    "contacts": ('#c9a58a', '#a98266', '<circle cx="30" cy="24" r="8" fill="#fff"/><path d="M14 46c1-9 8-13 16-13s15 4 16 13z" fill="#fff"/>'),
    "mail": ('#4cb1e8', '#2a8cc4', '<rect x="12" y="17" width="36" height="26" rx="5" fill="#fff"/><path d="M13 20l17 13 17-13" fill="none" stroke="#4cb1e8" stroke-width="2.2" stroke-linejoin="round"/>'),
    "recorder": ('#e5665a', '#c24539', '<circle cx="30" cy="30" r="15" fill="#fff"/><circle cx="30" cy="30" r="8" fill="#e5665a"/>'),
    "monitor": ('#3d5a80', '#27405f', '<path d="M11 33h10l4-12 6 20 5-14 3 6h10" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'),
    "folder": ('#e8b04a', '#d4932a', '<path d="M12 22a3 3 0 0 1 3-3h9l4 4h17a3 3 0 0 1 3 3v17a3 3 0 0 1-3 3H15a3 3 0 0 1-3-3z" fill="#fff" opacity=".92"/>'),
    "docs": ('#d97757', '#b9573a', '<path d="M19 12h15l9 9v27H19z" fill="#fff"/><path d="M34 12v9h9" fill="#f4c9b8"/><path d="M24 30h14M24 36h14M24 42h9" stroke="#d97757" stroke-width="1.75" stroke-linecap="round"/>'),
    "editor": ('#7a6fd1', '#5a4fb4', '<path d="M18 42l2-8 18-18 6 6-18 18z" fill="#fff"/><path d="M18 42l8-2-6-6z" fill="#f2c14e"/>'),
}


def icon(name, s=60, style=""):
    top, bot, glyph = GLYPH[name]
    g = uid("ig")
    return (
        f'<svg class="ico" width="{s}" height="{s}" viewBox="0 0 60 60" style="overflow:visible;display:block;{style}">'
        f'<defs><linearGradient id="{g}p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>'
        f'<linearGradient id="{g}r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".22" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<clipPath id="{g}c"><path d="{SQ}"/></clipPath></defs>'
        f'<path d="{SQ}" transform="translate(0 2)" fill="#000" opacity=".06" style="filter:blur(3px)"/>'
        f'<path d="{SQ}" transform="translate(0 1.5)" fill="#3a3733" opacity=".10"/>'
        f'<path d="{SQ}" fill="url(#{g}p)"/>{glyph}'
        f'<path d="{SQ}" fill="none" stroke="url(#{g}r)" stroke-width="2" clip-path="url(#{g}c)"/></svg>'
    )


def icon_at(name, x, y, s=60):
    return f'<div class="abs" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px">{icon(name, s)}</div>'


def plate(name, s):  # small settings/list plate (same mask)
    return icon(name, s)


# ---------- glyph svgs (status etc.) ----------
WIFI = '<svg width="17" height="12" viewBox="0 0 17 12" fill="currentColor"><path d="M8.5 11.5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3z"/><path d="M4.6 7.4a5.6 5.6 0 0 1 7.8 0" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round"/><path d="M1.5 4.3a10 10 0 0 1 14 0" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round"/></svg>'
BATT = '<svg width="27" height="13" viewBox="0 0 27 13"><rect x=".5" y=".5" width="22" height="12" rx="3.5" fill="none" stroke="currentColor" stroke-opacity=".5"/><rect x="2" y="2" width="16" height="9" rx="2" fill="currentColor"/><path d="M24.5 4.5v4a2 2 0 0 0 0-4z" fill="currentColor" fill-opacity=".5"/></svg>'
SIG = '<svg width="18" height="12" viewBox="0 0 18 12" fill="currentColor"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1" opacity=".35"/></svg>'


def ico(d, s=24, sw=1.75, fill="none", style=""):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="{fill}" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" style="{style}">{d}</svg>'


G = {
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
    "back": '<path d="M15 5l-7 7 7 7"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "compose": '<path d="M5 19l1-4 10-10 3 3L9 18z"/><path d="M14 7l3 3"/>',
    "wifi": '<path d="M5 12a10 10 0 0 1 14 0M8 15.5a6 6 0 0 1 8 0"/><circle cx="12" cy="19" r="1" fill="currentColor"/>',
    "bt": '<path d="M7 8l10 8-5 4V4l5 4-10 8"/>',
    "signal": '<path d="M5 18v-3M10 18v-6M15 18V9M20 18V5"/>',
    "plane": '<path d="M3 13l18-8-6 16-3-7z"/>',
    "moon": '<path d="M20 14A8 8 0 1 1 10 4a6.5 6.5 0 0 0 10 10z"/>',
    "torch": '<path d="M9 3h6l-1 5h-4zM10 8v13h4V8"/>',
    "rot": '<rect x="6" y="3" width="12" height="18" rx="3"/><path d="M3 8a9 9 0 0 1 3-3"/>',
    "dock": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    "rec": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3" fill="currentColor"/>',
    "bolt": '<path d="M13 3L5 14h6l-1 7 8-11h-6z"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>',
    "vol": '<path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16.5 9a4 4 0 0 1 0 6"/>',
    "play": '<path d="M7 4l13 8-13 8z" fill="currentColor"/>',
    "pause": '<path d="M7 4v16M17 4v16" stroke-width="3.5"/>',
    "next": '<path d="M5 5l9 7-9 7zM18 5v14" fill="currentColor"/>',
    "prev": '<path d="M19 5l-9 7 9 7zM6 5v14" fill="currentColor"/>',
    "chev": '<path d="M9 5l7 7-7 7"/>',
    "share": '<path d="M12 15V3M8 7l4-4 4 4M6 11H5v10h14V11h-1"/>',
    "tabs": '<rect x="4" y="6" width="14" height="14" rx="3"/><path d="M8 3h11a2 2 0 0 1 2 2v11"/>',
    "star": '<path d="M12 3l2.7 5.6 6.1.8-4.5 4.2 1.1 6.1L12 16.8 6.6 19.7l1.1-6.1L3.2 9.4l6.1-.8z"/>',
    "clk": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3 2"/>',
    "alarm": '<circle cx="12" cy="13" r="7.5"/><path d="M12 9v4l2.5 1.5M4 5l3-2M20 5l-3-2"/>',
    "stopw": '<circle cx="12" cy="14" r="7.5"/><path d="M12 10v4M9.5 3h5"/>',
    "timer": '<circle cx="12" cy="13" r="8"/><path d="M12 13V8M10 2h4"/>',
    "kpad": '<g fill="currentColor" stroke="none"><circle cx="6" cy="5" r="1.7"/><circle cx="12" cy="5" r="1.7"/><circle cx="18" cy="5" r="1.7"/><circle cx="6" cy="11" r="1.7"/><circle cx="12" cy="11" r="1.7"/><circle cx="18" cy="11" r="1.7"/><circle cx="6" cy="17" r="1.7"/><circle cx="12" cy="17" r="1.7"/><circle cx="18" cy="17" r="1.7"/><circle cx="12" cy="22" r="1.7"/></g>',
    "recents": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3 2"/>',
    "person": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 5-7 8-7s7 2 8 7"/>',
    "vm": '<circle cx="7" cy="12" r="3.5"/><circle cx="17" cy="12" r="3.5"/><path d="M7 15.5h10"/>',
    "folder": '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "list": '<path d="M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01"/>',
    "shared": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.7-4 3.5-6 6.5-6s5.8 2 6.5 6"/><path d="M16 5a3.5 3.5 0 0 1 0 7M18 14c2 .7 3.2 2.700 3.500 6"/>',
    "emoji": '<circle cx="12" cy="12" r="8.5"/><path d="M8.5 14a4 4 0 0 0 7 0M9 9.5h.01M15 9.5h.01"/>',
    "shift": '<path d="M12 4l8 9h-5v6H9v-6H4z"/>',
    "bksp": '<path d="M9 5h11v14H9l-6-7z"/><path d="M12.500 9.500l5 5M17.500 9.500l-5 5"/>',
    "mic": '<rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    "bell": '<path d="M6 17V11a6 6 0 0 1 12 0v6l2 2H4z"/><path d="M10 21h4"/>',
    "wall": '<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="2"/><path d="M4 18l6-5 4 3 3-2 4 4"/>',
    "batt": '<rect x="3" y="7" width="16" height="10" rx="2.500"/><path d="M21 10v4"/>',
    "grid": '<rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><rect x="13" y="13" width="7" height="7" rx="2"/>',
    "lock": '<rect x="5" y="11" width="14" height="9" rx="2.500"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "flip": '<path d="M4 9a8 8 0 0 1 14-3M20 15a8 8 0 0 1-14 3M18 3v4h-4M6 21v-4h4"/>',
    "flash": '<path d="M13 3L5 14h6l-1 7 8-11h-6z"/>',
    "camera": '<rect x="3" y="7" width="18" height="13" rx="3"/><path d="M8 7l1.500-3h5L16 7"/><circle cx="12" cy="13.500" r="3.500"/>',
    "home": '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>',
}


def g(name, s=24, sw=1.75, style=""):
    return ico(G[name], s, sw, "none", style)


# ---------- page chrome ----------
def statusbar(color="#fff", time="10:24"):
    return (f'<div class="statusbar" style="color:{color}"><div class="time">{time}</div>'
            f'<div class="right">{SIG}{WIFI}{BATT}</div></div>')


def homeind(color="rgba(255,255,255,.88)"):
    return f'<div class="home-ind" style="background:{color}"></div>'


def page(name, title, body, tablet=False, scheme=None):
    cls = "screen tablet" if tablet else "screen"
    sch = f' data-scheme="{scheme}"' if scheme else ""
    dims = "834x1194" if tablet else "390x844"
    return (f'<!doctype html><html lang="en"{sch}><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width={834 if tablet else 390}">'
            f'<title>Raku design mockup: {title}</title>'
            f'<link rel="stylesheet" href="tokens.css"></head><body>'
            f'<!-- DESIGN MOCKUP, NOT A PRODUCT SCREENSHOT. Source of numbers: docs/design/raku.md -->'
            f'<div class="{cls}"{sch}>{body}</div>'
            f'<div class="caption{" tablet" if tablet else ""}">DESIGN MOCKUP (not a product screenshot): {title}, {dims} pt</div>'
            f'</body></html>')


def wallpaper(blur=False):
    s = '<div class="wp"></div>'
    if blur:
        s += '<div class="wp-blur"></div>'
    return s


# ---------- home grid ----------
APPS_P1 = ["photos", "clock", "calendar", "notes", "weather", "files", "settings", "music",
           "maps", "terminal", "store", "calculator", "contacts", "mail", "recorder", "monitor"]
NAMES = {"photos": "Photos", "clock": "Clock", "calendar": "Calendar", "notes": "Notes", "weather": "Weather",
         "files": "Files", "settings": "Settings", "music": "Music", "maps": "Maps", "terminal": "Terminal",
         "store": "Store", "calculator": "Calculator", "contacts": "Contacts", "mail": "Mail",
         "recorder": "Recorder", "monitor": "Monitor", "phone": "Phone", "messages": "Messages",
         "browser": "Browser", "camera": "Camera", "docs": "Documents", "editor": "Text Editor", "folder": "Folder"}
DOCK = ["phone", "messages", "browser", "camera"]
CELL = (390 - 48) / 4  # 85.5


def icon_cell(name, c, y, x0=24, cw=CELL, s=60, lh=16, gap=6, label=True, dim=False):
    x = x0 + c * cw + (cw - s) / 2
    o = icon_at(name, round(x, 2), y, s)
    if label:
        o += f'<div class="ilabel" style="left:{x0 + c * cw}px;top:{y + s + gap}px;width:{cw}px;height:{lh}px">{NAMES[name]}</div>'
    return o


def grid(names, y0, rows_skip=0, dim=False):
    s = ""
    for i, n in enumerate(names):
        r, c = divmod(i, 4)
        s += icon_cell(n, c, y0 + r * 92)
    return f'<div style="opacity:{0.5 if dim else 1}">{s}</div>' if dim else s


def dock(dim=False):
    s = box(12, 731, 366, 92, "g-thin lvl2", "", "border-radius:32px")
    inner = ""
    for i, n in enumerate(DOCK):
        x = 12 + 14 + i * 84.5 + (84.5 - 60) / 2
        inner += icon_at(n, round(x, 2), 731 + 16, 60)
    return s + inner


def dots(active, n=3, cy=664, cx=195):
    tot = (n - 1) * 9 + 6
    s = ""
    for i in range(n):
        x = cx - tot / 2 + i * 9
        s += f'<div class="dot" style="left:{x}px;top:{cy - 3}px;opacity:{1 if i == active else .35}"></div>'
    return s


def search_pill(cy=683):
    return box(139, cy, 112, 36, "g-thin", f'<div class="ctr" style="height:36px;gap:6px;color:#fff;opacity:.95">{g("search", 16, 2)}<span class="t-subhead" style="color:#fff">Search</span></div>', "border-radius:18px")


def home_chrome(page_idx):
    return statusbar() + dots(page_idx) + search_pill() + dock() + homeind()


# ---------- widgets ----------
def widget(x, y, w, h, inner, tier="g-thin"):
    return box(x, y, w, h, f"{tier} lvl1", inner, "border-radius:22px;color:var(--ink)")


def cal_small(x, y):
    inner = (txt(16, 14, 133, "t-caption", "THURSDAY", "color:var(--accent);letter-spacing:.04em;font-weight:600")
             + txt(16, 28, 133, "t-display", "19", "")
             + txt(16, 90, 133, "t-subhead", "November 2026", "color:var(--ink-2)")
             + box(16, 116, 3, 32, "", "", "background:var(--accent);border-radius:2px")
             + txt(26, 114, 125, "t-caption nowrap", "Design sync", "font-weight:600")
             + txt(26, 130, 125, "t-micro nowrap sec", "10:30 to 11:15"))
    return widget(x, y, 165, 165, inner)


def art(x, y, s, r=10):
    return box(x, y, s, s, "", f'<svg width="{s}" height="{s}" viewBox="0 0 60 60"><defs><linearGradient id="{uid("a")}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d97757"/><stop offset="1" stop-color="#5a3f8c"/></linearGradient></defs><rect width="60" height="60" fill="#d97757"/><path d="M0 60V40a30 30 0 0 1 60 0v20z" fill="#2b2926" opacity=".35"/><path d="M10 60V42a20 20 0 0 1 40 0v18z" fill="#f2c14e" opacity=".85"/><path d="M20 60V46a10 10 0 0 1 20 0v14z" fill="#fbf9f4"/></svg>', f"border-radius:{r}px;overflow:hidden")


def music_small(x, y):
    inner = (art(16, 16, 52, 10)
             + txt(16, 78, 133, "t-headline nowrap", "Slow Taoci")
             + txt(16, 100, 133, "t-foot nowrap sec", "The Cut Paper Trio")
             + box(16, 124, 133, 3, "", '<div style="width:42%;height:3px;background:var(--ink);border-radius:2px;opacity:.7"></div>', "background:rgba(43,41,38,.15);border-radius:2px")
             + box(16, 133, 133, 24, "ctr", f'<div style="display:flex;gap:26px;color:var(--ink)">{g("prev", 20)}{g("pause", 20)}{g("next", 20)}</div>'))
    return widget(x, y, 165, 165, inner)


def weather_medium(x, y, w=342, rail=True):
    hours = [("Now", "sun", "14"), ("11", "sun", "15"), ("12", "cloud", "16"), ("13", "cloud", "16"), ("14", "rain", "14"), ("15", "rain", "13")]
    col = ""
    for i, (h, k, t) in enumerate(hours):
        cx = 16 + i * 50
        col += txt(cx, 98, 46, "t-micro sec", h, "text-align:center")
        col += box(cx + 11, 118, 24, 24, "", g("sun", 24, 1.75) if k == "sun" else g("wifi", 24, 1.75, "opacity:0") if False else (g("sun", 24, 1.75) if k == "sun" else ico('<path d="M7 17a4.500 4.500 0 0 1 .500-9 6 6 0 0 1 11 2 3.500 3.500 0 0 1-.500 7z"/>', 24) if k == "cloud" else ico('<path d="M7 14a4.500 4.500 0 0 1 .500-9 6 6 0 0 1 11 2 3.500 3.500 0 0 1-.500 7zM9 17l-1 3M13 17l-1 3M17 17l-1 3"/>', 24)))
        col += txt(cx, 144, 46, "t-caption", t + "°", "text-align:center")
    inner = (txt(16, 12, 150, "t-headline", "Marlow") + txt(16, 34, 150, "t-foot sec", "Light cloud")
             + txt(w - 166, 4, 150, "t-display", "14°", "text-align:right")
             + col.replace("top:98px", "top:80px").replace("top:118px", "top:96px").replace("top:144px", "top:126px"))
    s = widget(x, y, w, 165, inner)
    if rail:
        for i in range(3):
            s += f'<div class="abs" style="left:{x + w - 10}px;top:{y + 66 + i * 10}px;width:4px;height:4px;border-radius:2px;background:var(--ink);opacity:{1 if i == 1 else .3}"></div>'
    return s


def cal_large(x, y):
    days = "SMTWTFS"
    inner = txt(18, 14, 200, "t-title2", "November") + txt(w := 220, 18, 104, "t-subhead sec", "2026", "text-align:right")
    for i, d in enumerate(days):
        inner += txt(10 + i * 46, 50, 46, "t-micro sec", d, "text-align:center")
    for n in range(1, 31):
        r, c = divmod(n - 1, 7)
        cx, cy = 10 + c * 46, 70 + r * 30
        if n == 19:
            inner += box(cx + 9, cy, 28, 28, "", "", "background:var(--accent);border-radius:14px")
            inner += txt(cx, cy + 5, 46, "t-subhead", str(n), "text-align:center;color:var(--accent-text);font-weight:600")
        else:
            inner += txt(cx, cy + 5, 46, "t-subhead", str(n), "text-align:center")
    ey = 232
    inner += f'<div class="hr" style="left:18px;right:18px;top:{ey - 8}px"></div>'
    for i, (t, ttl, c) in enumerate([("10:30", "Design sync", "#d97757"), ("13:00", "Lunch with Ines", "#35b6b0"), ("16:45", "Release review", "#3b82d6")]):
        yy = ey + i * 36
        inner += box(18, yy, 3, 28, "", "", f"background:{c};border-radius:2px")
        inner += txt(30, yy, 220, "t-subhead nowrap", ttl, "font-weight:600") + txt(30, yy + 15, 220, "t-micro sec", t + " today")
    return widget(x, y, 342, 349, inner)


# ---------- home pages ----------
def home1(dim=False):
    b = wallpaper() + cal_small(24, 64) + music_small(201, 64) + grid(APPS_P1, 248)
    return b


def screen_home1():
    return home1() + home_chrome(0)


def screen_home2():
    apps2 = []
    b = wallpaper() + weather_medium(24, 64) + cal_large(24, 248)
    return b + home_chrome(1)


def shelf_tile_icons(names, x, y):
    s = ""
    for i, n in enumerate(names[:3]):
        r, c = divmod(i, 2)
        s += icon_at(n, x + 15 + c * 71, y + 15 + r * 71, 60)
    return s


def mini(names, x, y):
    s = ""
    for i, n in enumerate(names[:4]):
        r, c = divmod(i, 2)
        s += icon_at(n, x + c * 33, y + r * 33, 27)
    return s


def screen_shelf():
    cats = [("Suggestions", ["terminal", "notes", "music", "calendar"]), ("Recently added", ["recorder", "monitor", "editor", "docs"]),
            ("Internet", ["browser", "mail", "messages", "contacts"]), ("Productivity", ["docs", "editor", "calendar", "notes"]),
            ("Media", ["music", "photos", "camera", "recorder"]), ("Utilities", ["settings", "files", "monitor", "calculator"])]
    b = wallpaper(True)
    b += box(24, 64, 342, 44, "g-thin", f'<div style="display:flex;align-items:center;gap:8px;height:44px;padding-left:16px;color:#fff">{g("search", 18, 2)}<span class="t-callout" style="color:var(--lbl-1)">Shelf</span></div>', "border-radius:22px")
    for i, (nm, ic) in enumerate(cats):
        r, c = divmod(i, 2)
        x, y = 24 + c * 181, 124 + r * 200
        b += box(x, y, 161, 161, "g-thin lvl1", "", "border-radius:22px")
        b += shelf_tile_icons(ic, x, y)
        b += mini(ic[3:] + ic[:3], x + 15 + 71, y + 15 + 71 + 0).replace("", "") if False else ""
        b += mini([ic[0], ic[1], ic[2], ic[3]], x + 15 + 71 + 0, y + 15 + 71 + 0) if False else ""
        b += mini([ic[3], ic[2], ic[1], ic[0]], x + 15 + 71 + 0 + 0, y + 15 + 71) if False else ""
        b += txt(x, y + 167, 161, "t-foot", nm, "text-align:center;color:var(--lbl-1);font-weight:500")
    # 4th cell of each tile: mini grid (replace of the 4th big icon: draw plate then mini icons)
    for i, (nm, ic) in enumerate(cats):
        r, c = divmod(i, 2)
        x, y = 24 + c * 181, 124 + r * 200
        b += box(x + 15 + 71, y + 15 + 71, 60, 60, "", "", "background:rgba(255,255,255,.16);border-radius:14px")
        b += mini(ic, x + 15 + 71 + 1.5 + 0, y + 15 + 71 + 1.5)
    b += dots(2) .replace("top:661px", "top:661px")
    return b.replace(dots(2), "") + statusbar() + homeind()


def screen_folder():
    b = wallpaper() + grid(APPS_P1, 248, dim=True) + box(0, 0, 390, 844, "", "", "backdrop-filter:blur(22px);background:rgba(8,20,34,.28)")
    b += box(24, 64, 165, 165, "", "", "opacity:.0")
    px, py = 45, 272
    b += txt(px, py - 44, 300, "t-title2", "Media", "color:#fff;text-align:center")
    b += box(px, py, 300, 300, "g-thin lvl2", "", "border-radius:32px;background:rgba(245,242,234,.30)")
    ic = ["music", "photos", "camera", "recorder", "maps", "calendar", "notes", "weather", "clock"]
    for i, n in enumerate(ic):
        r, c = divmod(i, 3)
        b += icon_cell(n, c, py + 18 + r * 88, x0=px + 20, cw=260 / 3)
    for i in range(2):
        b += f'<div class="dot" style="left:{195 - 7.5 + i * 9}px;top:{py + 300 + 18}px;opacity:{1 if i == 0 else .35}"></div>'
    return b + statusbar() + homeind()


# ---------- notifications ----------
def notif_card(x, y, w, app, who, body, when, h=80, tier="g-thin", dark=False):
    c = "color:var(--ink)"
    inner = (box(12, 12, 32, 32, "", icon(app, 32)) + txt(54, 10, w - 120, "t-headline nowrap", who, c)
             + txt(w - 66, 12, 54, "t-foot sec", when, "text-align:right")
             + txt(54, 32, w - 66, "t-foot sec", body, "display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden"))
    return box(x, y, w, h, f"{tier} lvl1", inner, "border-radius:22px")


def stack(x, y, w, app, who, body, when, depth=2):
    s = ""
    for d in range(depth, 0, -1):
        s += box(x + 8 * d, y + 8 * d, w - 16 * d, 80, "g-thin", "", f"border-radius:22px;opacity:{1 - .25 * d}")
    return s + notif_card(x, y, w, app, who, body, when)


def screen_lock():
    b = wallpaper() + statusbar()
    b += txt(0, 64, 390, "t-headline", "Thursday 19 November", "text-align:center;color:var(--lbl-1)")
    b += txt(0, 90, 390, "t-hero", "10:24", "text-align:center;color:#fff")
    b += stack(16, 404, 358, "messages", "Ines", "Are we still on for lunch? I booked the corner table.", "9:58")
    b += stack(16, 500, 358, "calendar", "Release review", "Starts at 16:45 in Room 2. Agenda attached.", "10:02", depth=1)
    b += notif_card(16, 596, 358, "notes", "Notes", "Shared note updated: Taoci shopping list.", "9:30")
    for x, n in ((40, "torch"), (300, "camera")):
        b += box(x, 736, 50, 50, "g-thin", f'<div class="ctr" style="width:50px;height:50px;color:#fff">{g(n, 22, 2)}</div>', "border-radius:25px")
    return b + homeind()


def screen_notifs():
    b = wallpaper(True) + box(0, 0, 390, 844, "g-regular", "")
    b += statusbar("var(--ink)")
    b += txt(24, 59, 300, "t-large", "Notifications") + txt(24, 99, 300, "t-subhead sec", "Thursday 19 November")
    b += box(300, 64, 66, 32, "g-thin", '<div class="ctr t-caption" style="height:32px;font-weight:600">Clear all</div>', "border-radius:16px")
    b += txt(24, 138, 200, "t-caption sec", "TODAY", "letter-spacing:.06em")
    b += txt(24, 160, 200, "t-foot sec", "Messages") + box(306, 156, 60, 24, "g-thin", '<div class="ctr t-micro" style="height:24px;font-weight:600">Clear</div>', "border-radius:12px")
    b += stack(16, 184, 358, "messages", "Ines", "Are we still on for lunch? I booked the corner table.", "9:58")
    b += txt(24, 304, 200, "t-foot sec", "Calendar") + box(306, 300, 60, 24, "g-thin", '<div class="ctr t-micro" style="height:24px;font-weight:600">Clear</div>', "border-radius:12px")
    b += notif_card(16, 328, 358, "calendar", "Release review", "Starts at 16:45 in Room 2. Agenda attached.", "10:02")
    b += txt(24, 428, 200, "t-foot sec", "Notes") + box(306, 424, 60, 24, "g-thin", '<div class="ctr t-micro" style="height:24px;font-weight:600">Clear</div>', "border-radius:12px")
    b += notif_card(16, 452, 358, "notes", "Notes", "Shared note updated: Taoci shopping list.", "9:30")
    b += txt(24, 560, 200, "t-caption sec", "EARLIER", "letter-spacing:.06em")
    b += notif_card(16, 584, 358, "store", "Store", "3 app updates are ready to install.", "Yesterday")
    b += notif_card(16, 676, 358, "mail", "Mail", "Weekly digest: 12 new items in Inbox.", "Yesterday")
    return b + homeind("rgba(43,41,38,.55)")


def screen_qdeck():
    b = wallpaper(True) + box(0, 0, 390, 844, "g-regular", "") + statusbar("var(--ink)")
    X = 30
    def mod(x, y, w, h, inner, on=False):
        bg = "background:var(--accent);color:var(--accent-text)" if on else ""
        return box(x, y, w, h, "g-thin lvl1", inner, f"border-radius:22px;{bg}")
    def circ(x, y, ic, on):
        bg = "background:var(--accent);color:var(--accent-text)" if on else "background:rgba(43,41,38,.12)"
        return box(x, y, 56, 56, "", f'<div class="ctr" style="width:56px;height:56px">{g(ic, 26, 1.75)}</div>', f"border-radius:28px;{bg}")
    y1 = 70
    b += mod(X, y1, 158, 158, circ(12, 12, "wifi", True) + circ(90, 12, "bt", True) + circ(12, 90, "signal", False) + circ(90, 90, "plane", False))
    b += mod(X + 172, y1, 158, 158,
             art(14, 14, 44, 8) + txt(66, 18, 80, "t-foot nowrap", "Slow Taoci", "font-weight:600") + txt(66, 36, 80, "t-micro nowrap sec", "Cut Paper Trio")
             + box(14, 74, 130, 3, "", '<div style="width:42%;height:3px;background:var(--ink);border-radius:2px;opacity:.7"></div>', "background:rgba(43,41,38,.15);border-radius:2px")
             + box(14, 96, 130, 40, "", f'<div style="display:flex;justify-content:space-between;align-items:center;height:40px;padding:0 10px">{g("prev", 22)}{g("pause", 26)}{g("next", 22)}</div>'))
    y2 = y1 + 158 + 14
    def slider(x, ic, fill):
        return mod(x, y2, 72, 158, box(0, 158 - fill, 72, fill, "", "", "background:rgba(255,255,255,.85);border-radius:0") + box(0, 118, 72, 40, "ctr", g(ic, 24, 1.75), ""))
    b += slider(X, "sun", 100) + slider(X + 86, "vol", 62)
    b += mod(X + 172, y2, 72, 72, f'<div class="ctr" style="width:72px;height:72px">{g("rot", 26)}</div>')
    b += mod(X + 258, y2, 72, 72, f'<div class="ctr" style="width:72px;height:72px">{g("moon", 26)}</div>', on=True)
    b += mod(X + 172, y2 + 86, 72, 72, f'<div class="ctr" style="width:72px;height:72px">{g("torch", 26)}</div>')
    b += mod(X + 258, y2 + 86, 72, 72, f'<div class="ctr" style="width:72px;height:72px">{g("dock", 26)}</div>')
    y3 = y2 + 172
    for i, (ic, on) in enumerate([("rec", False), ("bolt", True), ("clk", False), ("grid", False)]):
        b += mod(X + i * 86, y3, 72, 72, f'<div class="ctr" style="width:72px;height:72px">{g(ic, 26)}</div>', on=on)
    for i, nm in enumerate(["Record", "Low power", "Timer", "Edit"]):
        b += txt(X + i * 86 - 7, y3 + 76, 86, "t-micro sec", nm, "text-align:center")
    return b + homeind("rgba(43,41,38,.55)")


# ---------- app screens ----------
def app_mini(fn):
    return fn()


def appbar(title, scheme_color="var(--ink)", right=""):
    return statusbar(scheme_color) + txt(24, 91, 300, "t-large", title) + right


def tabbar(items, active, dark=False):
    s = box(0, 754, 390, 56, "", "", "background:var(--paper-raised);box-shadow:0 -1px 0 var(--sep)")
    n = len(items)
    for i, (ic, lab) in enumerate(items):
        w = 390 / n
        col = "var(--accent)" if i == active else "var(--ink-2)"
        s += box(i * w, 754, w, 56, "", f'<div style="display:flex;flex-direction:column;align-items:center;padding-top:6px;color:{col}">{g(ic, 24)}<span class="t-micro">{lab}</span></div>')
    return s + box(0, 810, 390, 34, "", "", "background:var(--paper-raised)")


def search_field(y, label="Search", x=24, w=342):
    return box(x, y, w, 40, "", f'<div style="display:flex;align-items:center;gap:8px;height:40px;padding-left:12px;color:var(--ink-2)">{g("search", 18, 2)}<span class="t-callout">{label}</span></div>', "background:rgba(58,55,51,.08);border-radius:20px")


def screen_phone():
    b = statusbar("var(--ink)") + txt(0, 100, 390, "t-display", "555 0142", "text-align:center;font-variant-numeric:tabular-nums")
    b += txt(0, 170, 390, "t-foot sec", "Add to contacts", "text-align:center;color:var(--accent)")
    keys = [("1", ""), ("2", "ABC"), ("3", "DEF"), ("4", "GHI"), ("5", "JKL"), ("6", "MNO"), ("7", "PQRS"), ("8", "TUV"), ("9", "WXYZ"), ("*", ""), ("0", "+"), ("#", "")]
    for i, (d, l) in enumerate(keys):
        r, c = divmod(i, 3)
        x, y = 54 + c * 102, 224 + r * 92
        b += box(x, y, 78, 78, "", f'<div class="ctr" style="width:78px;height:78px;flex-direction:column"><div style="font:400 32px/34px var(--ui)">{d}</div><div class="t-micro sec" style="letter-spacing:.12em">{l or "&nbsp;"}</div></div>', "background:var(--paper-raised);border-radius:39px;box-shadow:var(--shadow-1)")
    b += box(156, 592, 78, 78, "", f'<div class="ctr" style="width:78px;height:78px;color:#fff">{g("phone", 1) if False else ico(GLYPH_RAW_PHONE, 32, 0, "#fff")}</div>', "background:#3fa76a;border-radius:39px;box-shadow:var(--shadow-1)")
    b += box(290, 610, 44, 44, "ctr", g("bksp", 26), "color:var(--ink-2)")
    b += tabbar([("star", "Favourites"), ("recents", "Recents"), ("person", "Contacts"), ("kpad", "Keypad"), ("vm", "Voicemail")], 3)
    return b + homeind("rgba(43,41,38,.55)")


GLYPH_RAW_PHONE = '<path d="M5 3.500c1-.500 2-.200 2.500 1l1 2.500c.300.800-.200 1.400-1 2 1 2.500 2.500 4 5 5 .600-.800 1.200-1.300 2-1l2.500 1c1.200.500 1.500 1.500 1 2.500-.800 1.700-3 2-6 .500C8 15.500 4 11 3 6c-.100-1 .800-2 2-2.500z"/>'


def avatar(x, y, s, letter, col):
    return box(x, y, s, s, "ctr", f'<span class="t-headline" style="color:#fff">{letter}</span>', f"background:{col};border-radius:{s / 2}px")


def screen_messages():
    b = appbar("Messages", right=box(318, 62, 48, 44, "ctr", g("compose", 24), "color:var(--accent)")) + search_field(139)
    rows = [("Ines", "Are we still on for lunch? I booked the corner table.", "9:58", "#35b6b0", True), ("Mateo", "Pushed the fix, can you check the build?", "9:12", "#3b82d6", True),
            ("Family", "Sam: Dinner at 7 on Sunday!", "Yesterday", "#d97757", False), ("Lena", "Thanks, got it.", "Yesterday", "#7a6fd1", False),
            ("Delivery", "Your parcel arrives today between 14 and 17.", "Tuesday", "#8a847a", False), ("Noor", "Sent a photo", "Monday", "#e5665a", False),
            ("Work chat", "Priya: Slides are in the shared folder", "Sunday", "#46a064", False)]
    for i, (n, m, t, c, unread) in enumerate(rows):
        y = 195 + i * 76
        b += avatar(24, y + 8, 52, n[0], c)
        if unread:
            b += box(8, y + 28, 10, 10, "", "", "background:var(--accent);border-radius:5px")
        b += txt(88, y + 8, 210, "t-headline nowrap", n) + txt(300, y + 10, 66, "t-foot sec", t, "text-align:right")
        b += txt(88, y + 30, 278, "t-subhead sec", m, "display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;line-height:20px")
        b += f'<div class="hr" style="left:88px;right:0;top:{y + 75}px"></div>'
    return b + tabbar([("list", "Chats"), ("person", "Contacts"), ("star", "Starred")], 0) + homeind("rgba(43,41,38,.55)")


def screen_notes():
    b = appbar("Notes", right=box(318, 62, 48, 44, "ctr", g("plus", 24), "color:var(--accent)")) + search_field(139)
    b += txt(24, 196, 200, "t-caption sec", "PINNED", "letter-spacing:.06em")
    notes = [("Taoci shopping list", "Clay, glaze tiles, sponge, kiln wash, shelf props", "Today"), ("Release checklist", "1. Freeze strings  2. Run VM gate  3. Tag", "Today"),
             ("Trip ideas", "Harbour walk, old town market, ferry at dusk", "Tuesday"), ("Recipe: flatbread", "300 g flour, 200 ml water, salt, olive oil", "Monday"),
             ("Meeting notes", "Design review: mask n = 4.6, grain 3 %, dock radius 32", "Sunday")]
    y = 218
    b += box(24, y, 342, 2 * 66, "", "", "background:var(--paper-raised);border-radius:22px;box-shadow:var(--shadow-1)")
    for i, (t, bd, d) in enumerate(notes):
        if i == 2:
            y += 24 + 0
            b += txt(24, y + 132 - 132 + 66 * 0 + 0 + 0, 0, "", "")
            b += txt(24, 218 + 132 + 12, 200, "t-caption sec", "EARLIER", "letter-spacing:.06em")
            b += box(24, 218 + 132 + 34, 342, 3 * 66, "", "", "background:var(--paper-raised);border-radius:22px;box-shadow:var(--shadow-1)")
        yy = 218 + i * 66 if i < 2 else 218 + 132 + 34 + (i - 2) * 66
        b += txt(40, yy + 10, 250, "t-headline nowrap", t) + txt(300, yy + 12, 54, "t-foot sec", d, "text-align:right")
        b += txt(40, yy + 33, 310, "t-subhead sec nowrap", bd)
        if i not in (1, 4):
            b += f'<div class="hr" style="left:40px;right:24px;top:{yy + 65}px"></div>'
    b += box(0, 754, 390, 56, "", f'<div style="display:flex;justify-content:center;align-items:center;height:56px;color:var(--ink-2);font:500 13px var(--ui)">5 notes</div>', "background:var(--paper-raised);box-shadow:0 -1px 0 var(--sep)")
    b += box(0, 810, 390, 34, "", "", "background:var(--paper-raised)")
    b += box(302, 678, 64, 64, "ctr", g("compose", 26, 1.75), "background:var(--accent);color:var(--accent-text);border-radius:32px;box-shadow:var(--shadow-3)")
    return b + homeind("rgba(43,41,38,.55)")


def screen_clock():
    b = appbar("World clock", right=box(318, 62, 48, 44, "ctr", g("plus", 24), "color:var(--accent)"))
    rows = [("Marlow", "Today, +0 h", "10:24"), ("Port Alder", "Today, +3 h", "13:24"), ("Kestrel Bay", "Today, -8 h", "02:24"), ("Tanager", "Tomorrow, +9 h", "19:24"), ("Orsolo", "Today, +1 h", "11:24")]
    for i, (c, d, t) in enumerate(rows):
        y = 150 + i * 76
        b += txt(24, y + 12, 200, "t-headline", c) + txt(24, y + 36, 200, "t-foot sec", d)
        b += txt(200, y + 6, 166, "t-title1 serif", t, "text-align:right;font-weight:600;font-variant-numeric:tabular-nums")
        b += f'<div class="hr" style="left:24px;right:0;top:{y + 75}px"></div>'
    # Ember compact: 126x36 at top, centred
    b += box(132, 8, 126, 36, "ctr", f'<div style="display:flex;gap:6px;align-items:center;color:#f3efe6;font:600 13px/16px var(--display);font-variant-numeric:tabular-nums">{g("timer", 16, 2)} 04:12</div>', "background:var(--ember);border-radius:18px;z-index:70")
    b += tabbar([("clk", "World clock"), ("alarm", "Alarm"), ("stopw", "Stopwatch"), ("timer", "Timer")], 0)
    return b + homeind("rgba(43,41,38,.55)")


def screen_calc():
    b = '<div class="abs" style="inset:0;background:#1E1B18"></div>' + statusbar("#F3EFE6")
    b += txt(24, 180, 342, "t-subhead", "1,284 + 36.5 ×", "text-align:right;color:#B4AC9F")
    b += txt(24, 206, 342, "t-display", "1,320.5", "text-align:right;color:#F3EFE6")
    rows = [["AC", "±", "%", "÷"], ["7", "8", "9", "×"], ["4", "5", "6", "−"], ["1", "2", "3", "+"], ["0", ".", "⌫", "="]]
    d = 76.5
    for r, row in enumerate(rows):
        for c, k in enumerate(row):
            x, y = 24 + c * (d + 12), 369.5 + r * (d + 12)
            op = k in "÷×−+="
            bg = "#E8906F" if op else ("#4A4640" if k in ("AC", "±", "%") else "#33302C")
            fg = "#2B1A12" if op else "#F3EFE6"
            b += box(x, y, d, d, "ctr", f'<span style="font:500 30px var(--ui)">{k}</span>', f"background:{bg};color:{fg};border-radius:{d / 2}px;box-shadow:0 1.5px 0 rgba(0,0,0,.28)")
    return b + homeind("rgba(243,239,230,.6)")


def screen_weather():
    b = '<div class="abs" style="inset:0;background:linear-gradient(180deg,#0b5fa5 0%,#1696b6 55%,#0a3f78 100%)"></div>' + statusbar()
    b += txt(0, 64, 390, "t-title2", "Marlow", "text-align:center;color:#fff")
    b += txt(0, 100, 390, "t-hero", "14°", "text-align:center;color:#fff")
    b += txt(0, 192, 390, "t-callout", "Light cloud", "text-align:center;color:var(--lbl-1)")
    b += txt(0, 216, 390, "t-subhead", "H: 17°  L: 9°", "text-align:center;color:var(--lbl-2)")
    hrs = [("Now", "14"), ("11", "15"), ("12", "16"), ("13", "16"), ("14", "14"), ("15", "13")]
    inner = txt(16, 12, 200, "t-caption sec", "HOURLY", "letter-spacing:.06em")
    for i, (h, t) in enumerate(hrs):
        inner += txt(10 + i * 53, 36, 52, "t-caption", h, "text-align:center") + box(10 + i * 53 + 14, 58, 24, 24, "", g("sun", 24), "") + txt(10 + i * 53, 90, 52, "t-headline", t + "°", "text-align:center")
    b += box(24, 262, 342, 128, "g-thin lvl1", inner, "border-radius:22px;color:var(--ink)")
    inner = txt(16, 12, 200, "t-caption sec", "7-DAY FORECAST", "letter-spacing:.06em")
    for i, (d, lo, hi) in enumerate([("Today", 9, 17), ("Fri", 8, 15), ("Sat", 7, 13), ("Sun", 6, 12), ("Mon", 7, 14)]):
        y = 40 + i * 44
        inner += txt(16, y + 10, 80, "t-callout", d) + box(100, y + 10, 24, 24, "", g("sun", 22), "")
        inner += txt(130, y + 12, 30, "t-subhead sec", f"{lo}°", "text-align:right")
        inner += box(170, y + 20, 110, 5, "", f'<div style="margin-left:{(lo - 6) * 8}px;width:{(hi - lo) * 8 + 8}px;height:5px;border-radius:3px;background:linear-gradient(90deg,#35b6b0,#d97757)"></div>', "background:rgba(43,41,38,.15);border-radius:3px")
        inner += txt(292, y + 12, 34, "t-subhead", f"{hi}°")
    b += box(24, 406, 342, 268, "g-thin lvl1", inner, "border-radius:22px;color:var(--ink)")
    b += box(24, 690, 165, 56, "g-thin lvl1", txt(16, 8, 140, "t-micro sec", "WIND") + txt(16, 24, 140, "t-subhead", "12 km/h NW"), "border-radius:22px;color:var(--ink)")
    b += box(201, 690, 165, 56, "g-thin lvl1", txt(16, 8, 140, "t-micro sec", "HUMIDITY") + txt(16, 24, 140, "t-subhead", "71 %"), "border-radius:22px;color:var(--ink)")
    return b + homeind()


def list_rows(items, x, y, w, rh=52, icon_size=30, chev=True):
    s = box(x, y, w, rh * len(items), "", "", "background:var(--paper-raised);border-radius:22px;box-shadow:var(--shadow-1)")
    for i, it in enumerate(items):
        yy = y + i * rh
        name, ic, val = it
        tx = x + 16
        if ic:
            s += box(x + 14, yy + (rh - icon_size) / 2, icon_size, icon_size, "", icon(ic, icon_size))
            tx = x + 14 + icon_size + 12
        s += txt(tx, yy + (rh - 22) / 2, w - 120, "t-body nowrap", name)
        if val:
            s += txt(x + w - 150, yy + (rh - 20) / 2, 118, "t-subhead sec", val, "text-align:right")
        if chev:
            s += box(x + w - 28, yy + (rh - 16) / 2, 16, 16, "", g("chev", 14, 2), "color:var(--ink-2);opacity:.6")
        if i < len(items) - 1:
            s += f'<div class="hr" style="left:{tx}px;right:{24 + 0}px;top:{yy + rh}px;left:{tx}px;width:{x + w - tx}px"></div>'
    return s


def screen_files():
    b = appbar("Files", right=box(318, 62, 48, 44, "ctr", g("plus", 24), "color:var(--accent)")) + search_field(139)
    b += txt(24, 196, 200, "t-caption sec", "LOCATIONS", "letter-spacing:.06em")
    b += list_rows([("Home", "files", ""), ("Documents", "docs", "42 items"), ("Downloads", "folder", "8 items"), ("Pictures", "photos", "1,204 items"), ("Taoci disk", "monitor", "38 GB free")], 24, 218, 342)
    b += txt(24, 494, 200, "t-caption sec", "RECENT", "letter-spacing:.06em")
    for i, (n, ic) in enumerate([("report.md", "docs"), ("sketch.svg", "editor"), ("notes.txt", "notes"), ("build.log", "terminal")]):
        x = 24 + i * 85.5
        b += box(x + 8, 516, 60, 60, "", icon(ic, 60)) + txt(x, 582, 85.5, "t-caption nowrap", n, "text-align:center")
    return b + tabbar([("folder", "Browse"), ("recents", "Recents"), ("shared", "Shared")], 0) + homeind("rgba(43,41,38,.55)")


def screen_settings():
    b = appbar("Settings") + search_field(139)
    b += box(24, 195, 342, 72, "", avatar(14, 12, 48, "X", "#d97757") + txt(74, 14, 200, "t-headline", "Xavi") + txt(74, 38, 240, "t-foot sec", "Taoci account, Raku"), "background:var(--paper-raised);border-radius:22px;box-shadow:var(--shadow-1)")
    b += list_rows([("Wi-Fi", "browser", "Harbour-5G"), ("Bluetooth", "recorder", "On"), ("Mobile data", "phone", "")], 24, 283, 342)
    b += list_rows([("Notifications", "calendar", ""), ("Focus", "clock", "Work"), ("Sound", "music", "")], 24, 453, 342)
    b += list_rows([("Display and brightness", "weather", ""), ("Home and Shelf", "files", ""), ("Wallpaper", "photos", ""), ("Quick deck", "calculator", "")], 24, 623, 342)
    return b + homeind("rgba(43,41,38,.55)")


def screen_camera():
    b = '<div class="abs" style="inset:0;background:#0c0b0a"></div>'
    b += box(0, 47, 390, 520, "", f'<div class="ctr t-caption" style="height:520px;color:#7a746a;text-align:center;padding:0 60px;background:repeating-linear-gradient(45deg,#17140f 0 14px,#1c1914 14px 28px)">Camera preview placeholder<br>(design mockup: no capture)</div>', "")
    b += "".join(f'<div class="abs" style="left:{x}px;top:47px;width:1px;height:520px;background:rgba(255,255,255,.18)"></div>' for x in (130, 260)) + "".join(f'<div class="abs" style="top:{y}px;left:0;width:390px;height:1px;background:rgba(255,255,255,.18)"></div>' for y in (220, 393))
    b += statusbar("#fff") + box(24, 62, 44, 44, "g-ultrathin", f'<div class="ctr" style="width:44px;height:44px;color:#fff">{g("flash", 20, 2)}</div>', "border-radius:22px;background:rgba(255,255,255,.12)")
    for i, (z, on) in enumerate([("0.5", 0), ("1x", 1), ("2", 0)]):
        b += box(142 + i * 40, 520, 36, 36, "ctr", f'<span class="t-caption" style="color:{"#2b1a12" if on else "#fff"};font-weight:600">{z}</span>', f"border-radius:18px;background:{'var(--accent)' if on else 'rgba(255,255,255,.14)'}")
    for i, m in enumerate(["Video", "Photo", "Portrait"]):
        b += txt(105 + i * 70, 592, 70, "t-subhead", m, f"text-align:center;color:{'#E8906F' if i == 1 else '#fff'};font-weight:{600 if i == 1 else 400}")
    b += box(48, 664, 56, 56, "", icon("photos", 56))
    b += box(159, 652, 72, 72, "", '<div style="width:72px;height:72px;border-radius:36px;border:4px solid #fff;padding:4px"><div style="width:56px;height:56px;border-radius:28px;background:#fff"></div></div>')
    b += box(286, 664, 56, 56, "g-ultrathin", f'<div class="ctr" style="width:56px;height:56px;color:#fff">{g("flip", 26, 2)}</div>', "border-radius:28px;background:rgba(255,255,255,.12)")
    return b + homeind()


def screen_browser():
    b = statusbar("var(--ink)")
    b += txt(24, 70, 300, "t-large", "Browser")
    b += txt(24, 128, 200, "t-caption sec", "FAVOURITES", "letter-spacing:.06em")
    favs = [("Docs", "#d97757"), ("Maps", "#46a064"), ("News", "#3b82d6"), ("Mail", "#4cb1e8"), ("Wiki", "#7a6fd1"), ("Radio", "#e5665a"), ("Code", "#2b2926"), ("Shop", "#e8b04a")]
    for i, (n, c) in enumerate(favs):
        r, k = divmod(i, 4)
        x, y = 24 + k * 85.5 + 12.75, 152 + r * 100
        b += box(x, y, 60, 60, "ctr", f'<span class="t-title2" style="color:#fff">{n[0]}</span>', f"background:{c};border-radius:14px;box-shadow:var(--shadow-1)")
        b += txt(24 + k * 85.5, y + 66, 85.5, "t-caption", n, "text-align:center")
    b += txt(24, 364, 200, "t-caption sec", "FREQUENTLY VISITED", "letter-spacing:.06em")
    b += list_rows([("Taoci documentation", "docs", "taoci.example"), ("Glaze design notes", "notes", "glaze.example"), ("Weather: Marlow", "weather", "weather.example")], 24, 386, 342, chev=False)
    b += box(0, 754, 390, 90, "g-thick", "", "")
    b += box(24, 738, 342, 48, "g-thin lvl2", f'<div style="display:flex;align-items:center;gap:8px;height:48px;padding-left:16px;color:var(--ink-2)">{g("search", 18, 2)}<span class="t-callout">Search or enter address</span></div>', "border-radius:24px;background:rgba(251,249,244,.9)")
    return b + homeind("rgba(43,41,38,.55)")


def screen_terminal():
    b = '<div class="abs" style="inset:0;background:#1E1B18"></div>' + statusbar("#F3EFE6")
    b += box(24, 56, 342, 36, "", f'<div style="display:flex;gap:8px;height:36px;align-items:center"><div class="t-caption ctr" style="height:30px;padding:0 14px;border-radius:15px;background:#33302C;color:#F3EFE6;font-weight:600">glaze@taoci</div><div class="t-caption ctr" style="height:30px;padding:0 14px;border-radius:15px;color:#B4AC9F">htop</div><div style="margin-left:auto;color:#B4AC9F">{g("plus", 20)}</div></div>')
    lines = [("p", "ls -l"), ("o", "total 4"), ("o", "drwxr-xr-x 2 glaze glaze 4096 Nov 19 mockups"), ("p", "taoci-care status"), ("o", "compositor   ok"), ("o", "shell        ok"), ("o", "tier         T0 (paper)"), ("p", "uname -m"), ("o", "aarch64"), ("p", "")]
    y = 108
    for k, t in lines:
        if k == "p":
            b += f'<div class="abs" style="left:24px;top:{y}px;width:342px;font:400 13px/18px var(--mono);color:#F3EFE6;white-space:pre"><span style="color:#E8906F">glaze@taoci</span><span style="color:#B4AC9F">:</span><span style="color:#58bfb7">~</span><span style="color:#B4AC9F">$ </span>{t}{"<span style=background:#F3EFE6;color:#1E1B18> </span>" if not t else ""}</div>'
        else:
            b += txt(24, y, 342, "", t, "font:400 13px/18px var(--mono);color:#B4AC9F;white-space:pre")
        y += 18
    for i, k in enumerate(["Esc", "Tab", "Ctrl", "Alt", "↑", "↓", "←", "→"]):
        b += box(4 + i * 48.5, 766, 44, 32, "ctr", f'<span class="t-caption" style="color:#F3EFE6">{k}</span>', "background:#33302C;border-radius:8px;box-shadow:0 1.5px 0 rgba(0,0,0,.28)")
    return b + homeind("rgba(243,239,230,.6)")


# ---------- keyboard (4.6) ----------
def keyboard(y_top=566, pressed=None, balloon=None, sugg=("hello", "Hello", "help")):
    K = 32.8
    out = box(0, y_top, 390, 278, "g-thick", "", "border-radius:0")
    for i, s in enumerate(sugg):
        out += txt(i * 130, y_top + 11, 130, "t-callout", s, f"text-align:center;color:var(--ink);{'font-weight:600' if i == 1 else ''}")
        if i:
            out += f'<div class="abs" style="left:{i * 130}px;top:{y_top + 10}px;width:1px;height:24px;background:var(--sep)"></div>'
    def key(x, y, w, label, special=False, glyph=None):
        bg = "rgba(58,55,51,.16)" if special else "rgba(251,249,244,.92)"
        if pressed and label == pressed:
            bg = "rgba(255,255,255,1)"
        inner = glyph if glyph else f'<span style="font:400 22px/26px var(--ui)">{label}</span>'
        return box(x, y, w, 36, "ctr", inner, f"background:{bg};border-radius:8px;box-shadow:0 1.5px 0 rgba(58,55,51,.18);color:var(--ink)"), (x, y, w)
    pos = {}
    ys = [y_top + 44 + 10 + i * 46 for i in range(4)]
    for i, ch in enumerate("qwertyuiop"):
        s, p = key(4 + i * 38.8, ys[0], K, ch); out += s; pos[ch] = p
    for i, ch in enumerate("asdfghjkl"):
        s, p = key(23.4 + i * 38.8, ys[1], K, ch); out += s; pos[ch] = p
    sw = 52.2
    s, _ = key(4, ys[2], sw, "", True, g("shift", 20, 2)); out += s
    for i, ch in enumerate("zxcvbnm"):
        s, p = key(4 + sw + 6 + i * 38.8, ys[2], K, ch); out += s; pos[ch] = p
    s, _ = key(390 - 4 - sw, ys[2], sw, "", True, g("bksp", 22, 1.75)); out += s
    s, _ = key(4, ys[3], 52.2, "123", True); out += s.replace("22px/26px", "15px/20px")
    s, _ = key(62.2, ys[3], 40, "", True, g("emoji", 22, 1.75)); out += s
    s, _ = key(108.2, ys[3], 191.8, "space"); out += s.replace("22px/26px", "15px/20px")
    s, _ = key(306, ys[3], 80, "return", True); out += s.replace("22px/26px", "15px/20px")
    if balloon:
        x, y, w = pos[balloon]
        bw = w * 1.4
        bx = x - (bw - w) / 2
        out += box(bx, y - 56 - 4, bw, 56, "ctr", f'<span style="font:600 32px/36px var(--ui)">{balloon}</span>', "background:#FBF9F4;border-radius:10px;box-shadow:var(--shadow-2);color:var(--ink);z-index:80")
        out += box(x + 2, y - 8, w - 4, 12, "", "", "background:#FBF9F4;z-index:79")
    return out


def screen_keyboard():
    b = statusbar("var(--ink)")
    b += box(0, 47, 390, 56, "", avatar(179, 2, 32, "I", "#35b6b0"), "box-shadow:0 1px 0 var(--sep)")
    b += txt(0, 82, 390, "t-micro sec", "Ines", "text-align:center")
    def bub(x, y, w, h, s, me):
        bg = "var(--accent)" if me else "var(--paper-raised)"
        col = "var(--accent-text)" if me else "var(--ink)"
        return box(x, y, w, h, "", f'<div class="t-body" style="padding:8px 14px;color:{col}">{s}</div>', f"background:{bg};border-radius:20px;box-shadow:var(--shadow-1)")
    b += bub(16, 120, 250, 72, "Are we still on for lunch? I booked the corner table.", False)
    b += bub(160, 206, 214, 40, "Yes! See you at 13:00", True)
    b += bub(16, 260, 230, 40, "Perfect, bring the notes", False)
    b += bub(130, 314, 244, 40, "Sounds good, see you at", True)
    b += box(0, 506, 390, 60, "", box(12, 8, 316, 44, "", f'<div class="t-body" style="padding:10px 16px">hello<span style="color:var(--accent)">|</span></div>', "background:var(--paper-raised);border-radius:22px;box-shadow:inset 0 0 0 1px var(--sep)") + box(336, 12, 40, 40, "ctr", g("mic", 22), "color:var(--ink-2)"), "background:var(--paper)")
    b += keyboard(pressed="g", balloon="g", sugg=("hello", "Hello", "help"))
    return b + homeind("rgba(43,41,38,.55)")


def screen_search():
    b = wallpaper(True) + box(0, 0, 390, 844, "g-regular", "") + statusbar("var(--ink)")
    b += box(16, 59, 358, 44, "g-thick", f'<div style="display:flex;align-items:center;gap:8px;height:44px;padding-left:14px">{g("search", 18, 2)}<span class="t-body">ter</span><span style="color:var(--accent);font-size:22px;margin-left:-6px">|</span><div style="margin-left:auto;margin-right:14px" class="t-subhead sec">Cancel</div></div>', "border-radius:22px")
    rows = [("Top hit", "terminal", "Terminal", "App"), ("Apps", "store", "Store", "App"), ("Apps", "settings", "Settings: Terminal font", "Settings"), ("Files", "docs", "terminal-notes.md", "Documents"), ("Files", "editor", "cutter.rs", "Projects"), ("Recent", "calculator", "3 × 7.5 = 22.5", "Calculator")]
    y = 118
    last = None
    for sec, ic, t, sub in rows:
        if sec != last:
            b += txt(24, y, 200, "t-caption sec", sec.upper(), "letter-spacing:.06em")
            y += 24
            last = sec
        b += box(16, y, 358, 56, "", box(8, 8, 40, 40, "", icon(ic, 40)) + txt(60, 8, 260, "t-headline nowrap", t) + txt(60, 30, 260, "t-foot sec", sub), "")
        y += 56
    b += keyboard(sugg=("terminal", "term", "terms"))
    return b + homeind("rgba(43,41,38,.55)")


# ---------- app switcher ----------
def card_content(fn):
    return fn()


def screen_switcher():
    b = wallpaper(True) + box(0, 0, 390, 844, "g-regular", "") + statusbar("var(--ink)")
    cw, ch = 281, 608
    cards = [(-1, "browser", "Browser", screen_browser), (0, "messages", "Messages", screen_messages), (1, "notes", "Notes", screen_notes)]
    for pos, ic, nm, fn in sorted(cards, key=lambda c: -abs(c[0])):
        sc = 1 - 0.05 * abs(pos)
        w, h = cw * sc, ch * sc
        cx = 195 + pos * 234
        x, y = cx - w / 2, 150 + (ch - h) / 2
        inner = f'<div style="position:absolute;left:0;top:0;width:390px;height:844px;transform:scale({w / 390});transform-origin:0 0">{fn()}</div>'
        b += box(x, y, w, h, "lvl3", inner, "border-radius:28px;overflow:hidden;background:var(--paper)")
        b += box(x, y - 44, w, 32, "", box(0, 0, 32, 32, "", icon(ic, 32)) + txt(42, 5, w - 50, "t-headline nowrap", nm), "")
    b += box(0, 780, 390, 20, "ctr", '<div class="t-micro sec">Swipe a card up to close</div>')
    return b + homeind("rgba(43,41,38,.55)")


# ---------- tablet ----------
def screen_tablet():
    W_, H_ = 834, 1194
    b = '<div class="wp" style="background-position:center"></div>'
    # status bar 32 pt (doc 11.2)
    b += f'<div class="statusbar" style="color:#fff;height:32px"><div class="time" style="left:48px;top:6px">10:24</div><div class="right" style="right:48px;top:6px">{SIG}{WIFI}{BATT}</div></div>'
    cw = (834 - 96) / 6
    pitch = 160
    y0 = 80
    wi = 4 * cw - 6
    cal = (txt(20, 16, 200, "t-caption", "THURSDAY", "color:var(--accent);font-weight:600;letter-spacing:.04em") + txt(20, 36, 200, "t-display", "19")
           + txt(20, 108, 200, "t-subhead sec", "November 2026"))
    for i, (t, ttl, c) in enumerate([("10:30", "Design sync", "#d97757"), ("13:00", "Lunch with Ines", "#35b6b0"), ("16:45", "Release review", "#3b82d6")]):
        cal += box(240, 28 + i * 80, 3, 60, "", "", f"background:{c};border-radius:2px") + txt(254, 28 + i * 80 + 4, 300, "t-headline", ttl) + txt(254, 28 + i * 80 + 30, 300, "t-foot sec", t + " today")
    b += box(48, y0, wi, 2 * pitch - 12, "g-thin lvl1", cal, "border-radius:24px;color:var(--ink)")
    mus = art(20, 20, 96, 14) + txt(130, 28, 80, "t-headline", "Slow Taoci") + txt(130, 52, 100, "t-foot sec", "The Cut Paper Trio")
    mus += box(20, 150, 200, 3, "", '<div style="width:42%;height:3px;background:var(--ink);border-radius:2px;opacity:.7"></div>', "background:rgba(43,41,38,.15);border-radius:2px")
    mus += box(20, 170, 200, 40, "", f'<div style="display:flex;justify-content:space-between;align-items:center;height:40px;padding:0 20px">{g("prev", 22)}{g("pause", 26)}{g("next", 22)}</div>')
    mus = mus.replace("200px", "200px")
    b += box(48 + wi + 12, y0, 786 - (48 + wi + 12), 2 * pitch - 12, "g-thin lvl1", mus, "border-radius:24px;color:var(--ink)")
    names = APPS_P1[:18] if len(APPS_P1) >= 18 else APPS_P1 + ["docs", "editor"]
    for i, n in enumerate(names):
        r, c = divmod(i, 6)
        b += icon_cell(n, c, y0 + (2 + r) * pitch, x0=48, cw=cw, s=72, lh=18, gap=6).replace("font:500 12px/16px", "font:500 13px/18px")
    # dock: 7 pinned + divider + 3 recents, icon 60 pitch 74
    pin = ["phone", "messages", "browser", "camera", "files", "settings", "music"]
    rec = ["terminal", "notes", "maps"]
    dw = 10 * 74 + 22 + 28
    dx = (834 - dw) / 2
    dy = 1194 - 13 - 8 - 92
    b += box(dx, dy, dw, 92, "g-thin lvl2", "", "border-radius:32px")
    x = dx + 14
    for n in pin:
        b += icon_at(n, x + 7, dy + 16, 60); x += 74
    b += box(x + 10, dy + 22, 1, 48, "", "", "background:rgba(255,255,255,.4)")
    x += 22
    for n in rec:
        b += icon_at(n, x + 7, dy + 16, 60); x += 74
    b += box(417 - 56, dy - 12 - 36, 112, 36, "g-thin", f'<div class="ctr" style="height:36px;gap:6px;color:#fff">{g("search", 16, 2)}<span class="t-subhead" style="color:#fff">Search</span></div>', "border-radius:18px")
    for i in range(3):
        b += f'<div class="dot" style="left:{417 - 12 + i * 9}px;top:{dy - 12 - 36 - 18}px;opacity:{1 if i == 0 else .35}"></div>'
    b += f'<div class="home-ind" style="background:rgba(255,255,255,.88)"></div>'
    return b


SCREENS = [
    ("01-home-1", "Home page 1", screen_home1), ("02-home-2", "Home page 2 (widget stack)", screen_home2),
    ("03-shelf", "Shelf (app library)", screen_shelf), ("04-folder-open", "Folder open", screen_folder),
    ("05-lock", "Lock screen", screen_lock), ("06-notification-centre", "Notification centre", screen_notifs),
    ("07-quick-deck", "Quick deck (control centre)", screen_qdeck), ("08-app-switcher", "App switcher", screen_switcher),
    ("09-search", "Search", screen_search), ("10-phone", "Phone (keypad)", screen_phone),
    ("11-messages", "Messages", screen_messages), ("12-notes", "Notes", screen_notes), ("13-clock", "Clock", screen_clock),
    ("14-calculator", "Calculator", screen_calc), ("15-weather", "Weather", screen_weather), ("16-files", "Files", screen_files),
    ("17-settings", "Settings", screen_settings), ("18-camera", "Camera (placeholder)", screen_camera),
    ("19-browser", "Browser launcher", screen_browser), ("20-terminal", "Terminal", screen_terminal),
    ("21-keyboard", "Keyboard up", screen_keyboard),
]

if __name__ == "__main__":
    for name, title, fn in SCREENS:
        dark = name in ("14-calculator", "20-terminal")
        html = page(name, title, fn(), scheme="dark" if dark else None)
        open(os.path.join(OUT, name + ".html"), "w").write(html)
    open(os.path.join(OUT, "22-tablet-home.html"), "w").write(page("22-tablet-home", "Tablet portrait home", screen_tablet(), tablet=True))
    print("ok", len(SCREENS) + 1)
