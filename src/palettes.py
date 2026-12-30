"""Shared colour language for the Divina Commedia KDE rice.

Three cantiche, three moods:
  Inferno    – warm obsidian, ember red, antique gold
  Purgatorio – slate twilight, dawn copper, pale rose
  Paradiso   – ivory paper, sapphire ink, gilded accents
"""
from __future__ import annotations

VARIANTS = ["Inferno", "Purgatorio", "Paradiso"]


def rgb(value):
    if isinstance(value, str):
        value = value.lstrip("#")
        return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))
    return tuple(value)


def s(value, with_alpha=None):
    if isinstance(value, str):
        if value.startswith("#"):
            r, g, b = rgb(value)
        else:
            return value
    elif len(value) == 4:
        r, g, b, a = value
        return f"{r},{g},{b},{a}"
    else:
        r, g, b = value
    if with_alpha is not None:
        return f"{r},{g},{b},{with_alpha}"
    return f"{r},{g},{b}"


PALETTES = {
    "Inferno": {
        "id": "DivinaInferno",
        "look_and_feel": "org.divina.inferno.desktop",
        "title": "Inferno",
        "subtitle": "La Divina Commedia · Dante Alighieri",
        "motto": "Lasciate ogne speranza, voi ch'intrate.",
        "paper": "#120c0c",
        "panel": "#170f0f",
        "accent": "#d9a557",
        "accent_strong": "#cf5a32",
        "selection_bg": "#9e3a1f",
        "selection_alt": "#b04627",
        "selection_text": "#fff4e3",
        "selection_inactive": "#e0c9b0",
        "selection_link": "#ffd28a",
        "selection_neg": "#ffb3a3",
        "selection_neu": "#ffe0a3",
        "selection_pos": "#c9e6b0",
        "selection_visited": "#f0c7e3",
        "window": "#171111",
        "window_alt": "#1f1717",
        "view": "#100c0c",
        "view_alt": "#191313",
        "button": "#261c1b",
        "button_alt": "#322422",
        "header": "#1e1515",
        "header_alt": "#261b1a",
        "complementary": "#140f0f",
        "complementary_alt": "#1c1515",
        "tooltip": "#2a1e1c",
        "tooltip_alt": "#211716",
        "text": "#f1e6d3",
        "text_inactive": "#9c8a76",
        "text_active": "#f2b866",
        "link": "#e4b469",
        "negative": "#e46752",
        "neutral": "#e6ad4c",
        "positive": "#9fb872",
        "visited": "#c799b8",
        "focus": "#d9a557",
        "hover": "#e8b96b",
        "wm_active_bg": (29, 20, 19, 242),
        "wm_active_blend": "#281a16",
        "wm_active_fg": "#f1d6aa",
        "wm_inactive_bg": (20, 14, 14, 232),
        "wm_inactive_blend": "#140e0e",
        "wm_inactive_fg": "#9a8670",
        "disabled_color": "#3a3a3a",
        "konsole": {
            "bg": "#0c0909", "fg": "#e8dcc8",
            "colors": [
                "#1a1313", "#d9533b", "#8fae6a", "#d9a557",
                "#7b8fb3", "#b07d9b", "#7ba6a0", "#d8cbb8",
                "#5a4a44", "#f07055", "#adc884", "#f0c674",
                "#9aafd0", "#c99ab6", "#99c4be", "#fbf3e5",
            ],
        },
        "wall": {
            "bg": ["#0b0807", "#130d0c", "#0d0908"],
            "glow": "#6b2914",
            "glow_opacity": 0.62,
            "title_from": "#f8e3b4", "title_to": "#c98c45",
            "text": "#f1e6d3", "text_dim": "#b7a288",
            "gold": "#d9a557", "line": "#c99a5a",
            "plate_shadow": "#7a2a12", "plate_light": "#f6dba3",
            "particles": "#e6a35a", "particles_opacity": 0.5,
            "stars": 34, "style": "dark",
            "engraving": "caballero",
            "durer": "Albrecht Dürer · Ritter, Tod und Teufel · 1513",
            "cantica": "INFERNO",
            "canto": "CANTO PRIMO",
            "title_size": 150,
            "quote": ["Nel mezzo del cammin di nostra vita", "mi ritrovai per una selva oscura."],
            "quote_size": 47,
            "quote_credit": "Dante Alighieri · Inferno I, 1–2",
        },
    },
    "Purgatorio": {
        "id": "DivinaPurgatorio",
        "look_and_feel": "org.divina.purgatorio.desktop",
        "title": "Purgatorio",
        "subtitle": "La Divina Commedia · Dante Alighieri",
        "motto": "Per correr miglior acque alza le vele omai la navicella del mio ingegno.",
        "paper": "#111823",
        "panel": "#172130",
        "accent": "#e0a578",
        "accent_strong": "#d68d60",
        "selection_bg": "#3d5374",
        "selection_alt": "#486287",
        "selection_text": "#f7f4ed",
        "selection_inactive": "#c9d4e4",
        "selection_link": "#f6cd9e",
        "selection_neg": "#ffaaa0",
        "selection_neu": "#ffe1a0",
        "selection_pos": "#bee6cd",
        "selection_visited": "#e6c8f5",
        "window": "#161e2c",
        "window_alt": "#1c2534",
        "view": "#0f151f",
        "view_alt": "#151c28",
        "button": "#1f2939",
        "button_alt": "#273346",
        "header": "#1a2333",
        "header_alt": "#202b3d",
        "complementary": "#131a26",
        "complementary_alt": "#1b2433",
        "tooltip": "#222d3f",
        "tooltip_alt": "#1c2636",
        "text": "#e9e3d8",
        "text_inactive": "#8b96a9",
        "text_active": "#f0b27c",
        "link": "#e6b27f",
        "negative": "#d9776b",
        "neutral": "#e5b45c",
        "positive": "#8bb39b",
        "visited": "#b99acd",
        "focus": "#e0a270",
        "hover": "#eeb889",
        "wm_active_bg": (24, 33, 48, 242),
        "wm_active_blend": "#233044",
        "wm_active_fg": "#ecd6b8",
        "wm_inactive_bg": (16, 22, 33, 232),
        "wm_inactive_blend": "#101621",
        "wm_inactive_fg": "#8b96a9",
        "disabled_color": "#3a3a3a",
        "konsole": {
            "bg": "#0f141d", "fg": "#e6e0d6",
            "colors": [
                "#1a2130", "#d97a72", "#8bb39b", "#e0b172",
                "#8197c2", "#b08fbc", "#8ab7bd", "#d5d2cb",
                "#4a566c", "#f2958c", "#a9d1b8", "#f4cb8f",
                "#a3b6dd", "#cdb0d8", "#a9d4d9", "#faf6ee",
            ],
        },
        "wall": {
            "bg": ["#0c121c", "#141d2b", "#0e1520"],
            "glow": "#54425f",
            "glow_opacity": 0.62,
            "title_from": "#f7dfc8", "title_to": "#dd9c7d",
            "text": "#ece6dc", "text_dim": "#a4adc0",
            "gold": "#e0a578", "line": "#d6a17c",
            "plate_shadow": "#52658f", "plate_light": "#f7e1cd",
            "particles": "#dfc4bd", "particles_opacity": 0.5,
            "stars": 46, "style": "dark",
            "engraving": "melencolia",
            "durer": "Albrecht Dürer · Melencolia I · 1514",
            "cantica": "PURGATORIO",
            "canto": "CANTO PRIMO",
            "title_size": 104,
            "quote": ["Per correr miglior acque alza le vele", "omai la navicella del mio ingegno."],
            "quote_size": 47,
            "quote_credit": "Dante Alighieri · Purgatorio I, 1–2",
        },
    },
    "Paradiso": {
        "id": "DivinaParadiso",
        "look_and_feel": "org.divina.paradiso.desktop",
        "title": "Paradiso",
        "subtitle": "La Divina Commedia · Dante Alighieri",
        "motto": "L'amor che move il sole e l'altre stelle.",
        "paper": "#f3eee4",
        "panel": "#f1ece2",
        "accent": "#b68633",
        "accent_strong": "#2c4a80",
        "selection_bg": "#2c4a80",
        "selection_alt": "#375a94",
        "selection_text": "#fdf8ee",
        "selection_inactive": "#cbd6e8",
        "selection_link": "#fad69a",
        "selection_neg": "#ffb2a5",
        "selection_neu": "#ffe4a5",
        "selection_pos": "#beebce",
        "selection_visited": "#e6ccf8",
        "window": "#f3eee4",
        "window_alt": "#ebe5d9",
        "view": "#faf7f0",
        "view_alt": "#f0ebe0",
        "button": "#ece6da",
        "button_alt": "#e2dacb",
        "header": "#ebe5d9",
        "header_alt": "#e3dccf",
        "complementary": "#e9e3d7",
        "complementary_alt": "#e0d9cb",
        "tooltip": "#faf7f0",
        "tooltip_alt": "#f0eadd",
        "text": "#1e2a42",
        "text_inactive": "#71798a",
        "text_active": "#a67a2c",
        "link": "#2e5596",
        "negative": "#b3453c",
        "neutral": "#b38028",
        "positive": "#3e7d5c",
        "visited": "#6f5b9b",
        "focus": "#b68633",
        "hover": "#c99a48",
        "wm_active_bg": (27, 45, 82, 245),
        "wm_active_blend": "#223760",
        "wm_active_fg": "#f2e2c0",
        "wm_inactive_bg": (58, 74, 102, 235),
        "wm_inactive_blend": "#3a4a66",
        "wm_inactive_fg": "#cfd6e4",
        "disabled_color": "#c9c2b4",
        "konsole": {
            "bg": "#faf7f0", "fg": "#1e2a42",
            "colors": [
                "#1e2a42", "#a6413a", "#3f7d5a", "#a87a2a",
                "#2e4f8f", "#7b4f8f", "#2f7c8a", "#e8e2d6",
                "#71798a", "#c05a52", "#4f946c", "#c0913c",
                "#3d62a8", "#9466a8", "#3f95a3", "#fdfaf3",
            ],
        },
        "wall": {
            "bg": ["#f4efe5", "#efe8da", "#e9e1d2"],
            "glow": "#dfe7f5",
            "glow_opacity": 0.9,
            "title_from": "#1c3059", "title_to": "#35568e",
            "text": "#1e2a42", "text_dim": "#5d6679",
            "gold": "#a57a2e", "line": "#b08a45",
            "plate_shadow": "#0f1729", "plate_light": "#33466d",
            "particles": "#b68a3d", "particles_opacity": 0.55,
            "stars": 54, "style": "light",
            "engraving": "san_jeronimo",
            "durer": "Albrecht Dürer · Hieronymus im Gehäus · 1514",
            "cantica": "PARADISO",
            "canto": "CANTO XXXIII",
            "title_size": 140,
            "quote": ["L'amor che move il sole e l'altre stelle."],
            "quote_size": 51,
            "quote_credit": "Dante Alighieri · Paradiso XXXIII, 145",
        },
    },
}

