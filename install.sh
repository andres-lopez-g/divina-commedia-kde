#!/usr/bin/env bash
# Install the Divina Commedia KDE rice into the user's XDG directories.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DATA="$HOME/.local/share"

echo "· fonts"
mkdir -p "$DATA/fonts/DivinaCommedia"
cp -f "$ROOT"/fonts/*.ttf "$DATA/fonts/DivinaCommedia/"
fc-cache -f "$DATA/fonts/DivinaCommedia" >/dev/null 2>&1 || fc-cache -f >/dev/null 2>&1

echo "· wallpapers"
for v in Inferno Purgatorio Paradiso; do
  pkg="$DATA/wallpapers/Divina$v"
  mkdir -p "$pkg/contents/images"
  cp -f "$ROOT/wallpapers/Divina$v.png" "$pkg/contents/images/1920x1080.png"
  cat > "$pkg/metadata.json" <<EOF
{
    "KPackageStructure": "Wallpaper/Images",
    "KPlugin": {
        "Authors": [ { "Name": "Divina Commedia Rice" } ],
        "Id": "Divina$v",
        "License": "GPL-3.0-or-later",
        "Name": "Divina · $v",
        "Name[es]": "Divina · $v"
    }
}
EOF
done

echo "· colour schemes & Konsole"
mkdir -p "$DATA/color-schemes" "$DATA/konsole"
cp -f "$ROOT"/themes/color-schemes/*.colors "$DATA/color-schemes/"
cp -f "$ROOT"/themes/konsole/* "$DATA/konsole/"

echo "· Plasma desktop themes"
mkdir -p "$DATA/plasma/desktoptheme"
rm -rf "$DATA/plasma/desktoptheme"/DivinaInferno "$DATA/plasma/desktoptheme"/DivinaPurgatorio "$DATA/plasma/desktoptheme"/DivinaParadiso
cp -r "$ROOT"/themes/plasma/desktoptheme/DivinaInferno "$ROOT"/themes/plasma/desktoptheme/DivinaPurgatorio "$ROOT"/themes/plasma/desktoptheme/DivinaParadiso "$DATA/plasma/desktoptheme/"

echo "· Plasma global themes"
mkdir -p "$DATA/plasma/look-and-feel"
rm -rf "$DATA/plasma/look-and-feel"/org.divina.inferno.desktop "$DATA/plasma/look-and-feel"/org.divina.purgatorio.desktop "$DATA/plasma/look-and-feel"/org.divina.paradiso.desktop
cp -r "$ROOT"/themes/plasma/look-and-feel/org.divina.* "$DATA/plasma/look-and-feel/"
# personalise machine paths in the installed copies
for lf in "$DATA"/plasma/look-and-feel/org.divina.*.desktop; do
  sed -i "s|@HOME@|$HOME|g" "$lf/contents/defaults" "$lf/contents/layouts/org.kde.plasma.desktop-layout.js"
done

echo "· launcher icon"
mkdir -p "$DATA/icons/hicolor/scalable/apps"
cp -f "$ROOT/themes/icons/divina-launcher.svg" "$DATA/icons/hicolor/scalable/apps/divina-launcher.svg"
for v in inferno purgatorio paradiso; do
  cp -f "$ROOT/themes/icons/divina-launcher-$v.svg" "$DATA/icons/hicolor/scalable/apps/divina-launcher-$v.svg"
done

echo "· divina command"
mkdir -p "$HOME/.local/bin"
install -m 755 "$ROOT/bin/divina" "$HOME/.local/bin/divina"

if command -v kbuildsycoca6 >/dev/null 2>&1; then
  kbuildsycoca6 --noincremental >/dev/null 2>&1 || true
fi

echo
echo "Instalado. Aplica un canto con:  divina inferno | purgatorio | paradiso"
echo "Para volver a tu tema anterior:  divina restore"
