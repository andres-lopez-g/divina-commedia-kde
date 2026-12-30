#!/usr/bin/env python3
"""Generate the Divina Commedia KDE Plasma theme packages.

Outputs into ./themes:
  color-schemes/Divina<Name>.colors
  konsole/Divina<Name>.colorscheme + Divina<Name>.profile
  plasma/desktoptheme/Divina<Name>/...
  plasma/look-and-feel/org.divina.<name>.desktop/...
  icons/divina-launcher.svg
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from palettes import PALETTES, color_scheme, desktop_theme_colors, konsole_scheme  # noqa: E402

THEMES = ROOT / "themes"
WALL = ROOT / "wallpapers"
# install.sh substitutes @HOME@ with the real home directory when installing,
# so the generated packages contain no machine-specific paths.
INSTALL_WALL = Path("@HOME@/.local/share/wallpapers")

ICON = {
    "Inferno": ("Bibata-Modern-Amber", "Papirus-Dark", "#d9a557", "#d14a27"),
    "Purgatorio": ("Bibata-Modern-Classic", "Papirus-Dark", "#e0a578", "#b9859a"),
    "Paradiso": ("Bibata-Modern-Classic", "Papirus-Light", "#b68633", "#2c4a80"),
}


def icon_svg(gold: str, flame: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
  <defs>
    <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fbe9c0"/>
      <stop offset="0.45" stop-color="{gold}"/>
      <stop offset="1" stop-color="#a9692f"/>
    </linearGradient>
    <linearGradient id="flame" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffd98a"/>
      <stop offset="0.55" stop-color="{flame}"/>
      <stop offset="1" stop-color="#7c2415"/>
    </linearGradient>
  </defs>
  <circle cx="32" cy="32" r="28" fill="none" stroke="url(#gold)" stroke-width="2.2"/>
  <circle cx="32" cy="32" r="23.6" fill="none" stroke="{gold}" stroke-width="0.8" opacity="0.55"/>
  <path d="M 32 8.5 C 36 18.5, 46.5 23.5, 44 37.5 C 42.3 47, 37.2 52.5, 32 56 C 26.8 52.5, 21.7 47, 20 37.5 C 17.5 23.5, 28 18.5, 32 8.5 Z" fill="url(#gold)"/>
  <path d="M 32 26.5 C 35.4 32.5, 39.3 36.5, 37.6 43.5 C 36.6 48.3, 34 50.8, 32 52.2 C 30 50.8, 27.4 48.3, 26.4 43.5 C 24.7 36.5, 28.6 32.5, 32 26.5 Z" fill="url(#flame)"/>
  <circle cx="32" cy="43.2" r="2.2" fill="#fff0c9" opacity="0.9"/>
  <circle cx="32" cy="5.3" r="1.2" fill="{gold}"/>
  <circle cx="32" cy="58.7" r="1.2" fill="{gold}"/>
  <circle cx="5.3" cy="32" r="1.2" fill="{gold}"/>
  <circle cx="58.7" cy="32" r="1.2" fill="{gold}"/>
</svg>
'''


def layout_js(name: str) -> str:
    p = PALETTES[name]
    launchers = [
        "applications:org.kde.dolphin.desktop",
        "applications:org.kde.konsole.desktop",
        "applications:org.kde.kate.desktop",
        "applications:chromium.desktop",
        "applications:org.kde.gwenview.desktop",
        "applications:systemsettings.desktop",
        "applications:org.kde.spectacle.desktop",
    ]
    launchers_js = json.dumps(launchers)
    return f'''// Divina Commedia · {name} — Plasma 6 layout
// Top floating pill: launcher, clock, system tray
// Bottom floating dock: pinned applications

// remove existing panels first (safe to re-run)
var oldPanels = panels();
for (var i = oldPanels.length - 1; i >= 0; i--) {{
    oldPanels[i].remove();
}}

var top = new Panel();
top.location = "top";
top.height = 44;
top.lengthMode = "fit";
top.alignment = "center";
top.offset = 0;
top.floating = true;
top.floatingApplets = false;
top.opacity = "translucent";
top.hiding = "none";

var launcher = top.addWidget("org.kde.plasma.kickoff");
launcher.currentConfigGroup = ["/Configuration/General"];
launcher.writeConfig("icon", "divina-launcher");
launcher.currentConfigGroup = ["Shortcuts"];
launcher.writeConfig("global", "Alt+F1");

var clock = top.addWidget("org.kde.plasma.digitalclock");
clock.currentConfigGroup = ["Appearance"];
clock.writeConfig("showDate", true);
clock.writeConfig("autoFontAndSize", false);
clock.writeConfig("fontFamily", "Cinzel");
clock.writeConfig("fontSize", 12);
clock.writeConfig("fontWeight", 75);
clock.writeConfig("fontStyleName", "Bold");
clock.writeConfig("dateFormat", "ddd d MMM");

top.addWidget("org.kde.plasma.systemtray");

var dock = new Panel();
dock.location = "bottom";
dock.height = 56;
dock.lengthMode = "fit";
dock.alignment = "center";
dock.offset = 0;
dock.floating = true;
dock.floatingApplets = false;
dock.opacity = "translucent";
dock.hiding = "autohide";

var tasks = dock.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", {launchers_js});

var desktopsArray = desktopsForActivity(currentActivity());
for (var j = 0; j < desktopsArray.length; j++) {{
    desktopsArray[j].wallpaperPlugin = "org.kde.image";
    desktopsArray[j].currentConfigGroup = ["/Wallpaper/org.kde.image/General"];
    desktopsArray[j].writeConfig("Image", "file://{INSTALL_WALL}/Divina{name}/contents/images/1920x1080.png");
}}
'''


def build() -> None:
    # clean generated theme folders
    for sub in ["color-schemes", "konsole", "icons"]:
        shutil.rmtree(THEMES / sub, ignore_errors=True)
        (THEMES / sub).mkdir(parents=True, exist_ok=True)
    shutil.rmtree(THEMES / "plasma", ignore_errors=True)

    for name, p in PALETTES.items():
        hid = p["id"]
        # colour scheme
        (THEMES / "color-schemes" / f"{hid}.colors").write_text(color_scheme(name), encoding="utf-8")

        # konsole
        (THEMES / "konsole" / f"{hid}.colorscheme").write_text(konsole_scheme(name), encoding="utf-8")
        profile = "\n".join([
            "[Appearance]",
            f"ColorScheme={hid}",
            "Font=JetBrainsMono Nerd Font,11,-1,5,50,0,0,0,0,0",
            "Opacity=0.94",
            "Blur=true",
            "",
            "[General]",
            f"Name=Divina · {p['title']}",
            "Parent=FALLBACK/",
            "",
            "[Scrolling]",
            "HistoryMode=2",
            "",
        ])
        (THEMES / "konsole" / f"{hid}.profile").write_text(profile, encoding="utf-8")

        # plasma desktop theme: Breeze-based, overridden colour palette
        dt = THEMES / "plasma" / "desktoptheme" / hid
        dt.mkdir(parents=True, exist_ok=True)
        meta = {
            "KPackageStructure": "Plasma/Theme",
            "KPlugin": {
                "Authors": [{"Email": "", "Name": "Divina Commedia Rice"}],
                "Category": "Plasma Theme",
                "Description": f"Divina · {p['title']} — {p['motto']}",
                "Id": hid,
                "License": "GPL-3.0-or-later",
                "Name": f"Divina · {p['title']}",
                "Version": "1.0",
            },
            "X-Plasma-API": "5.0",
        }
        (dt / "metadata.json").write_text(json.dumps(meta, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")
        (dt / "colors").write_text(desktop_theme_colors(name), encoding="utf-8")
        (dt / "plasmarc").write_text(
            "[AdaptiveTransparency]\nenabled=true\n\n[Wallpaper]\ndefaultWallpaperTheme=Next\ndefaultWidth=1920\ndefaultHeight=1080\n",
            encoding="utf-8",
        )

        # look and feel package
        lf_id = p["look_and_feel"]
        lf = THEMES / "plasma" / "look-and-feel" / lf_id
        (lf / "contents" / "layouts").mkdir(parents=True, exist_ok=True)
        (lf / "contents" / "previews").mkdir(parents=True, exist_ok=True)
        cursor, icons, _, _ = ICON[name]
        lf_meta = {
            "KPackageStructure": "Plasma/LookAndFeel",
            "KPlugin": {
                "Authors": [{"Email": "", "Name": "Divina Commedia Rice"}],
                "Category": "Global Themes",
                "Description": f"Tema global inspirado en la Divina Comedia y los grabados de Durero. {p['title']} — {p['motto']}",
                "Description[en]": f"Global theme inspired by the Divine Comedy and Dürer engravings. {p['title']} — {p['motto']}",
                "EnabledByDefault": False,
                "Id": lf_id,
                "License": "GPL-3.0-or-later",
                "Name": f"Divina · {p['title']}",
                "Name[es]": f"Divina · {p['title']}",
                "Version": "1.0",
            },
        }
        (lf / "metadata.json").write_text(json.dumps(lf_meta, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")
        defaults = "\n".join([
            "[kdeglobals][KDE]",
            "widgetStyle=Breeze",
            "",
            "[kdeglobals][General]",
            f"ColorScheme={hid}",
            "",
            "[kdeglobals][Icons]",
            f"Theme={icons}",
            "",
            "[kcminputrc][Mouse]",
            f"cursorTheme={cursor}",
            "",
            "[kwinrc][org.kde.kdecoration2]",
            "library=org.kde.breeze",
            "theme=Breeze",
            "",
            "[plasmarc][Theme]",
            f"name={hid}",
            "",
            "[Wallpaper]",
            "Image=" + f"file://{INSTALL_WALL}/Divina{name}/contents/images/1920x1080.png",
            "",
            "[ksplashrc][KSplash]",
            "Theme=org.kde.breeze.desktop",
            "",
        ])
        (lf / "contents" / "defaults").write_text(defaults, encoding="utf-8")
        (lf / "contents" / "layouts" / "org.kde.plasma.desktop-layout.js").write_text(layout_js(name), encoding="utf-8")
        # preview in the global-theme chooser: real screenshot when available,
        # downscaled so the packages stay light
        from PIL import Image

        shot = ROOT / "screenshots" / f"Divina{name}-desktop.png"
        prev = WALL / f"Divina{name}-preview.png"
        source = shot if shot.exists() else prev
        if source.exists():
            im = Image.open(source).convert("RGB")
            im.resize((480, 270), Image.LANCZOS).save(
                lf / "contents" / "previews" / "preview.png", optimize=True)
            im.resize((1280, 720), Image.LANCZOS).save(
                lf / "contents" / "previews" / "fullscreenpreview.jpg", quality=88, optimize=True)

        # icon per variant (gold flame) + shared logo
        _, _, gold, flame = ICON[name]
        (THEMES / "icons" / f"divina-launcher-{name.lower()}.svg").write_text(icon_svg(gold, flame), encoding="utf-8")

    (THEMES / "icons" / "divina-launcher.svg").write_text(icon_svg("#e2ad5c", "#d14a27"), encoding="utf-8")
    print("themes generated at", THEMES)


if __name__ == "__main__":
    build()
