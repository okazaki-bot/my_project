# 日経「日銀の2%物価目標、『到達より安定』に重心 政府との足並みに苦慮」をもとに
# 「ライフプランは変動3.0%でよい理由」スライドを1枚挿入する（住宅ローンセミナー／集合研修vol.1 共通）
# usage: python3 add_boj_slide.py loan|vol1 in.pptx out.pptx
import sys, copy
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
mode, src, out = sys.argv[1:4]
prs = Presentation(src)
FONT = 'Meiryo'; ORANGE = 'E07B4C'; BLUE = '4A7FB5'; RED = 'C0392B'; GRAY = '595959'
TITLE = '日銀は「2%で安定」を目指す'

if mode == 'loan':
    BASE = '変動金利の「天井」は2%台後半'; TNAME = 'Google Shape;257;p15'
    DROP = lambda sh: sh.name.startswith(('TextBox', 'Table'))
    L, R, Y0, YMAX = 500000, 8644000, 1400000, 5800000
    CONC = ['!物価2%で「安定」なら、利上げにも「到達点」がある',
            '!→ 変動金利の天井は2%台後半。ライフプランの3.0%には余裕がある']
else:
    BASE = '変動金利に置き換えると'; TNAME = 'テキスト ボックス 8'
    DROP = lambda sh: sh.name.startswith(('TextBox', 'Table'))
    L, R, Y0, YMAX = 581965, 8487629, 1400000, 6150000
    CONC = ['!物価2%で「安定」なら、利上げにも「到達点」がある',
            '!→ お客様のライフプランは変動3.0%で組めば余裕がある']

def rgb(h): return RGBColor.from_string(h)
def font(run, size, bold=False, color='333333'):
    f = run.font; f.size = Pt(size); f.name = FONT; f.bold = bold; f.color.rgb = rgb(color)
    rPr = run._r.get_or_add_rPr(); ea = rPr.find(A + 'ea')
    if ea is None: ea = rPr.makeelement(A + 'ea', {}); rPr.append(ea)
    ea.set('typeface', FONT)

def lines_into(tf, lines, size, align=PP_ALIGN.LEFT, color='333333'):
    for k, ln in enumerate(lines):
        bold = ln.startswith('**'); ln = ln[2:] if bold else ln
        red = ln.startswith('!'); ln = ln[1:] if red else ln
        gray = ln.startswith('~'); ln = ln[1:] if gray else ln
        sz = size
        if ln.startswith('_'): ln = ln[1:]; sz = size - 4
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph(); p.alignment = align
        r = p.add_run(); r.text = ln
        font(r, sz, bold or red, RED if red else (GRAY if gray else color))
        p.space_after = Pt(size * 0.2)

def text(s, x, y, w, h, lines, size=16, align=PP_ALIGN.LEFT):
    tb = s.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True
    for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'): setattr(tf, m, 0)
    lines_into(tf, lines, size, align); return tb