# Konsole profiles share this key order
KONSOLE_ANSI_NAMES = [f"Color{i}" for i in range(8)] + [f"Color{i}" for i in range(8, 16)]


def desktop_theme_colors(name: str) -> str:
    """Breeze-style Plasma desktoptheme colours file."""
    p = PALETTES[name]
    def block(section, bg, alt, fg=None, focus=None, hover=None):
        fg = fg or p["text"]
        focus = focus or p["focus"]
        hover = hover or p["hover"]
        lines = [f"[{section}]"]
        if alt is not None:
            lines.append(f"BackgroundAlternate={s(alt)}")
        if bg is not None:
            lines.append(f"BackgroundNormal={s(bg)}")
        lines += [
            f"DecorationFocus={s(focus)}",
            f"DecorationHover={s(hover)}",
            f"ForegroundActive={s(p['text_active'])}",
            f"ForegroundInactive={s(p['text_inactive'])}",
            f"ForegroundLink={s(p['link'])}",
            f"ForegroundNegative={s(p['negative'])}",
            f"ForegroundNeutral={s(p['neutral'])}",
            f"ForegroundNormal={s(fg)}",
            f"ForegroundPositive={s(p['positive'])}",
            f"ForegroundVisited={s(p['visited'])}",
        ]
        return "\n".join(lines)

    wm = [
        "[WM]",
        f"activeBackground={s(p['wm_active_bg'])}",
        f"activeBlend={s(p['wm_active_blend'])}",
        f"activeForeground={s(p['wm_active_fg'])}",
        f"inactiveBackground={s(p['wm_inactive_bg'])}",
        f"inactiveBlend={s(p['wm_inactive_blend'])}",
        f"inactiveForeground={s(p['wm_inactive_fg'])}",
    ]
    parts = [
        "[ColorEffects:Disabled]",
        f"Color={s(p['disabled_color'])}",
        "ColorAmount=0",
        "ColorEffect=0",
        "ContrastAmount=0.65",
        "ContrastEffect=1",
        "IntensityAmount=0.1",
        "IntensityEffect=2",
        "",
        "[ColorEffects:Inactive]",
        "ChangeSelectionColor=true",
        "Color=112,111,110",
        "ColorAmount=0.025",
        "ColorEffect=2",
        "ContrastAmount=0.1",
        "ContrastEffect=2",
        "Enable=false",
        "IntensityAmount=0",
        "IntensityEffect=0",
        "",
        block("Colors:Button", p["button"], p["button_alt"]),
        "",
        block("Colors:Complementary", p["complementary"], p["complementary_alt"]),
        "",
        block("Colors:Header", p["header"], p["header_alt"]),
        "",
        "[Colors:Header][Inactive]",
        f"BackgroundAlternate={s(p['header_alt'])}",
        f"BackgroundNormal={s(p['header'])}",
        f"DecorationFocus={s(p['focus'])}",
        f"DecorationHover={s(p['hover'])}",
        f"ForegroundActive={s(p['text_active'])}",
        f"ForegroundInactive={s(p['text_inactive'])}",
        f"ForegroundLink={s(p['link'])}",
        f"ForegroundNegative={s(p['negative'])}",
        f"ForegroundNeutral={s(p['neutral'])}",
        f"ForegroundNormal={s(p['text'])}",
        f"ForegroundPositive={s(p['positive'])}",
        f"ForegroundVisited={s(p['visited'])}",
        "",
        block("Colors:Selection", p["selection_bg"], p["selection_alt"],
              fg=p["selection_text"], focus=p["focus"], hover=p["hover"])
        .replace(f"ForegroundInactive={s(p['text_inactive'])}", f"ForegroundInactive={s(p['selection_inactive'])}")
        .replace(f"ForegroundLink={s(p['link'])}", f"ForegroundLink={s(p['selection_link'])}")
        .replace(f"ForegroundNegative={s(p['negative'])}", f"ForegroundNegative={s(p['selection_neg'])}")
        .replace(f"ForegroundNeutral={s(p['neutral'])}", f"ForegroundNeutral={s(p['selection_neu'])}")
        .replace(f"ForegroundPositive={s(p['positive'])}", f"ForegroundPositive={s(p['selection_pos'])}")
        .replace(f"ForegroundVisited={s(p['visited'])}", f"ForegroundVisited={s(p['selection_visited'])}"),
        "",
        block("Colors:Tooltip", p["tooltip"], p["tooltip_alt"]),
        "",
        block("Colors:View", p["view"], p["view_alt"]),
        "",
        block("Colors:Window", p["window"], p["window_alt"]),
        "",
        "[General]",
        f"ColorScheme={p['id']}",
        f"Name=Divina · {p['title']}",
        "shadeSortColumn=true",
        "",
        "[KDE]",
        "contrast=4",
        "",
        "\n".join(wm),
        "",
    ]
    return "\n".join(parts)


