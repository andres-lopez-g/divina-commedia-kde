#!/usr/bin/env python3
"""Divina Commedia — immersive, text-free wallpapers built from Dürer engravings.

Each canto is a full atmospheric scene: layered radial light, fractal smoke and
mist, nine concentric rings, a blurred "ghost" of the engraving in the
background, drifting particles, and the crisp engraving floating at the centre
with bloom. No typography at all.

Outputs: wallpapers/Divina{Inferno,Purgatorio,Paradiso}.png (1920x1080)
         wallpapers/Divina*-preview.png (960x540)
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ENG = ROOT / "engravings"
LAYERS = ROOT / "src" / "wallpaper_layers"
OUT = ROOT / "wallpapers"
W, H = 1920, 1080
CX, CY = 960, 540

SOURCES = {
    "Inferno": dict(src="caballero.jpg", crop=(25, 25, 3059, 3975)),
    "Purgatorio": dict(src="melencolia.jpg", crop=(52, 58, 3514, 4448)),
    "Paradiso": dict(src="san_jeronimo.jpg", crop=(10, 6, 3037, 3956)),
}


# ----------------------------------------------------------------------------- helpers
def hexrgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255.0


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0 + 1e-9), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def grid():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    return x, y


X, Y = grid()


def vertical_gradient(stops):
    ys = np.linspace(0, 1, H, dtype=np.float32)
    pos = np.array([p for p, _ in stops], np.float32)
    cols = np.stack([hexrgb(c) for _, c in stops])
    col = np.stack([np.interp(ys, pos, cols[:, i]) for i in range(3)], axis=1)
    return np.repeat(col[:, None, :], W, axis=1).astype(np.float32)


def radial_weight(cx, cy, rx, ry, power=2.0):
    d = np.sqrt(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2)
    return np.clip(1.0 - d, 0.0, 1.0) ** power


def screen_radial(canvas, color, cx, cy, rx, ry, strength=1.0, power=2.0):
    w = radial_weight(cx, cy, rx, ry, power) * strength
    c = hexrgb(color)
    canvas[:] = 1.0 - (1.0 - canvas) * (1.0 - w[..., None] * c)


def tint(canvas, color, mask, strength=1.0):
    c = hexrgb(color)
    a = np.clip(mask * strength, 0, 1)[..., None]
    canvas[:] = canvas * (1.0 - a) + c * a


def value_noise(w, h, gw, gh, rng):
    g = (rng.random((gh, gw)) * 255).astype(np.uint8)
    im = Image.fromarray(g, "L").resize((w, h), Image.BICUBIC)
    return np.asarray(im, np.float32) / 255.0


def fbm(seed, base=(4, 3), octaves=5, gain=0.55, lac=2.0):
    rng = np.random.default_rng(seed)
    total = np.zeros((H, W), np.float32)
    amp, norm = 1.0, 0.0
    for i in range(octaves):
        gw = max(2, int(round(base[0] * lac ** i)))
        gh = max(2, int(round(base[1] * lac ** i)))
        total += value_noise(W, H, gw, gh, rng) * amp
        norm += amp
        amp *= gain
    n = total / norm
    return (n - n.min()) / (n.max() - n.min() + 1e-6)


# ----------------------------------------------------------------------------- engraving
def process_engraving(variant, target_h, shadow, light, paper_pct=84.0, opacity=0.97,
                      fade_x=0.075, fade_y=0.045, gamma=0.85):
    info = SOURCES[variant]
    LAYERS.mkdir(parents=True, exist_ok=True)
    out = LAYERS / f"{variant}.png"
    im = Image.open(ENG / info["src"]).convert("L").crop(info["crop"])
    w = round(im.width * target_h / im.height)
    im = im.resize((w, target_h), Image.LANCZOS)
    a = np.asarray(im, np.float32) / 255.0
    paper = float(np.percentile(a, paper_pct))
    lo = float(np.percentile(a, 0.5))
    ink = np.clip((paper - a) / max(paper - lo, 1e-6), 0, 1)
    ink = np.clip((ink ** gamma - 0.03) / 0.97, 0, 1)

    alpha = ink.copy()
    h, w = alpha.shape
    fx, fy = max(1, int(w * fade_x)), max(1, int(h * fade_y))
    mx = np.ones(w, np.float32)
    my = np.ones(h, np.float32)
    rx = (np.linspace(0, 1, fx) ** 1.6).astype(np.float32)
    ry = (np.linspace(0, 1, fy) ** 1.5).astype(np.float32)
    mx[:fx], mx[-fx:] = rx, rx[::-1]
    my[:fy], my[-fy:] = ry, ry[::-1]
    alpha *= my[:, None] * mx[None, :] * opacity

    sc, lc = hexrgb(shadow), hexrgb(light)
    t = (ink ** 0.62)[..., None]
    col = sc + (lc - sc) * t
    rgba = np.dstack([col, alpha[..., None]])
    img = Image.fromarray((rgba * 255).clip(0, 255).astype(np.uint8), "RGBA")
    img.save(out)
    return img


def layer_on_canvas(img, target_h=None, x=None, y=None):
    if target_h and img.height != target_h:
        w = round(img.width * target_h / img.height)
        img = img.resize((w, target_h), Image.LANCZOS)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if x is None:
        x = (W - img.width) // 2
    if y is None:
        y = (H - img.height) // 2
    layer.alpha_composite(img, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))
    return layer


def comp_normal(canvas, layer, opacity=1.0):
    arr = np.asarray(layer, np.float32) / 255.0
    a = arr[..., 3:4] * opacity
    canvas[:] = canvas * (1.0 - a) + arr[..., :3] * a


def comp_screen(canvas, layer, strength=1.0):
    arr = np.asarray(layer, np.float32) / 255.0
    src = arr[..., :3] * arr[..., 3:4] * strength
    canvas[:] = 1.0 - (1.0 - canvas) * (1.0 - src)


def ghost_mask(img, target_h, blur_r):
    alpha = img.split()[3].resize((round(img.width * target_h / img.height), target_h), Image.LANCZOS)
    m = Image.new("L", (W, H), 0)
    m.paste(alpha, ((W - alpha.width) // 2, (H - target_h) // 2))
    m = m.filter(ImageFilter.GaussianBlur(blur_r))
    return np.asarray(m, np.float32) / 255.0


# ----------------------------------------------------------------------------- vector overlays (2x supersampled)
def vector_overlay(draw_fn, scale=2, blur=0.0):
    im = Image.new("RGBA", (W * scale, H * scale), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    draw_fn(d, scale)
    im = im.resize((W, H), Image.LANCZOS)
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    return im


def ring_paths(draw, scale, color_hex, opacity, radii, dash=True, ticks=True, width=1.2):
    c = hexrgb(color_hex)
    fill = (int(c[0] * 255), int(c[1] * 255), int(c[2] * 255))
    for i, r in enumerate(radii):
        box = [(CX - r) * scale, (CY - r) * scale, (CX + r) * scale, (CY + r) * scale]
        a = int(255 * opacity * (0.75 + 0.05 * i))
        if dash and i % 2 == 1:
            for start in range(0, 360, 18):
                draw.arc(box, start, start + 9, fill=fill + (a,), width=max(1, int(width * scale * 0.8)))
        else:
            draw.ellipse(box, outline=fill + (a,), width=max(1, int(round(width * scale))))
        if ticks and i % 3 == 1:
            for ang in range(0, 360, 45):
                arad = math.radians(ang)
                x1 = (CX + math.cos(arad) * (r - 6)) * scale
                y1 = (CY + math.sin(arad) * (r - 6)) * scale
                x2 = (CX + math.cos(arad) * (r + 6)) * scale
                y2 = (CY + math.sin(arad) * (r + 6)) * scale
                draw.line([x1, y1, x2, y2], fill=fill + (min(255, int(a * 1.6)),), width=max(1, int(width * scale)))


def rosette(draw, scale, color_hex, opacity, petals=24, ring_r=475, petal_r=150):
    c = hexrgb(color_hex)
    fill = (int(c[0] * 255), int(c[1] * 255), int(c[2] * 255))
    for k in range(petals):
        a = math.radians(k * 360 / petals)
        px = CX + math.cos(a) * ring_r
        py = CY + math.sin(a) * ring_r
        box = [(px - petal_r) * scale, (py - petal_r) * scale, (px + petal_r) * scale, (py + petal_r) * scale]
        draw.ellipse(box, outline=fill + (int(opacity * 255),), width=max(1, int(scale * 0.8)))
    for k in range(petals):
        a = math.radians(k * 360 / petals + 7.5)
        x1, y1 = (CX + math.cos(a) * 350) * scale, (CY + math.sin(a) * 350) * scale
        x2, y2 = (CX + math.cos(a) * 690) * scale, (CY + math.sin(a) * 690) * scale
        draw.line([x1, y1, x2, y2], fill=fill + (int(opacity * 0.7 * 255),), width=max(1, int(scale * 0.7)))


# ----------------------------------------------------------------------------- particles
def particles_layer(parts, glow_scale=4.0, glow_alpha=0.22, glow_blur=3.0, core_blur=0.0,
                    sparkles=()):
    """parts: list of (x, y, radius, color_hex, opacity). Returns RGBA layer."""
    scale = 2
    glow = Image.new("RGBA", (W * scale, H * scale), (0, 0, 0, 0))
    cores = Image.new("RGBA", (W * scale, H * scale), (0, 0, 0, 0))
    dg, dc = ImageDraw.Draw(glow), ImageDraw.Draw(cores)
    for (x, y, r, color, op) in parts:
        c = (hexrgb(color) * 255).astype(int)
        gr = r * glow_scale
        ga = int(255 * op * glow_alpha)
        dg.ellipse([(x - gr) * scale, (y - gr) * scale, (x + gr) * scale, (y + gr) * scale], fill=tuple(c) + (ga,))
        ca = int(255 * op)
        cr = max(0.55, r)
        dc.ellipse([(x - cr) * scale, (y - cr) * scale, (x + cr) * scale, (y + cr) * scale], fill=tuple(c) + (ca,))
    # four-point sparkles
    for (x, y, size, color, op) in sparkles:
        c = (hexrgb(color) * 255).astype(int)
        a = int(255 * op)
        dc.polygon([((x) * scale, (y - size) * scale), ((x + size * 0.16) * scale, (y - size * 0.16) * scale),
                    ((x + size) * scale, y * scale), ((x + size * 0.16) * scale, (y + size * 0.16) * scale),
                    ((x) * scale, (y + size) * scale), ((x - size * 0.16) * scale, (y + size * 0.16) * scale),
                    ((x - size) * scale, y * scale), ((x - size * 0.16) * scale, (y - size * 0.16) * scale)],
                   fill=tuple(c) + (a,))
    glow = glow.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(glow_blur))
    cores = cores.resize((W, H), Image.LANCZOS)
    if core_blur:
        cores = cores.filter(ImageFilter.GaussianBlur(core_blur))
    return glow, cores


def god_rays(canvas, color, origin, spread, beams=16, strength=0.45, falloff=1.0, seed=1):
    rng = np.random.default_rng(seed)
    ox, oy = origin
    fall = math.radians(80)
    ang = np.linspace(-fall, fall, 1400)
    intens = np.zeros_like(ang)
    for _ in range(beams):
        c = rng.uniform(-fall * 0.9, fall * 0.9)
        w = rng.uniform(0.012, 0.05)
        intens += rng.uniform(0.25, 1.0) * np.exp(-((ang - c) / w) ** 2)
    intens = intens / (intens.max() + 1e-9)
    intens = np.convolve(intens, np.ones(5) / 5, mode="same")
    # downward fan
    dx = X - ox
    dy = np.maximum(Y - oy, 1.0)
    tau = np.arctan2(dx, dy)  # 0 straight down
    ray = np.interp(tau, ang, intens, left=0.0, right=0.0)
    dist = np.sqrt(dx * dx + dy * dy)
    radial_fall = np.clip(1.0 - dist / (W * 0.95), 0.0, 1.0) ** falloff
    angular_fall = np.clip(1.0 - np.abs(tau) / fall, 0.0, 1.0) ** 2.0
    mask = ray * radial_fall * angular_fall * strength
    c = hexrgb(color)
    canvas[:] = 1.0 - (1.0 - canvas) * (1.0 - np.clip(mask, 0, 1)[..., None] * c)


def vignette_and_grain(canvas, vig_color: str, strength=0.55, power=1.7, grain=2.8, seed=2026,
                       vig_rx=0.68, vig_ry=0.68):
    dx = (X - CX) / (W * vig_rx)
    dy = (Y - H * 0.5) / (H * vig_ry)
    d = np.sqrt(dx * dx + dy * dy)
    m = (np.clip((d - 0.42) / 0.72, 0, 1) ** power) * strength
    tint(canvas, vig_color, m, 1.0)
    # fine grain
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, (H, W)).astype(np.float32)
    gimg = Image.fromarray(((n - n.min()) / (n.max() - n.min()) * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(0.55))
    g = np.asarray(gimg, np.float32) / 255.0
    g = (g - g.mean()) / (g.std() + 1e-6)
    canvas += (g[..., None] * grain) / 255.0
    # soft mottling
    low = fbm(seed + 3, base=(4, 3), octaves=3, gain=0.5)
    low = (low - low.mean()) / (low.std() + 1e-6)
    canvas += (low[..., None] * (grain * 0.35)) / 255.0
    return np.clip(canvas, 0.0, 1.0)


# ----------------------------------------------------------------------------- scenes
def build_inferno():
    rng = random.Random(1498)
    canvas = vertical_gradient([(0.0, "#060404"), (0.42, "#100908"), (0.75, "#1a0c08"), (1.0, "#070302")])

    # furnace light
    screen_radial(canvas, "#7d2b12", 960, 560, 860, 620, strength=0.62, power=1.7)
    screen_radial(canvas, "#c2471d", 960, 1290, 1250, 640, strength=0.50, power=2.2)
    screen_radial(canvas, "#3f140a", 1560, 250, 560, 420, strength=0.45, power=2.0)
    screen_radial(canvas, "#3a1208", 300, 880, 520, 380, strength=0.35, power=2.0)

    # smoke
    smoke = fbm(11, base=(5, 2), octaves=5, gain=0.56)
    tint(canvas, "#4b1a0e", smoothstep(0.48, 0.86, smoke) * (0.44 + 0.28 * (1 - Y / H)), 1.0)
    soot = fbm(23, base=(3, 2), octaves=4, gain=0.55)
    tint(canvas, "#040202", smoothstep(0.52, 0.9, soot) * 0.55, 1.0)

    # engraving & ghost
    eng = process_engraving("Inferno", 1010, shadow="#7a2c12", light="#ffe7b0", paper_pct=79.5,
                             opacity=0.97, fade_x=0.08, fade_y=0.05, gamma=0.88)
    ghost = ghost_mask(eng, 1780, 110)
    tint(canvas, "#c05a2a", ghost, 0.19)

    # rings
    radii = [420 + i * 35 for i in range(9)]
    rings = vector_overlay(lambda d, s: ring_paths(d, s, "#e0aa60", 0.16, radii, dash=True, ticks=True, width=1.2))
    comp_screen(canvas, rings, 0.95)
    rosette_layer = vector_overlay(lambda d, s: rosette(d, s, "#d99a4e", 0.05, petals=12, ring_r=500, petal_r=170), blur=0.3)
    comp_screen(canvas, rosette_layer, 0.9)

    # particles: embers and bokeh
    parts, bokeh = [], []
    for _ in range(240):
        x = rng.uniform(-20, W + 20)
        y = rng.uniform(40, H + 10)
        # denser in lower 2/3
        if rng.random() < 0.35:
            y = rng.uniform(H * 0.45, H + 10)
        r = rng.choices([0.7, 0.8, 0.9, 1.2, 1.5, 2.1, 2.8, 3.6, 4.6], weights=[0.18, 0.14, 0.12, 0.13, 0.11, 0.10, 0.09, 0.08, 0.05])[0]
        color = rng.choice(["#ffd58f", "#ffb157", "#e86432", "#c9451f", "#ffe3ad"])
        op = rng.uniform(0.28, 0.95) * (0.55 + 0.45 * (y / H))
        parts.append((x, y, r, color, op))
    for _ in range(34):
        x = rng.uniform(60, W - 60)
        y = rng.uniform(120, H - 20)
        r = rng.uniform(5, 15)
        color = rng.choice(["#ff9a4d", "#e86432", "#ffd08a"])
        parts.append((x, y, r, color, rng.uniform(0.035, 0.085)))
    glow, cores = particles_layer(parts, glow_scale=5.0, glow_alpha=0.35, glow_blur=4.0, core_blur=0.25)
    comp_screen(canvas, glow, 0.9)
    comp_screen(canvas, cores, 1.0)

    # engraving: bloom behind, crisp on top
    layer = layer_on_canvas(eng, x=CX - eng.width // 2, y=35)
    bloom_s = layer.filter(ImageFilter.GaussianBlur(9))
    bloom_l = layer.filter(ImageFilter.GaussianBlur(42))
    comp_screen(canvas, bloom_l, 0.50)
    comp_screen(canvas, bloom_s, 0.42)
    comp_normal(canvas, layer, 1.0)

    # extra warm inner glow around artwork border
    screen_radial(canvas, "#ffb45a", 960, 540, 560, 560, strength=0.10, power=2.4)
    canvas = vignette_and_grain(canvas, "#020101", strength=0.62, power=1.7, grain=3.2, seed=101)
    return canvas


def build_purgatorio():
    rng = random.Random(1471)
    canvas = vertical_gradient([(0.0, "#040914"), (0.32, "#0b1626"), (0.68, "#152032"), (1.0, "#241b2a")])

    # dawn below, cool sky above
    screen_radial(canvas, "#d98a66", 960, 1210, 1280, 680, strength=0.55, power=2.0)
    screen_radial(canvas, "#8e5f83", 300, 1080, 760, 480, strength=0.35, power=2.0)
    screen_radial(canvas, "#2b506a", 380, 260, 780, 480, strength=0.42, power=2.0)
    screen_radial(canvas, "#3b3c63", 1580, 760, 620, 480, strength=0.35, power=2.0)

    # mist and clouds
    clouds = fbm(31, base=(5, 2), octaves=5, gain=0.56)
    tint(canvas, "#8ea1c4", smoothstep(0.55, 0.9, clouds) * 0.30, 1.0)
    rose = fbm(47, base=(4, 2), octaves=4, gain=0.55)
    tint(canvas, "#e3a184", smoothstep(0.54, 0.88, rose) * (0.25 + 0.55 * smoothstep(0.4, 1.0, Y / H)), 1.0)
    dark = fbm(59, base=(3, 2), octaves=4, gain=0.55)
    tint(canvas, "#03060d", smoothstep(0.55, 0.9, dark) * 0.35, 1.0)

    # engraving & ghost
    eng = process_engraving("Purgatorio", 1010, shadow="#334b76", light="#f8e5d6", paper_pct=79.5,
                             opacity=0.97, fade_x=0.08, fade_y=0.05, gamma=0.88)
    ghost = ghost_mask(eng, 1760, 110)
    tint(canvas, "#8b9cc4", ghost, 0.18)

    # stars (upper sky)
    star_parts, sparkles = [], []
    for _ in range(230):
        x = rng.uniform(0, W)
        y = rng.uniform(0, H * 0.8)
        r = rng.choices([0.5, 0.6, 0.7, 0.8, 1.0, 1.25, 1.6], weights=[0.2, 0.2, 0.18, 0.15, 0.12, 0.09, 0.06])[0]
        color = rng.choice(["#e4ecff", "#f7e0d2", "#cfd9f5", "#ffe9cf"])
        op = rng.uniform(0.25, 0.9) * (1 - 0.55 * (y / (H * 0.8)))
        star_parts.append((x, y, r, color, op))
    for _ in range(22):
        x = rng.uniform(40, W - 40)
        y = rng.uniform(30, H * 0.55)
        sparkles.append((x, y, rng.uniform(4, 9), "#eef3ff", rng.uniform(0.35, 0.75)))
    sglow, score = particles_layer(star_parts, glow_scale=4.5, glow_alpha=0.3, glow_blur=3.0, core_blur=0.2, sparkles=sparkles)
    comp_screen(canvas, sglow, 0.85)
    comp_screen(canvas, score, 1.0)

    # rings
    radii = [420 + i * 35 for i in range(9)]
    rings = vector_overlay(lambda d, s: ring_paths(d, s, "#e6bfa8", 0.145, radii, dash=True, ticks=True, width=1.2))
    comp_screen(canvas, rings, 0.95)
    rosette_layer = vector_overlay(lambda d, s: rosette(d, s, "#d8a68f", 0.045, petals=12, ring_r=500, petal_r=170), blur=0.3)
    comp_screen(canvas, rosette_layer, 0.9)

    # floating motes around the plate
    motes = []
    for _ in range(70):
        x = rng.gauss(CX, 520)
        y = rng.gauss(CY, 320)
        if not (60 < x < W - 60 and 40 < y < H - 40):
            continue
        r = rng.choices([0.8, 1.0, 1.3, 1.8, 2.4], weights=[0.3, 0.28, 0.22, 0.14, 0.06])[0]
        color = rng.choice(["#f4ebe2", "#efd9cc", "#dfe6ff", "#f6cfb8"])
        motes.append((x, y, r, color, rng.uniform(0.12, 0.45)))
    mglow, mcores = particles_layer(motes, glow_scale=5.0, glow_alpha=0.3, glow_blur=4.0, core_blur=0.3)
    comp_screen(canvas, mglow, 0.8)
    comp_screen(canvas, mcores, 1.0)

    # engraving
    layer = layer_on_canvas(eng, x=CX - eng.width // 2, y=35)
    bloom_s = layer.filter(ImageFilter.GaussianBlur(9))
    bloom_l = layer.filter(ImageFilter.GaussianBlur(44))
    comp_screen(canvas, bloom_l, 0.42)
    comp_screen(canvas, bloom_s, 0.36)
    comp_normal(canvas, layer, 1.0)

    screen_radial(canvas, "#f0c9ad", 960, 540, 580, 580, strength=0.08, power=2.4)
    canvas = vignette_and_grain(canvas, "#03060f", strength=0.58, power=1.7, grain=3.0, seed=202)
    return canvas


def build_paradiso():
    rng = random.Random(1321)
    canvas = vertical_gradient([(0.0, "#050f27"), (0.28, "#102a58"), (0.58, "#3f5c93"), (0.82, "#a9a9c4"), (1.0, "#d9cdb8")])

    # luminous heaven in the centre
    screen_radial(canvas, "#dfe7f7", 960, 520, 980, 760, strength=0.55, power=1.8)
    screen_radial(canvas, "#fff1d1", 960, 560, 760, 650, strength=0.95, power=1.5)
    screen_radial(canvas, "#fffbe9", 960, 540, 470, 470, strength=0.80, power=1.7)
    screen_radial(canvas, "#f0d194", 960, 1220, 1250, 560, strength=0.55, power=2.0)

    # clouds and sapphire depth
    clouds = fbm(71, base=(5, 2), octaves=5, gain=0.56)
    center_w = radial_weight(960, 540, 820, 680, 1.2)
    tint(canvas, "#fff6e2", smoothstep(0.5, 0.9, clouds) * (0.25 + 0.5 * center_w), 1.0)
    depth = fbm(83, base=(4, 2), octaves=4, gain=0.55)
    edge_w = 1.0 - radial_weight(960, 520, 720, 600, 1.0)
    tint(canvas, "#0c224d", smoothstep(0.5, 0.9, depth) * edge_w * 0.5, 1.0)

    # god rays from above
    god_rays(canvas, "#ffe9b8", (960, -180), 0.8, beams=18, strength=0.9, falloff=1.05, seed=7)
    screen_radial(canvas, "#efc57a", 960, 540, 660, 640, strength=0.26, power=2.2)

    # engraving (dark ink) and ghost texture
    eng = process_engraving("Paradiso", 1010, shadow="#0a1734", light="#264273", paper_pct=84.0,
                             opacity=0.99, fade_x=0.08, fade_y=0.05, gamma=0.82)
    ghost = ghost_mask(eng, 1760, 115)
    tint(canvas, "#31518f", ghost, 0.10)

    # celestial rose
    radii = [420 + i * 35 for i in range(9)]
    rose_layer = vector_overlay(
        lambda d, s: (rosette(d, s, "#9a6a1e", 0.16, petals=24, ring_r=478, petal_r=150),
                      ring_paths(d, s, "#9b6c22", 0.24, radii, dash=True, ticks=True, width=1.4)),
        blur=0.25)
    comp_normal(canvas, rose_layer, 1.0)

    # stars in the upper sapphire field
    stars, sparkles = [], []
    center_mask = radial_weight(960, 540, 800, 640, 1.2)
    for _ in range(700):
        x = rng.uniform(0, W)
        y = rng.uniform(0, H)
        # only where the sky is dark enough
        if center_mask[int(y), int(x)] > 0.6:
            continue
        r = rng.choices([0.6, 0.8, 1.0, 1.3, 1.7], weights=[0.3, 0.3, 0.2, 0.14, 0.06])[0]
        color = rng.choice(["#fff3d6", "#dfe9ff", "#f4d488", "#ffffff"])
        stars.append((x, y, r, color, rng.uniform(0.3, 0.9)))
        if len(stars) >= 170:
            break
    for _ in range(200):
        x = rng.uniform(30, W - 30); y = rng.uniform(20, H - 20)
        if center_mask[int(y), int(x)] > 0.55:
            continue
        sparkles.append((x, y, rng.uniform(4, 8), "#fff3d6", rng.uniform(0.35, 0.7)))
        if len(sparkles) >= 18:
            break
    sglow, score = particles_layer(stars, glow_scale=4.5, glow_alpha=0.3, glow_blur=3.0, core_blur=0.2, sparkles=sparkles)
    comp_screen(canvas, sglow, 0.85)
    comp_screen(canvas, score, 1.0)

    # golden dust suspended in the light
    dust = []
    for _ in range(150):
        x = rng.gauss(CX, 520)
        y = rng.gauss(CY, 340)
        if not (40 < x < W - 40 and 30 < y < H - 30):
            continue
        r = rng.choices([0.8, 1.0, 1.4, 1.8, 2.5, 3.2], weights=[0.22, 0.22, 0.2, 0.16, 0.12, 0.08])[0]
        color = rng.choice(["#a87b2f", "#c79a4a", "#e6bf72", "#8f6a2a"])
        dust.append((x, y, r, color, rng.uniform(0.35, 0.8)))
    dglow, dcores = particles_layer(dust, glow_scale=4.0, glow_alpha=0.2, glow_blur=3.5, core_blur=0.25)
    # darken/warm around dust with normal blend, plus soft light bloom
    comp_normal(canvas, dcores, 0.95)
    comp_screen(canvas, dglow, 0.4)

    # engraving with soft sapphire shadow + crisp ink
    layer = layer_on_canvas(eng, x=CX - eng.width // 2, y=35)
    shadow = layer.filter(ImageFilter.GaussianBlur(10))
    a = np.asarray(shadow, np.float32) / 255.0
    am = a[..., 3:4] * 0.15
    canvas[:] = canvas * (1.0 - am) + np.array([0.03, 0.08, 0.19], np.float32) * am
    # faint back-halo so the dark lines read cleanly
    halo = layer.filter(ImageFilter.GaussianBlur(30))
    comp_screen(canvas, halo, 0.07)
    comp_normal(canvas, layer, 1.0)

    # final vignette to deep sapphire
    dx = (X - CX) / (W * 0.66)
    dy = (Y - H * 0.5) / (H * 0.68)
    d = np.sqrt(dx * dx + dy * dy)
    m = np.clip((d - 0.40) / 0.74, 0, 1) ** 1.65 * 0.82
    tint(canvas, "#05122e", m, 1.0)
    canvas = vignette_and_grain(canvas, "#04102a", strength=0.22, power=2.0, grain=2.8, seed=303)
    return canvas


def save(canvas, name):
    img = Image.fromarray((np.clip(canvas, 0, 1) * 255).astype(np.uint8), "RGB")
    out = OUT / f"Divina{name}.png"
    img.save(out, optimize=True)
    img.resize((W // 2, H // 2), Image.LANCZOS).save(OUT / f"Divina{name}-preview.png", optimize=True)
    print("built", out.name)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in (("Inferno", build_inferno), ("Purgatorio", build_purgatorio), ("Paradiso", build_paradiso)):
        save(fn(), name)


if __name__ == "__main__":
    main()
