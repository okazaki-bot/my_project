# 「なぜ固定金利が先に上がるのか」解説スライド3枚を、スライド21（固定は上がった、変動は追いかけている）の後ろに挿入
# usage: python3 add_why_fixed.py in.pptx out.pptx
import sys, copy
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_LINE
from pptx.dml.color import RGBColor
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
src, out = sys.argv[1:3]
prs = Presentation(src)
FONT = 'Meiryo'; LEFT = 500000; RIGHT = 8644000; TOP = 1300000
ORANGE = 'E07B4C'; BLUE = '4A7FB5'; RED = 'C0392B'; GRAY = '595959'; LIGHT = 'F2F2F2'
AFTER = 21
base = prs.slides[AFTER - 1]
assert base.shapes[3].text_frame.text.startswith('固定は上がった'), 'slide 21 moved?'
KEEP = [copy.deepcopy(sh._element) for sh in base.shapes
        if sh.name not in ('TextBox 261', 'Table 262', 'TextBox 263')]

def rgb(h): return RGBColor.from_string(h)

def font(run, size, bold=False, color='333333'):
    f = run.font; f.size = Pt(size); f.name = FONT; f.bold = bold; f.color.rgb = rgb(color)
    rPr = run._r.get_or_add_rPr(); ea = rPr.find(A + 'ea')
    if ea is None: ea = rPr.makeelement(A + 'ea', {}); rPr.append(ea)
    ea.set('typeface', FONT)

def new_slide(title):
    s = prs.slides.add_slide(base.slide_layout)
    for ph in list(s.placeholders): ph._element.getparent().remove(ph._element)
    for el in KEEP: s.shapes._spTree.append(copy.deepcopy(el))
    for sh in s.shapes:
        if sh.name == 'Google Shape;257;p15':
            p = sh.text_frame.paragraphs[0]; p.runs[0].text = title
            for r in p.runs[1:]: r._r.getparent().remove(r._r)
            p.runs[0].font.size = Pt(32 if len(title) <= 16 else 28 if len(title) <= 19 else 24)
    return s

def text(s, x, y, w, h, lines, size=16, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, color='333333'):
    tb = s.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True
    tf.vertical_anchor = anchor
    for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'): setattr(tf, m, 0)
    for k, ln in enumerate(lines):
        bold = ln.startswith('**'); ln = ln[2:] if bold else ln
        red = ln.startswith('!'); ln = ln[1:] if red else ln
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph(); p.alignment = align
        r = p.add_run(); r.text = ln
        font(r, size, bold or red, RED if red else color)
        p.space_after = Pt(size * 0.2)
    return tb