def color_scheme(name: str) -> str:
    """KDE colour scheme (.colors)."""
    p = PALETTES[name]

    def block(section, bg, alt, fg, inactive, link, neg, neu, pos, visited, focus, hover):
        return "\n".join([
            f"[{section}]",
            f"BackgroundAlternate={s(alt)}",
            f"BackgroundNormal={s(bg)}",
            f"DecorationFocus={s(focus)}",
            f"DecorationHover={s(hover)}",
            f"ForegroundActive={s(p['text_active'])}",
            f"ForegroundInactive={s(inactive)}",
            f"ForegroundLink={s(link)}",
            f"ForegroundNegative={s(neg)}",
            f"ForegroundNeutral={s(neu)}",
            f"ForegroundNormal={s(fg)}",
            f"ForegroundPositive={s(pos)}",
            f"ForegroundVisited={s(visited)}",
        ])

    normal = (p["text"], p["text_inactive"], p["link"], p["negative"],
              p["neutral"], p["positive"], p["visited"])
    sel = (p["selection_text"], p["selection_inactive"], p["selection_link"],
           p["selection_neg"], p["selection_neu"], p["selection_pos"], p["selection_visited"])

    parts = [
        f"# Divina Commedia · {p['title']} colour scheme",
        "",
        "[ColorEffects:Disabled]",
        f"Color={s(p['disabled_color'])}",
        "ColorAmount=0",
        "ColorEffect=0",
        "ContrastAmount=0.65",
        "ContrastEffect=1",
        "IntensityAmount=0.1",
        "IntensityEffect=2",
        "",
        "[ColorEffects:Inactive]",
        "ChangeSelectionColor=true",
        "Color=112,111,110",
        "ColorAmount=0.025",
        "ColorEffect=2",
        "ContrastAmount=0.1",
        "ContrastEffect=2",
        "Enable=false",
        "IntensityAmount=0",
        "IntensityEffect=0",
        "",
        block("Colors:Button", p["button"], p["button_alt"], *normal, p["focus"], p["hover"]),
        "",
        block("Colors:Complementary", p["complementary"], p["complementary_alt"], *normal, p["focus"], p["hover"]),
        "",
        block("Colors:Header", p["header"], p["header_alt"], *normal, p["focus"], p["hover"]),
        "",
        block("Colors:Header][Inactive", p["header"], p["header_alt"], *normal, p["focus"], p["hover"]),
        "",
        block("Colors:Selection", p["selection_bg"], p["selection_alt"], *sel, p["focus"], p["hover"]),
        "",
        block("Colors:Tooltip", p["tooltip"], p["tooltip_alt"], *normal, p["focus"], p["hover"]),
        "",
        block("Colors:View", p["view"], p["view_alt"], *normal, p["focus"], p["hover"]),
        "",
        block("Colors:Window", p["window"], p["window_alt"], *normal, p["focus"], p["hover"]),
        "",
        "[General]",
        f"ColorScheme={p['id']}",
        f"Name=Divina · {p['title']}",
        "shadeSortColumn=true",
        "",
        "[KDE]",
        "contrast=4",
        "",
        "[WM]",
        f"activeBackground={s(p['wm_active_bg'])}",
        f"activeBlend={s(p['wm_active_blend'])}",
        f"activeForeground={s(p['wm_active_fg'])}",
        f"inactiveBackground={s(p['wm_inactive_bg'])}",
        f"inactiveBlend={s(p['wm_inactive_blend'])}",
        f"inactiveForeground={s(p['wm_inactive_fg'])}",
        "",
    ]
    return "\n".join(parts)


def konsole_scheme(name: str) -> str:
    p = PALETTES[name]
    k = p["konsole"]
    lines = ["[Background]", f"Color={s(k['bg'])}", "", "[Foreground]", f"Color={s(k['fg'])}", ""]
    for i, c in enumerate(k["colors"]):
        lines += [f"[Color{i}]", f"Color={s(c)}", ""]
    lines += ["[General]", f"Description=Divina · {p['title']}", "Opacity=1", "Wallpaper=", ""]
    return "\n".join(lines)