def box(s, x, y, w, h, lines, fill, line=None, size=16, align=PP_ALIGN.CENTER, fc='333333', shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    b = s.shapes.add_shape(shape, x, y, w, h)
    b.fill.solid(); b.fill.fore_color.rgb = rgb(fill); b.shadow.inherit = False
    if line: b.line.color.rgb = rgb(line); b.line.width = Pt(1.5)
    else: b.line.fill.background()
    tf = b.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = 80000
    lines_into(tf, lines, size, align, fc); return b

# ---- 挿入位置（BASEの直後）と枠のコピー ----
idx, base = next((i, s) for i, s in enumerate(prs.slides)
                 for sh in s.shapes if sh.name == TNAME and sh.text_frame.text.strip() == BASE)
keep = [copy.deepcopy(sh._element) for sh in base.shapes if not DROP(sh)]
s = prs.slides.add_slide(base.slide_layout)
for ph in list(s.placeholders): ph._element.getparent().remove(ph._element)
for el in keep: s.shapes._spTree.append(el)
for sh in s.shapes:
    if sh.name == TNAME:
        p = sh.text_frame.paragraphs[0]; p.runs[0].text = TITLE
        for r in p.runs[1:]: r._r.getparent().remove(r._r)
W = R - L
# 記事の見出し
box(s, L, Y0, W, 640000, ['_日本経済新聞（2026年11月）',
    '**日銀の2%物価目標、「到達より安定」に重心　政府との足並みに苦慮'], 'F2F2F2', line='BFBFBF', size=15, fc='333333')
# 記事のポイント
text(s, L + 60000, Y0 + 760000, W - 120000, 1300000,
     ['① 日銀は10月30日、物価は「2%に到達」と判断（2013年の目標導入から13年余り）',
      '② これからの重心は「到達」より「安定」。2%を超えて上がりすぎないよう利上げを続ける',
      '③ ただし政府は積極財政。急な利上げとは足並みがそろいにくい'], 14)
# 図：物価2% ＋ 実質の中立金利 ＝ 政策金利の到達点 → 変動金利
yb = Y0 + 2050000; bh = 760000
bw = int((W - 3 * 330000) / 4)
xs = [L + k * (bw + 330000) for k in range(4)]
box(s, xs[0], yb, bw, bh, ['**物価目標', '2%'], 'FCEFE8', line=ORANGE, size=15)
box(s, xs[1], yb, bw, bh, ['**実質の中立金利', '_日銀推計 −1〜+0.5%'], 'FCEFE8', line=ORANGE, size=14)
box(s, xs[2], yb, bw, bh, ['**政策金利の到達点', '1〜2.5%'], 'E8F0F8', line=BLUE, size=14)
box(s, xs[3], yb, bw, bh, ['**変動金利の天井', '2%台後半'], 'E8F0F8', line=BLUE, size=14)
for k, op in enumerate(['＋', '＝', '→']):
    text(s, xs[k] + bw, yb + 170000, 330000, 400000, ['**' + op], 22, PP_ALIGN.CENTER)
text(s, L, yb + bh + 50000, W, 260000,
     ['~政策金利の到達点は日銀の中立金利推計（名目1〜2.5%）、変動金利は政策金利＋0.1〜0.2%（岡崎試算）'], 10, PP_ALIGN.CENTER)
# 結論
box(s, L + 150000, yb + bh + 380000, W - 300000, min(800000, YMAX - (yb + bh + 380000)),
    CONC, 'FFFFFF', line=RED, size=16)
s.notes_slide.notes_text_frame.text = (
    '出典：日本経済新聞「日銀の2%物価目標、『到達より安定』に重心　政府との足並みに苦慮」'
    '（https://www.nikkei.com/article/DGXZQOUB15BQ10V11C26A0000000/ 【要確認：掲載日】）。'
    '日銀は10月30日の決定会合で基調的な物価上昇率が2%に到達したと判断し、政策金利1.25%は据え置き。'
    '今後は2%を「安定」させることに重心を移し、上振れを抑えるために利上げを続ける。一方、政府は積極財政を進めており、'
    'デフレ脱却宣言や急な利上げには慎重で、日銀は足並みをそろえるのに苦慮している。'
    '→ ライフプランで3.0%でよい理由：物価2%で安定させるのが目標なら、政策金利は「物価2%＋実質の中立金利」の水準で止まる。'
    '日銀の推計では名目の中立金利は1〜2.5%。変動金利は政策金利＋0.1〜0.2%なので天井は2%台後半。'
    '政府との関係からも、中立金利を大きく超える急な引き締めは考えにくい。だから3.0%なら上振れの余裕がある（岡崎見解）。')
# ---- 並べ替え ----
lst = prs.slides._sldIdLst; e = list(lst)[-1]; lst.remove(e); lst.insert(idx + 1, e)
prs.save(out); print('inserted at', idx + 2, 'total', len(prs.slides))