def box(s, x, y, w, h, lines, fill, fc='FFFFFF', size=16, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    b = s.shapes.add_shape(shape, x, y, w, h)
    b.fill.solid(); b.fill.fore_color.rgb = rgb(fill)
    if line: b.line.color.rgb = rgb(line); b.line.width = Pt(1.5)
    else: b.line.fill.background()
    b.shadow.inherit = False
    tf = b.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for m in ('margin_left', 'margin_right'): setattr(tf, m, 50000)
    for k, ln in enumerate(lines):
        bold = ln.startswith('**'); ln = ln[2:] if bold else ln
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph(); p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = ln; font(r, size if bold else size - 3, bold, fc)
    return b

def arrow(s, x, y, w, h, color, shape=MSO_SHAPE.RIGHT_ARROW):
    a = s.shapes.add_shape(shape, x, y, w, h)
    a.fill.solid(); a.fill.fore_color.rgb = rgb(color); a.line.fill.background(); a.shadow.inherit = False
    return a

def poly(s, pts, color, width=3.5, dash=None):
    fb = s.shapes.build_freeform(pts[0][0], pts[0][1], scale=1.0)
    fb.add_line_segments(pts[1:], close=False)
    sh = fb.convert_to_shape(); sh.fill.background(); sh.shadow.inherit = False
    sh.line.color.rgb = rgb(color); sh.line.width = Pt(width)
    if dash: sh.line.dash_style = dash
    return sh

NEW = []
# ---------- A: 仕組み（予想で動く／決定で動く） ----------
s = new_slide('なぜ固定金利が先に上がるのか')
text(s, LEFT, TOP + 80000, RIGHT - LEFT, 450000, ['固定金利と変動金利は「連動しているもの」が違う'], 20, PP_ALIGN.CENTER)
BW, GAP = 1950000, 400000
xs = [1800000 + k * (BW + GAP) for k in range(3)]
rows = [(1950000, '固定金利', ORANGE, 'FCEFE8',
         [['**市場の「予想」', '将来の利上げ・物価'], ['**長期金利', '（10年国債）'], ['**固定金利', '（フラット35など）']],
         '将来の利上げを「先取り」して、今すぐ上がる'),
        (3600000, '変動金利', BLUE, 'E8F0F8',
         [['**日銀の「決定」', '政策金利'], ['**短期プライムレート', '（銀行の基準金利）'], ['**変動金利', '（毎年の見直し）']],
         '日銀が実際に上げてから、「後追い」で上がる')]
for y, label, col, pale, steps, cap in rows:
    box(s, LEFT, y, 1150000, 850000, ['**' + label], col, size=18)
    for k, (x, st) in enumerate(zip(xs, steps)):
        box(s, x, y, BW, 850000, st, pale, fc='333333', size=15 if st[0].startswith('**短期') else 17, line=col)
        if k < 2: arrow(s, x + BW + 70000, y + 300000, GAP - 140000, 250000, col)
    text(s, xs[0], y + 930000, RIGHT - xs[0], 400000, ['→ ' + cap], 17, color=col)
box(s, LEFT + 600000, 5000000, RIGHT - LEFT - 1200000, 620000,
    ['**固定は「予想」で動き、変動は「決定」で動く'], 'FFFFFF', fc=RED, size=22, line=RED)
s.notes_slide.notes_text_frame.text = ('固定金利（フラット35・10年固定など）は長期金利（10年国債利回り）を基準に決まる。長期金利は市場で毎日取引され、'
    '「これから日銀が利上げしそうだ」「物価が上がりそうだ」という予想がその日のうちに反映される。'
    '一方、変動金利は短期プライムレートに連動し、短プラは日銀の政策金利が実際に引き上げられてから動く。'
    'だから利上げ局面では、固定が先に上がり、変動は利上げのたびに後から追いかける形になる。')
NEW.append(s)

# ---------- B: 10年分の予想の平均 ----------
s = new_slide('固定金利＝「10年分の予想」')
text(s, LEFT, TOP + 80000, RIGHT - LEFT, 450000, ['銀行が10年間、同じ金利で貸すとしたら？'], 20, PP_ALIGN.CENTER)
vals = [1.25, 1.65, 2.05, 2.24, 2.40, 2.50, 2.50, 2.50, 2.50, 2.50]
avg = sum(vals) / len(vals)
CX, CW, CB, CH, VMAX = 900000, 5000000, 5150000, 3000000, 3.4
yv = lambda v: int(CB - CH * v / VMAX)
slot = CW // 10
poly(s, [(CX, CB), (CX + CW + 100000, CB)], GRAY, 1.25)
for k, v in enumerate(vals):
    bx = CX + k * slot + 70000
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, bx, yv(v), slot - 140000, CB - yv(v))
    b.fill.solid(); b.fill.fore_color.rgb = rgb('9DBBDB' if k else BLUE); b.line.fill.background(); b.shadow.inherit = False
    text(s, CX + k * slot, CB + 50000, slot, 220000, [f'{k + 1}年目'], 10, PP_ALIGN.CENTER, color=GRAY)
