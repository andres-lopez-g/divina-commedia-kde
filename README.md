# Divina Commedia — rice para KDE Plasma 6

Un *rice* completo para KDE Plasma 6 inspirado en la **Divina Comedia** de Dante
Alighieri y en los grabados de **Alberto Durero**. Tres cantos, tres paletas,
tres grabados y tres fondos inmersivos sin una sola letra encima.

| Inferno | Purgatorio | Paradiso |
|---|---|---|
| ![Divina · Inferno](screenshots/DivinaInferno-desktop.png) | ![Divina · Purgatorio](screenshots/DivinaPurgatorio-desktop.png) | ![Divina · Paradiso](screenshots/DivinaParadiso-desktop.png) |

| Canto | Paleta | Grabado de Durero | Ambiente |
|---|---|---|---|
| **Inferno** | obsidiana cálida, brasa, oro viejo | *Ritter, Tod und Teufel* (El caballero, la muerte y el diablo), 1513 | ascuas, humo y horno rojo |
| **Purgatorio** | pizarra nocturna, cobre al alba, rosa pálido | *Melencolia I*, 1514 | cielo estrellado con niebla rosada al pie |
| **Paradiso** | marfil luminoso, zafiro, oro | *Hieronymus im Gehäus* (San Jerónimo en su estudio), 1514 | luz celestial, rayos y rosa celeste |

Los tres grabados pertenecen a las *Meisterstiche* de Durero: copias de dominio
público de la National Gallery of Art / Wikimedia Commons.

---

## Qué incluye

- **Fondos de pantalla** 1920×1080 (y previsualizaciones a 960×540) en
  `wallpapers/`: el grabado flota en el centro con *bloom*, rodeado de anillos
  concéntricos (los nueve círculos/cielos), niebla procedural, polvo de
  oro/ascuas y luz volumétrica. Sin texto.
- **3 esquemas de color** KDE (`themes/color-schemes/Divina*.colors`).
- **3 temas de Plasma** (`themes/plasma/desktoptheme/Divina*`) basados en Breeze
  con paleta propia y transparencia adaptativa.
- **3 temas globales** de Ajustes del Sistema (`org.divina.*.desktop`) con su
  previsualización real, iconos, cursores, decoración Breeze, esquema de color,
  fondo y diseño de paneles.
- **Iconos**: Papirus-Dark (Inferno/Purgatorio) y Papirus-Light (Paradiso);
  cursores Bibata-Modern-Amber / Bibata-Modern-Classic.
- **Icono de lanzador propio** (`divina-launcher.svg`): llama dorada con anillo.
- **Tipografías**: Cinzel y Cinzel Decorative (títulos), Cormorant Garamond
  (citas) y EB Garamond; se instalan en `~/.local/share/fonts/DivinaCommedia`.
  El resto de la interfaz usa Inter y JetBrainsMono Nerd Font.
- **Konsole**: perfiles y esquemas `DivinaInferno`, `DivinaPurgatorio` y
  `DivinaParadiso` (fondo ligeramente transparente, desenfoque activado).
- **Escritorio**:
  - Barra superior flotante centrada tipo píldora: lanzador con la llama, reloj
    y bandeja del sistema.
  - Dock inferior flotante centrado con Dolphin, Konsole, Kate, Chromium,
    Gwenview, Ajustes y Spectacle fijados, con **ocultación automática** (aparece
    al acercar el puntero al borde inferior).
  - Opción para ocultar los iconos del escritorio y dejar el fondo limpio.

## Requisitos

- KDE Plasma 6 (probado en Plasma 6.8 sobre CachyOS/Arch, Wayland).
- Para el aspecto completo: tema de iconos **Papirus** (`papirus-icon-theme`) y
  cursores **Bibata** (`bibata-cursor-theme`). Si faltan, Plasma usará su
  fallback de iconos/cursores.
- Para reconstruir fondos y temas: Python 3 con `numpy` y `Pillow` (solo para
  desarrollo; el repositorio ya incluye todo generado).
- `install.sh` no necesita root: todo se instala en el home del usuario.

## Instalación

```bash
git clone https://github.com/andres-lopez-g/divina-commedia-kde.git
cd divina-commedia-kde
./install.sh
~/.local/bin/divina backup     # guarda tu config KDE actual en ~/.local/state/divina-commedia/backup
~/.local/bin/divina layout     # crea la barra superior y el dock (reemplaza los paneles actuales)
~/.local/bin/divina inferno    # aplica el canto por defecto
```

