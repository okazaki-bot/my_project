# 「ギャップとは何か」「注意：止まるのは返済額だけ」に住宅ローンシミュレーター(loan-calc-web/js/calc.js)の返済額表を入れる
# 数値は scratchpad の sim.mjs（calc.js simulateLoan 直接実行）で算出。3,500万円・35年・元利均等・5年/125%ルールあり
# usage: python3 add_gap_tables.py in.pptx out.pptx
import sys
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
src, out = sys.argv[1:3]
prs = Presentation(src)
FONT = 'Meiryo'; LEFT = 500000; RIGHT = 8644000; TOP = 1300000
ORANGE = 'E07B4C'; RED = 'C0392B'; GRAY = '595959'
SRC_NOTE = '住宅ローンシミュレーター（loan-calc.lifeplanadvisor.or.jp）で試算。3,500万円・35年・元利均等・ボーナスなし・5年／125%ルールあり'

def rgb(h): return RGBColor.from_string(h)
def font(run, size, bold=False, color='333333'):
    f = run.font; f.size = Pt(size); f.name = FONT; f.bold = bold; f.color.rgb = rgb(color)
    rPr = run._r.get_or_add_rPr(); ea = rPr.find(A + 'ea')
    if ea is None: ea = rPr.makeelement(A + 'ea', {}); rPr.append(ea)
    ea.set('typeface', FONT)

def find(title):
    for i, s in enumerate(prs.slides):
        for sh in s.shapes:
            if sh.name == 'Google Shape;257;p15' and sh.text_frame.text.strip() == title: return i + 1, s
    raise KeyError(title)

def clear_body(s):
    for sh in list(s.shapes):
        if sh.has_text_frame and not sh.name.startswith('Google Shape'):
            sh._element.getparent().remove(sh._element)

def text(s, x, y, w, h, lines, size=16, align=PP_ALIGN.LEFT):
    tb = s.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True
    for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'): setattr(tf, m, 0)
    for k, ln in enumerate(lines):
        bold = ln.startswith('**'); ln = ln[2:] if bold else ln
        red = ln.startswith('!'); ln = ln[1:] if red else ln
        gray = ln.startswith('~'); ln = ln[1:] if gray else ln
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph(); p.alignment = align
        r = p.add_run(); r.text = ln
        font(r, size, bold or red, RED if red else (GRAY if gray else '333333'))
        p.space_after = Pt(size * 0.25)
    return tb

def table(s, rows, x, y, w, rh, colw, size=15, hl=(), hl_rows=(), hdr_size=None):
    nr, nc = len(rows), len(rows[0])
    t = s.shapes.add_table(nr, nc, x, y, w, rh * nr).table
    tot = sum(colw)
    for k, cw in enumerate(colw): t.columns[k].width = int(w * cw / tot)
    for r in range(nr):
        t.rows[r].height = rh
        for c in range(nc):
            cell = t.cell(r, c); cell.text = ''
            cell.margin_left = cell.margin_right = 40000; cell.margin_top = cell.margin_bottom = 20000
            lines = str(rows[r][c]).split('\n')
            for k, ln in enumerate(lines):
                p = cell.text_frame.paragraphs[0] if k == 0 else cell.text_frame.add_paragraph()
                run = p.add_run(); run.text = ln
                hdr = r == 0; red = (r, c) in hl
                sz = (hdr_size or size - 2) if hdr else size
                font(run, sz, hdr or red or r in hl_rows, 'FFFFFF' if hdr else (RED if red else '333333'))
                p.alignment = PP_ALIGN.CENTER if (hdr or c == 0) else PP_ALIGN.RIGHT
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE; cell.fill.solid()
            cell.fill.fore_color.rgb = rgb(ORANGE if r == 0 else ('FFF4D6' if r in hl_rows else ('FFFFFF' if r % 2 else 'FCEFE8')))
    return t

yen = lambda v: f'{v:,}円'

# ---------- 「ギャップ」とは何か ----------
n1, s = find('「ギャップ」とは何か')
clear_body(s)
text(s, LEFT, TOP + 60000, RIGHT - LEFT, 700000,
     ['**固定は「先に」上がり（フラット35 3.81%）、変動は「後から」追う（1.39%）',
      '3.0%で計画して変動で借りると、その差が毎月たまっていく'], 16, PP_ALIGN.CENTER)
gap = [(1, '1.39%', 352908), (2, '1.80%', 705816), (3, '2.40%', 1058724), (4, '2.40%', 1411632), (5, '2.40%', 1764540)]
rows = [['年目', '変動金利\n（想定）', '3.0%で計画した\n返済額（月）', '実際の返済額（月）\n変動・5年ルール', '毎月の\nギャップ', 'ギャップの\n累計']]
for y, r, cum in gap:
    rows.append([f'{y}年目', r, yen(134698), yen(105289), yen(29409), yen(cum)])
