"""產生 APP 圖示與啟動畫面原圖（resources/），再由 @capacitor/assets 轉成各尺寸。
用法：python tools/make_icon.py <NotoSerifTC[wght].ttf>"""
import sys, math, random, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

out = pathlib.Path(__file__).resolve().parents[1] / "resources"
tmp = out / "_noto900.ttf"
instancer.instantiateVariableFont(TTFont(sys.argv[1]), {"wght": 900}).save(tmp)
PAPER, INK, BG = (250, 247, 239), (29, 27, 22), (233, 228, 216)

def enso(size, scale):
    """水墨圓相（一筆畫的圓）＋「蓮」字（純黑白），透明底。"""
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c, r = size / 2, size * 0.36 * scale
    random.seed(7)
    for i in range(900):
        t = i / 900
        a = math.radians(-60 + t * 320)
        w = size * 0.055 * scale * (0.35 + 0.9 * math.sin(math.pi * min(1, t * 1.15)) ** 0.6)
        x, y = c + r * math.cos(a), c + r * math.sin(a)
        alpha = int(235 * (1 - 0.45 * t))
        for _ in range(2):
            jx, jy = random.gauss(0, w * .08), random.gauss(0, w * .08)
            d.ellipse([x - w / 2 + jx, y - w / 2 + jy, x + w / 2 + jx, y + w / 2 + jy], fill=INK + (alpha,))
    im = im.filter(ImageFilter.GaussianBlur(size * 0.002))
    f = ImageFont.truetype(str(tmp), int(size * 0.40 * scale))
    d = ImageDraw.Draw(im)
    d.text((c, c + size * 0.01 * scale), "蓮", font=f, fill=INK + (255,), anchor="mm")
    return im

S = 1024
icon = Image.new("RGBA", (S, S), PAPER + (255,)); icon.alpha_composite(enso(S, 1.0))
icon.convert("RGB").save(out / "icon-only.png")
Image.new("RGB", (S, S), PAPER).save(out / "icon-background.png")
enso(S, 0.62).save(out / "icon-foreground.png")
for name in ("splash.png", "splash-dark.png"):
    sp = Image.new("RGBA", (2732, 2732), BG + (255,)); m = enso(900, 1.0)
    sp.alpha_composite(m, ((2732 - 900) // 2, (2732 - 900) // 2 - 120))
    d = ImageDraw.Draw(sp); f = ImageFont.truetype(str(tmp), 110)
    d.text((1366, 1366 + 420), "法華經每日小語", font=f, fill=INK, anchor="mm")
    sp.convert("RGB").save(out / name)
tmp.unlink()