`install.sh` copia todo a `~/.local/share/` (`fonts`, `wallpapers`,
`color-schemes`, `konsole`, `plasma/desktoptheme`, `plasma/look-and-feel`,
`icons/hicolor`) y el comando a `~/.local/bin/divina`.

## Uso

```bash
divina inferno         # aplica Divina · Inferno
divina purgatorio      # aplica Divina · Purgatorio
divina paradiso        # aplica Divina · Paradiso
divina status          # canto activo y qué hay configurado
divina layout          # recrea barra + dock (reinicia los paneles)
divina clean-desktop   # oculta los iconos del escritorio
divina show-desktop    # vuelve a mostrarlos
divina backup          # guarda la config KDE actual
divina restore         # restaura el respaldo y reinicia Plasma
```

`~/.local/bin` suele estar en el `PATH`; si no, usa la ruta completa o añádelo.

El cambio de canto es en caliente: esquema de color, tema de Plasma, iconos,
cursores, decoración de ventanas, tipografías, fondo, perfil de Konsole y el
icono del lanzador. El diseño de paneles es el mismo para los tres cantos, por
eso solo se aplica una vez (o con `divina layout`).

> `divina restore` vuelve a la configuración previa (incluidos los paneles
> originales). También puedes volver a lanzar `divina layout` después.

## Estructura del proyecto

```text
divina-commedia-kde/
├── bin/divina                    # conmutador de cantos
├── install.sh                    # instalador de usuario (sin root)
├── engravings/                   # escaneos originales de Durero (dominio público)
├── fonts/                        # Cinzel, Cinzel Decorative, Cormorant, EB Garamond
├── wallpapers/                   # Divina*.png (1920×1080) + previews
├── screenshots/                  # capturas reales del escritorio por canto
├── themes/
│   ├── color-schemes/            # *.colors
│   ├── konsole/                  # *.profile y *.colorscheme
│   ├── icons/                    # divina-launcher*.svg
│   └── plasma/
│       ├── desktoptheme/Divina*/ # tema de Plasma (colors, metadata, plasmarc)
│       └── look-and-feel/org.divina.*.desktop/  # tema global + layout.js
├── src/
│   ├── palettes.py               # paletas de los tres cantos
│   ├── build_wallpapers.py       # genera los fondos a partir de los grabados
│   └── build_theme.py            # genera esquemas, temas, perfiles y L&F
├── LICENSE                       # GPL-3.0-or-later
└── README.md
```

### Reconstruir

```bash
python3 src/build_wallpapers.py   # fondos + previews (~15 s)
python3 src/build_theme.py        # temas y paquetes
./install.sh                      # instalar en ~/.local/share
```

Los fondos se generan con `numpy` y `Pillow` a partir de los grabados en
`engravings/`; los temas, esquemas, perfiles de Konsole y paquetes de Plasma se
generan desde `src/palettes.py`.

## Las paletas

- **Inferno**: fondo `#120c0c`, panel `#170f0f`, texto marfil `#f1e6d3`,
  acento oro viejo `#d9a557`, brasa `#cf5a32`, selección `#9e3a1f`.
- **Purgatorio**: fondo `#161e2c`, panel `#172130`, texto `#e9e3d8`,
  acento cobre al alba `#e0a578`, selección pizarra `#3d5374`.
- **Paradiso**: fondo marfil `#f3eee4`, panel `#f1ece2`, texto tinta zafiro
  `#1e2a42`, acento oro `#b68633`, selección zafiro `#2c4a80`, barra de título
  zafiro profundo con texto dorado.

El detalle completo (colores de ventana, vistas, botones, tooltips, selección,
estados y esquemas ANSI de Konsole) está en `src/palettes.py`.

## Créditos y licencias

- **Grabados**: Alberto Durero (1471–1528), dominio público. Copias digitales:
  *Knight, Death and Devil* (NGA 598, CC0), *Melencolia I* (Google Art Project),
  *Hieronymus im Gehäus* (Wikimedia Commons).
- **Tipografías**: Cinzel y Cinzel Decorative (Natanael Gama), Cormorant
  Garamond (Christian Thalmann) y EB Garamond (Georg Duffner) — SIL Open Font
  License 1.1; descargadas de Google Fonts (ver `fonts/licenses/`).
- **Código y temas propios**: GPL-3.0-or-later (ver `LICENSE`).
- **Componentes del sistema**: iconos Papirus (GPL-3.0), cursores Bibata
  (GPL-3.0), Breeze (KDE, LGPL/GPL) e iconos de interfaz de KDE; no se
  redistribuyen, se usan del sistema.
- Inspiración literaria: *La Divina Commedia* de Dante Alighieri (dominio público).
