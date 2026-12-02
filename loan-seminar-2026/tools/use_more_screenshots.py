# 「注意：止まるのは返済額だけ」「ギャップで繰り上げ返済すると」の表を
# 住宅ローンシミュレーター本番サイトのスクショ（tools/shot_loan_calc2.js で撮影）に差し替える
# usage: python3 use_more_screenshots.py loan|vol2 in.pptx out.pptx
import sys, os
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
mode, src, out = sys.argv[1:4]
prs = Presentation(src)
ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
TNAME = 'Google Shape;257;p15' if mode == 'loan' else 'テキスト ボックス 8'
KEEP = (lambda sh: sh.name.startswith('Google Shape')) if mode == 'loan' else \
       (lambda sh: sh.name in ('テキスト ボックス 8', '直線コネクタ 6', 'Rectangle 2'))
FONT = 'Meiryo'; RED = 'C0392B'; GRAY = '595959'
SRC = '~住宅ローンシミュレーター（loan-calc.lifeplanadvisor.or.jp）の計算画面。3,500万円・35年・元利均等・ボーナスなし'
L, W = 500000, 8144000

def font(run, size, bold=False, color='333333'):
    f = run.font; f.size = Pt(size); f.name = FONT; f.bold = bold; f.color.rgb = RGBColor.from_string(color)
    rPr = run._r.get_or_add_rPr(); ea = rPr.find(A + 'ea')
    if ea is None: ea = rPr.makeelement(A + 'ea', {}); rPr.append(ea)
    ea.set('typeface', FONT)

def text(s, x, y, w, h, lines, size, align=PP_ALIGN.CENTER):
    tb = s.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True
    for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'): setattr(tf, m, 0)
    for k, ln in enumerate(lines):
        bold = ln.startswith('**'); ln = ln[2:] if bold else ln
        red = ln.startswith('!'); ln = ln[1:] if red else ln
        gray = ln.startswith('~'); ln = ln[1:] if gray else ln
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph(); p.alignment = align
        r = p.add_run(); r.text = ln
        font(r, size, bold or red, RED if red else (GRAY if gray else '333333')); p.space_after = Pt(size * 0.25)

def frame(s, x, y, w, h):
    f = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, int(x), int(y), int(w), int(h))
    f.fill.background(); f.line.color.rgb = RGBColor.from_string(RED); f.line.width = Pt(2.5); f.shadow.inherit = False

def slide(title):
    s = next(s for s in prs.slides for sh in s.shapes
             if sh.name == TNAME and sh.has_text_frame and sh.text_frame.text.strip() == title)
    assert any(sh.has_table for sh in s.shapes), title
    for sh in list(s.shapes):
        if not sh.is_placeholder and not KEEP(sh): sh._element.getparent().remove(sh._element)
    return s

def pic(s, name, x, y, w, px_w, px_h):
    h = int(w * px_h / px_w)
    p = s.shapes.add_picture(os.path.join(ASSET, name), int(x), int(y), int(w), h)
    p.line.color.rgb = RGBColor(0xBF, 0xBF, 0xBF); p.line.width = Pt(0.75)
    return h, w / px_w

# ---------- 注意：止まるのは「返済額」だけ ----------
s = slide('注意：止まるのは「返済額」だけ')
text(s, L, 1370000, W, 400000, ['**返済額は変わらなくても、中身（利息と元金）は変わっている'], 16)
Y = 1900000; IW = 3500000
ih, sc = pic(s, 'loan-calc_注意_返済額の中身.png', L, Y, IW, 770, 768)
frame(s, L + 340 * sc, Y + 118 * sc, 252 * sc, 300 * sc)   # 1〜5年目の利息・元金
tx = L + IW + 200000
text(s, tx, Y, L + W - tx, ih,
     ['**プランB＝変動金利（5年・125%ルール）', '',
      '1〜5年目の返済額は105,289円のまま', '',
      'でも中身は変わっている',
      '　利息　　40,541円 → 67,130円',
      '　元金　　64,748円 → 38,159円', '',
      '6年目の見直しで131,611円', '（125%の上限で頭打ち）', '',
      '!→ だからギャップは「使わずに貯める」',
      '!→ ルールのある銀行を選ぶことが前提'], 14, PP_ALIGN.LEFT)
text(s, L, Y + ih + 120000, W, 220000, [SRC], 10)

# ---------- ギャップで繰り上げ返済すると ----------
s = slide('ギャップで繰り上げ返済すると')
text(s, L, 1370000, W, 560000,
     ['**3,500万円・35年。変動金利が3.5%まで上がる厳しめのケース',
      'プランA＝何もしない　／　プランB＝5年目にギャップ176万円を繰り上げ返済（返済額軽減型）'], 14)
Y = 2000000; IW = 7600000; X = L + (W - IW) // 2
ih, sc = pic(s, 'loan-calc_ギャップで繰り上げ返済.png', X, Y, IW, 2072, 868)
frame(s, X + 1150 * sc, Y + 748 * sc, 182 * sc, 118 * sc)  # 11〜12年目のプランB返済額
y2 = Y + ih + 80000
text(s, L, y2, W, 330000, ['!11年目以降 144,323円 → 135,207円（3.0%で計画した134,698円とほぼ同じ）'], 15)
text(s, L, y2 + 360000, W, 220000, ['~住宅ローンシミュレーター（loan-calc.lifeplanadvisor.or.jp）の計算画面。3,500万円・35年・元利均等・5年／125%ルールあり'], 10)
prs.save(out); print('ok bottom', (y2 + 580000) / 1e6)
