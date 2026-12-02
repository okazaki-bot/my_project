# 「ギャップ」とは何か の比較表を、住宅ローンシミュレーター（loan-calc.lifeplanadvisor.or.jp）の
# 年次比較表スクショ（assets/loan-calc_ギャップ比較表.png、tools/shot_loan_calc.js で撮影）に差し替える
# usage: python3 use_gap_screenshot.py loan|vol2 in.pptx out.pptx
import sys, os
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
mode, src, out = sys.argv[1:4]
prs = Presentation(src)
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'loan-calc_ギャップ比較表.png')
TNAME = 'Google Shape;257;p15' if mode == 'loan' else 'テキスト ボックス 8'
FONT = 'Meiryo'; RED = 'C0392B'; GRAY = '595959'

def font(run, size, bold=False, color='333333'):
    f = run.font; f.size = Pt(size); f.name = FONT; f.bold = bold; f.color.rgb = RGBColor.from_string(color)
    rPr = run._r.get_or_add_rPr(); ea = rPr.find(A + 'ea')
    if ea is None: ea = rPr.makeelement(A + 'ea', {}); rPr.append(ea)
    ea.set('typeface', FONT)

def text(s, x, y, w, h, lines, size):
    tb = s.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True
    for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'): setattr(tf, m, 0)
    for k, ln in enumerate(lines):
        bold = ln.startswith('**'); ln = ln[2:] if bold else ln
        red = ln.startswith('!'); ln = ln[1:] if red else ln
        gray = ln.startswith('~'); ln = ln[1:] if gray else ln
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph(); p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = ln
        font(r, size, bold or red, RED if red else (GRAY if gray else '333333')); p.space_after = Pt(size * 0.2)

s = next(s for s in prs.slides for sh in s.shapes
         if sh.name == TNAME and sh.has_text_frame and sh.text_frame.text.strip() == '「ギャップ」とは何か')
tbl = next(sh for sh in s.shapes if sh.has_table)
assert '3.0%で計画した' in tbl.table.cell(0, 2).text
for sh in list(s.shapes):   # 表と本文テキストを外して作り直す（タイトル・線・フッターは残す）
    if sh.has_table or (sh.has_text_frame and not sh.is_placeholder and sh.name != TNAME
                        and any(k in sh.text_frame.text for k in ('固定は「先に」', '変動が追いつくまで', 'loan-calc'))):
        sh._element.getparent().remove(sh._element)

L, W = 500000, 8144000
text(s, L, 1370000, W, 600000,
     ['**プランA＝3.0%で計画　／　プランB＝実際に変動金利で借りた場合（5年・125%ルール）',
      '右端の「月額差（B−A）」が、毎月たまる「ギャップ」'], 14)
iw = 7700000; ih = int(iw * 768 / 2072)
pic = s.shapes.add_picture(IMG, L + (W - iw) // 2, 2020000, iw, ih)
pic.line.color.rgb = RGBColor(0xBF, 0xBF, 0xBF); pic.line.width = Pt(0.75)
# 1〜5年目の月額差（ギャップ）を赤枠で強調（画像上の位置：x 1896〜2068px, y 120〜416px）
from pptx.enum.shapes import MSO_SHAPE
sc = iw / 2072; px0 = L + (W - iw) // 2
hl = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, int(px0 + 1896 * sc), int(2020000 + 120 * sc), int(172 * sc), int(296 * sc))
hl.fill.background(); hl.line.color.rgb = RGBColor.from_string(RED); hl.line.width = Pt(2.5); hl.shadow.inherit = False
y = 2020000 + ih + 90000
text(s, L, y, W, 560000,
     ['!1〜5年目は毎月29,409円 → 5年で約176万円のギャップ',
      '**金利が上がっても、5年ルールで返済額は105,289円のまま'], 16)
text(s, L, y + 600000, W, 220000,
     ['~住宅ローンシミュレーター（loan-calc.lifeplanadvisor.or.jp）の計算画面。3,500万円・35年・元利均等・ボーナスなし'], 10)
prs.save(out); print('replaced; bottom', (y + 820000) / 1e6)