table(s, rows, LEFT + 50000, TOP + 850000, RIGHT - LEFT - 100000, 360000, [1.2, 1.5, 2.1, 2.3, 1.6, 1.9],
      size=15, hl=[(5, 5)], hdr_size=12)
s.shapes[-1].table.rows[0].height = 560000
text(s, LEFT, 4650000, RIGHT - LEFT, 700000,
     ['!変動が追いつくまでの差＝「ギャップ」　5年で約176万円',
      '**金利が上がっても、5年ルールで返済額は105,289円のまま'], 17, PP_ALIGN.CENTER)
text(s, LEFT, 5470000, RIGHT - LEFT, 250000, ['~' + SRC_NOTE], 10, PP_ALIGN.CENTER)
s.notes_slide.notes_text_frame.text = (
    '住宅ローンシミュレーター（当協会サイト）で計算した数字。3,500万円・35年。3.0%なら毎月134,698円、変動1.39%なら105,289円で差は29,409円。'
    '変動金利が2年目1.8%、3年目2.4%と上がっても、5年ルールで返済額は5年間変わらないため、差は5年間で176万4,540円たまる。'
    'このギャップを生活費に溶かさず貯めるのが作戦。')

# ---------- 注意：止まるのは「返済額」だけ ----------
n2, s = find('注意：止まるのは「返済額」だけ')
clear_body(s)
text(s, LEFT, TOP + 60000, RIGHT - LEFT, 400000,
     ['**返済額は変わらなくても、中身（利息と元金の割合）は変わっている'], 16, PP_ALIGN.CENTER)
data = [(1, '1.39%', 105289, 40541, 64748, 34218056), (2, '1.80%', 105289, 51327, 53962, 33565139),
        (3, '2.40%', 105289, 67130, 38159, 33102158), (5, '2.40%', 105289, 65255, 40034, 32142217),
        (6, '3.00%', 131611, 80355, 51256, 31518617), (11, '3.50%', 144323, 84083, 60240, 28094102)]
rows = [['年目', '金利', '毎月の返済額', 'うち利息', 'うち元金', '年末の残高']]
for y, r, p, i, pr, b in data:
    rows.append([f'{y}年目', r, yen(p), yen(i), yen(pr), f'{b / 10000:,.0f}万円'])
table(s, rows, LEFT + 50000, TOP + 550000, RIGHT - LEFT - 100000, 340000, [1.2, 1.1, 2.0, 1.8, 1.8, 1.9],
      size=15, hl=[(1, 3), (3, 3), (1, 4), (3, 4)], hdr_size=14)
text(s, LEFT + 100000, 4330000, RIGHT - LEFT - 200000, 1050000,
     ['・1〜5年目の返済額は同じでも、利息は4.1万円 → 6.7万円、元金の減りは6.5万円 → 3.8万円',
      '・6年目の見直しで131,611円（125%で頭打ち）。ギャップを使っていると苦しくなる',
      '!→ だからギャップは「使わずに貯める」。ルールのある銀行を選ぶことが前提'], 13)
text(s, LEFT, 5470000, RIGHT - LEFT, 250000, ['~' + SRC_NOTE], 10, PP_ALIGN.CENTER)
s.notes_slide.notes_text_frame.text = (
    '住宅ローンシミュレーター（当協会サイト）で、変動金利が1.39%→1.8%→2.4%→3.0%→3.5%と上がるケースを計算した表。'
    '5年ルールで1〜5年目の返済額は105,289円のままだが、3年目には利息が67,130円になり、元金は38,159円しか減らない。'
    '6年目の見直しで131,611円（本来の再計算額より高く、直前の1.25倍＝131,611円で頭打ち）、11年目で144,323円。この試算では未払利息は発生しない。'
    '【要確認】5年・125%ルールの採用状況は銀行ごとに異なる（一部のネット銀行は不採用・半年ごとに返済額が変わる）。'
    '金利が大きく上がると利息が返済額を上回り「未払利息」が発生し得る。125%ルールで抑えた分は最終回に一括返済が必要になることがある。')

# ---------- 繰り上げ返済シミュレーションの値をシミュレーターに合わせる（144,324→144,323） ----------
for sl in prs.slides:
    for sh in sl.shapes:
        if sh.has_table:
            for row in sh.table.rows:
                for cell in row.cells:
                    for p in cell.text_frame.paragraphs:
                        for r in p.runs:
                            if '144,324' in r.text: r.text = r.text.replace('144,324', '144,323'); print('fixed table', )
    if sl.has_notes_slide:
        tf = sl.notes_slide.notes_text_frame
        for p in tf.paragraphs:
            for r in p.runs:
                if '144,324' in r.text: r.text = r.text.replace('144,324', '144,323'); print('fixed note')
prs.save(out); print('saved', n1, n2, len(prs.slides))
