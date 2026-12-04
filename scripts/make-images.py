#!/usr/bin/env python3
"""Draws the site's images that the app can't capture: the app icon and favicons, and the Open Graph cards in
English, French and Spanish. The logo itself is drawn once, by ../lautrenuit-ios/Scripts/make-app-icon.swift: this
script takes its PNGs (the light app icon, and the bare mark in paper for the cards) and renders the rest with Chrome.
The row of app screens comes from the simulator instead: scripts/capture-screens.sh.

    python3 scripts/make-images.py            # everything
    python3 scripts/make-images.py og         # or: icons

Needs Google Chrome, and ../lautrenuit-ios (or IOS_REPO).
"""

import os
import struct
import subprocess
import sys
import tempfile

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(SITE, "assets")
IOS = os.environ.get("IOS_REPO", os.path.join(SITE, "..", "lautrenuit-ios"))
APP_ICON = os.path.join(IOS, "LautreNuit/Resources/Assets.xcassets/AppIcon.appiconset/AppIcon.png")
MARK = os.path.join(IOS, "Branding/logo-paper.png")
FONT = os.path.join(ASSETS, "fonts/headland-one-latin.woff2")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

INK = "#0a0a0b"
PAPER = "#f4eee4"
MUTED = "#9a9aa6"


def page(body, css=""):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
      @font-face {{ font-family: "Headland One"; src: url("file://{FONT}") format("woff2"); }}
      * {{ margin: 0; box-sizing: border-box; }}
      html, body {{ background: transparent; }}
      {css}</style></head><body>{body}</body></html>"""


def render(html, out_png, width, height, scale=1):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(html)
        src = f.name
    try:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000",
                        "--allow-file-access-from-files", f"--force-device-scale-factor={scale}", f"--window-size={width},{height}",
                        "--virtual-time-budget=4000", f"--screenshot={out_png}", f"file://{src}"],
                       check=True, capture_output=True)
    finally:
        os.unlink(src)


def ico(pngs, out):
    """An .ico holding PNG images, which every current browser reads."""
    data = [open(p, "rb").read() for p, _ in pngs]
    header = struct.pack("<HHH", 0, 1, len(pngs))
    offset = 6 + 16 * len(pngs)
    entries = b""
    for (p, size), blob in zip(pngs, data):
        entries += struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32, len(blob), offset)
        offset += len(blob)
    with open(out, "wb") as f:
        f.write(header + entries + b"".join(data))


def make_icons():
    tmp = tempfile.mkdtemp()
    square = lambda size, radius: page(
        f'<img src="file://{APP_ICON}" style="display:block;width:{size}px;height:{size}px;border-radius:{radius}%">',
        f"html, body {{ width: {size}px; height: {size}px; }}")
    # The app icon as iOS rounds it; square where the platform rounds it itself; the favicons a little rounder.
    targets = [("icon.png", 512, 22.37), ("icon-1024.png", 1024, 0), ("apple-touch-icon.png", 180, 0),
               ("android-chrome-512x512.png", 512, 22.37), ("android-chrome-192x192.png", 192, 22.37),
               ("favicon-32x32.png", 32, 24), ("favicon-16x16.png", 16, 24)]
    for name, size, radius in targets:
        png = os.path.join(tmp, name)
        render(square(size, radius), png, size, size)
        os.replace(png, os.path.join(ASSETS, name))
        print("icon", name)
    ico([(os.path.join(ASSETS, "favicon-16x16.png"), 16), (os.path.join(ASSETS, "favicon-32x32.png"), 32)],
        os.path.join(SITE, "favicon.ico"))


OG = {
    "en": ("Catch your dreams <em>before they fade.</em>", "A dream journal for iPhone: a dictation in the dark, and back to sleep. Free, no account, no ads."),
    "fr": ("Garde tes rêves <em>avant qu’ils s’effacent.</em>", "Un journal de rêves pour iPhone&nbsp;: une dictée dans le noir, et tu te rendors. Gratuite, sans compte, sans pub."),
    "es": ("Guarda tus sueños <em>antes de que se borren.</em>", "Un diario de sueños para iPhone: un dictado a oscuras, y a dormir. Gratis, sin cuenta, sin anuncios."),
}


def make_og():
    for lang, (title, line) in OG.items():
        html = page(
            f'<div class="halo"></div><img class="mark" src="file://{MARK}"><div class="txt">'
            f'<p class="brand"><img src="file://{APP_ICON}">L’autre nuit</p><h1>{title}</h1><p class="line">{line}</p></div>',
            f"""html, body {{ width: 1200px; height: 630px; overflow: hidden; background: {INK}; color: #fff; }}
            body {{ font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; }}
            .halo {{ position: absolute; right: -120px; top: -60px; width: 760px; height: 760px; filter: blur(70px);
                     background: radial-gradient(closest-side at 35% 35%, rgb(84 64 190 / 0.8), transparent),
                                 radial-gradient(closest-side at 70% 55%, rgb(155 107 220 / 0.55), transparent),
                                 radial-gradient(closest-side at 45% 78%, rgb(185 166 255 / 0.35), transparent); }}
            .mark {{ position: absolute; right: 20px; top: 40px; width: 560px; height: 560px; }}
            .txt {{ position: absolute; left: 80px; top: 86px; width: 600px; }}
            .brand {{ display: flex; align-items: center; gap: 16px; font-size: 28px; color: {MUTED}; letter-spacing: 0.02em; }}
            .brand img {{ width: 56px; height: 56px; border-radius: 13px; }}
            h1 {{ margin-top: 56px; font-family: "Headland One", Georgia, serif; font-size: 58px; font-weight: 400; line-height: 1.16; text-wrap: balance; }}
            h1 em {{ font-style: normal; color: #b9a6ff; }}
            .line {{ margin-top: 30px; font-size: 25px; line-height: 1.45; color: {MUTED}; width: 540px; text-wrap: balance; }}""")
        render(html, os.path.join(ASSETS, f"og-{lang}.png"), 1200, 630)
        print("og", lang)


if __name__ == "__main__":
    jobs = sys.argv[1:] or ["icons", "og"]
    for job in jobs:
        {"icons": make_icons, "og": make_og}[job]()
