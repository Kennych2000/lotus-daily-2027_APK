"""把網頁與 data.json 用到的字，從完整字型裁出小型 woff2，讓 APP 離線也顯示同樣字體。
用法：python tools/subset_fonts.py <NotoSerifTC[wght].ttf> <LXGWWenKaiTC-Regular.ttf>
（字型取自 github.com/google/fonts，OFL 授權）"""
import sys, pathlib
from fontTools import subset
from fontTools.varLib import instancer
from fontTools.ttLib import TTFont

root = pathlib.Path(__file__).resolve().parents[1] / "site"  # 先把網站 repo 取到 site/
out = pathlib.Path(__file__).resolve().parents[1] / "fonts"
text = (root / "index.html").read_text("utf-8") + (root / "data.json").read_text("utf-8")
# 農曆、干支、生肖、節氣等由程式產生的字
text += "〇零一二三四五六七八九十廿卅初正冬臘閏年月日星期天甲乙丙丁戊己庚辛壬癸子丑寅卯辰巳午未申酉戌亥鼠牛虎兔龍蛇馬羊猴雞狗豬"
text += "".join(chr(c) for c in range(0x20, 0x7f)) + "，。、；：「」『』！？（）《》〈〉—…·"
chars = sorted(set(text))

def make(src, dst, weight=None):
    f = TTFont(src)
    if weight is not None:
        f = instancer.instantiateVariableFont(f, {"wght": weight})
    opt = subset.Options(); opt.flavor = "woff2"; opt.layout_features = ["*"]; opt.desubroutinize = True
    s = subset.Subsetter(opt); s.populate(text="".join(chars)); s.subset(f)
    f.flavor = "woff2"; f.save(out / dst)
    print(dst, (out / dst).stat().st_size // 1024, "KB")

noto, wenkai = sys.argv[1], sys.argv[2]
for w in (400, 600, 900):
    make(noto, f"NotoSerifTC-{w}.woff2", w)
make(wenkai, "LXGWWenKaiTC-Regular.woff2")
