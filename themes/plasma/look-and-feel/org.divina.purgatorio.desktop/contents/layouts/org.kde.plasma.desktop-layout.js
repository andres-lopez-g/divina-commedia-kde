// Divina Commedia · Purgatorio — Plasma 6 layout
// Top floating pill: launcher, clock, system tray
// Bottom floating dock: pinned applications

// remove existing panels first (safe to re-run)
var oldPanels = panels();
for (var i = oldPanels.length - 1; i >= 0; i--) {
    oldPanels[i].remove();
}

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
tasks.writeConfig("launchers", ["applications:org.kde.dolphin.desktop", "applications:org.kde.konsole.desktop", "applications:org.kde.kate.desktop", "applications:chromium.desktop", "applications:org.kde.gwenview.desktop", "applications:systemsettings.desktop", "applications:org.kde.spectacle.desktop"]);

var desktopsArray = desktopsForActivity(currentActivity());
for (var j = 0; j < desktopsArray.length; j++) {
    desktopsArray[j].wallpaperPlugin = "org.kde.image";
    desktopsArray[j].currentConfigGroup = ["/Wallpaper/org.kde.image/General"];
    desktopsArray[j].writeConfig("Image", "file://@HOME@/.local/share/wallpapers/DivinaPurgatorio/contents/images/1920x1080.png");
}