for k in (0, 9):
    text(s, CX + k * slot - 60000, yv(vals[k]) - 260000, slot + 120000, 230000, [f'{vals[k]:.2f}%'], 11, PP_ALIGN.CENTER, color=BLUE)
# 平均線と長期金利線
poly(s, [(CX, yv(avg)), (CX + CW, yv(avg))], BLUE, 2.5, MSO_LINE.DASH)
poly(s, [(CX, yv(3.0)), (CX + CW, yv(3.0))], ORANGE, 3.0, MSO_LINE.DASH)
text(s, CX, yv(3.0) - 330000, CW, 300000, ['長期金利 約3%'], 14, PP_ALIGN.LEFT, color=ORANGE)
text(s, CX + 30000, yv(avg) - 300000, 1800000, 260000, [f'10年の平均 約{avg:.1f}%'], 13, PP_ALIGN.LEFT, color=BLUE)
text(s, CX, CB + 290000, CW, 230000, ['短期金利（政策金利）の予想　※2026年11月のOISをもとにしたイメージ'], 10, PP_ALIGN.CENTER, color=GRAY)
# 右の説明
RX = 6150000
box(s, RX, 1950000, RIGHT - RX, 820000, ['**① 利上げ予想の平均', f'10年分 → 約{avg:.1f}%'], 'E8F0F8', fc='333333', size=15, line=BLUE)
arrow(s, RX + (RIGHT - RX) // 2 - 150000, 2800000, 300000, 200000, GRAY, MSO_SHAPE.DOWN_ARROW)
box(s, RX, 3030000, RIGHT - RX, 820000, ['**② 不確実性を上乗せ', '（インフレ・財政など）'], 'E8F0F8', fc='333333', size=15, line=BLUE)
arrow(s, RX + (RIGHT - RX) // 2 - 150000, 3880000, 300000, 200000, GRAY, MSO_SHAPE.DOWN_ARROW)
box(s, RX, 4110000, RIGHT - RX, 820000, ['**＝ 長期金利 約3%', '→ 固定金利の基準'], 'FCEFE8', fc='333333', size=15, line=ORANGE)
text(s, RX - 150000, 5050000, RIGHT - RX + 150000, 600000,
     ['!利上げが「起きる前」に、', '!予想が今日の金利に乗る'], 15, PP_ALIGN.CENTER)
s.notes_slide.notes_text_frame.text = ('10年固定で貸す銀行は、10年間の短期金利の上昇を最初から金利に織り込む必要がある（そうしないと、変動で調達した場合に逆ざやになる）。'
    'そのため長期金利 ≒ 今後の短期金利の予想の平均＋上乗せ（タームプレミアム）となる。'
    f'図の棒は2026/11/12時点のOISから逆算した政策金利の道筋（1.25→1.65→2.05→2.24→約2.5%）を10年に伸ばしたイメージで、平均は約{avg:.1f}%。'
    '長期金利3%前後との差が上乗せ部分。利上げが実際に行われる前に、予想の段階で固定金利が上がるのはこのため。【要更新】セミナー直前にOISを更新')
NEW.append(s)

# ---------- C: 時間の流れで見る ----------
s = new_slide('先に上がる固定、追いかける変動')
X0, XW, YB, YH, YMAX = 1000000, 7300000, 4900000, 3200000, 4.6
px = lambda t: int(X0 + XW * t / 10); py = lambda v: int(YB - YH * v / YMAX)
NOW = 6.5
fut = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, px(NOW), py(YMAX), px(10) - px(NOW), YB - py(YMAX))
fut.fill.solid(); fut.fill.fore_color.rgb = rgb(LIGHT); fut.line.fill.background(); fut.shadow.inherit = False
text(s, px(NOW), py(YMAX) + 40000, px(10) - px(NOW), 260000, ['これから（予想）'], 12, PP_ALIGN.CENTER, color=GRAY)
poly(s, [(X0, py(YMAX)), (X0, YB), (px(10) + 80000, YB)], GRAY, 1.25)
text(s, X0 - 450000, py(YMAX) - 20000, 420000, 260000, ['金利'], 12, PP_ALIGN.RIGHT, color=GRAY)
for t, lab in ((0, '利上げ開始'), (NOW, '今'), (10, '数年後')):
    text(s, px(t) - 600000, YB + 50000, 1200000, 250000, [('**' if t == NOW else '') + lab], 12, PP_ALIGN.CENTER, color=GRAY)
fixed = [(0, 1.3), (1, 1.55), (2, 2.15), (3, 2.85), (4, 3.35), (5, 3.65), (6, 3.8), (NOW, 3.85)]
fixed_f = [(NOW, 3.85), (7.5, 3.9), (8.5, 3.85), (10, 3.8)]
steps = [(0, 0.4), (2.5, 0.65), (4, 0.9), (5, 1.15), (6, 1.4)]
var = []
for k, (t, v) in enumerate(steps):
    t2 = steps[k + 1][0] if k + 1 < len(steps) else NOW
    var += [(t, v), (t2, v)]
var_f = [(NOW, 1.4), (7.2, 1.4), (7.2, 1.9), (8.2, 1.9), (8.2, 2.4), (9.2, 2.4), (9.2, 2.7), (10, 2.7)]
P = lambda pts: [(px(t), py(v)) for t, v in pts]
poly(s, P(fixed), ORANGE, 4.0); poly(s, P(fixed_f), ORANGE, 3.0, MSO_LINE.DASH)
poly(s, P(var), BLUE, 4.0); poly(s, P(var_f), BLUE, 3.0, MSO_LINE.DASH)
text(s, px(0.3), py(4.4), 3000000, 500000, ['**固定金利', '長期金利に連動＝予想で先に上がる'], 13, color=ORANGE)
text(s, px(2.4), py(2.0), 1850000, 700000, ['**変動金利', '政策金利に連動', '＝利上げのたびに階段状'], 13, color=BLUE)
# ギャップの矢印
ga = arrow(s, px(NOW) - 110000, py(3.85) + 30000, 220000, py(1.4) - py(3.85) - 60000, RED, MSO_SHAPE.UP_DOWN_ARROW)
text(s, px(NOW) - 1750000, py(2.85) - 80000, 1600000, 600000, ['!ギャップ', '!約2.4%'], 18, PP_ALIGN.RIGHT)
text(s, px(NOW) + 150000, py(3.9) + 120000, px(10) - px(NOW) - 200000, 600000,
     ['変動が追いつくまで', '差は少しずつ縮む'], 12, PP_ALIGN.CENTER, color=GRAY)
box(s, LEFT + 300000, 5300000, RIGHT - LEFT - 600000, 520000,
    ['**この「追いつくまでの差」を、どう活かすか'], 'FFFFFF', fc=RED, size=20, line=RED)
text(s, RIGHT - 1300000, py(YMAX) - 300000, 1300000, 250000, ['※イメージ図'], 10, PP_ALIGN.RIGHT, color=GRAY)
s.notes_slide.notes_text_frame.text = ('時間の流れで見たイメージ。利上げが始まると、長期金利は先の利上げを織り込んで早い段階で大きく上がる（固定金利）。'
    '変動金利は日銀が利上げを決めるたびに0.25%ずつ階段状に上がる。今（2026年11月）は固定3.8%前後に対し変動1.39%で差は約2.4%。'
    '市場予想どおりなら変動は2%台後半まで上がり、差は縮んでいく。この「追いつくまでの差」がギャップ。次の章（「ギャップ」を活かす）につなぐ。')
NEW.append(s)

# ---------- 並べ替え：21枚目の直後へ ----------
lst = prs.slides._sldIdLst
ids = list(lst)
new_ids = ids[-len(NEW):]
for e in new_ids: lst.remove(e)
for k, e in enumerate(new_ids): lst.insert(AFTER + k, e)
prs.save(out); print('saved', len(prs.slides))
