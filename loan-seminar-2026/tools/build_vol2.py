# 第24回集合研修 vol.2「これまでの資金計画、これからの資金計画（ギャップ戦略）」を組み立てる
#  - vol.1 の64〜69枚目（金利の原則・最適値・伝える3つ・やるべきこと・まとめ等）を vol.2 へ移す
#  - 住宅ローンセミナー2026:11 のギャップ関連スライドを vol.1 の書式（36ptタイトル＋点線）で移植
#  - 新規：これまでのセオリー／固定で計画すると借りられない／まとめ
# usage: python3 build_vol2.py vol1.pptx vol2.pptx loan.pptx out_vol1.pptx out_vol2.pptx
import sys, copy
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
v1p, v2p, lp, out1, out2 = sys.argv[1:6]
v1, v2, ln = Presentation(v1p), Presentation(v2p), Presentation(lp)
FONT = 'Meiryo'; RED = 'C0392B'; ORANGE = 'E07B4C'
MOVE_FROM = 64   # vol.1 のこの番号から最後までを移す

def title_of(s, name):
    for sh in s.shapes:
        if sh.name == name and sh.has_text_frame: return sh.text_frame.text.strip()
    return None

# ---- vol.1：移す対象 ----
v1_slides = list(v1.slides)
moved = v1_slides[MOVE_FROM - 1:]
M = {title_of(s, 'テキスト ボックス 8'): s for s in moved}
assert list(M) == ['同じ4000万円でも、これだけ違う', '金利がある世界の原則', '金利タイプ選択の「最適値」',
                   'お客様に伝える3つのこと', '工務店がやるべきこと', 'まとめ'], list(M)
frame_src = moved[1]   # 枠（点線・タイトル・Rectangle 2）の見本
FRAME = [copy.deepcopy(sh._element) for sh in frame_src.shapes
         if not sh.is_placeholder and sh.name in ('直線コネクタ 6', 'テキスト ボックス 8', 'Rectangle 2')]

# ---- 住宅ローンセミナー：移植するスライド ----
L = {title_of(s, 'Google Shape;257;p15'): s for s in ln.slides if title_of(s, 'Google Shape;257;p15')}

layout = next(l for l in v2.slide_layouts if l.name == '1_ユーザー設定レイアウト')
FOOT = [copy.deepcopy(sh._element) for sh in v2.slides[1].shapes if sh.is_placeholder]   # vol.2 既存スライドのフッター・番号

def font(run, size, bold=False, color='333333'):
    f = run.font; f.size = Pt(size); f.name = FONT; f.bold = bold; f.color.rgb = RGBColor.from_string(color)
    rPr = run._r.get_or_add_rPr(); ea = rPr.find(A + 'ea')
    if ea is None: ea = rPr.makeelement(A + 'ea', {}); rPr.append(ea)
    ea.set('typeface', FONT)

def new_slide(title):
    s = v2.slides.add_slide(layout)
    for ph in list(s.placeholders): ph._element.getparent().remove(ph._element)
    for el in FOOT + FRAME: s.shapes._spTree.append(copy.deepcopy(el))
    t = next(sh for sh in s.shapes if sh.name == 'テキスト ボックス 8')
    p = t.text_frame.paragraphs[0]; p.runs[0].text = title
    for r in p.runs[1:]: r._r.getparent().remove(r._r)
    p.runs[0].font.size = Pt(36 if len(title) <= 15 else 30 if len(title) <= 19 else 26)
    return s

def copy_notes(src, dst):
    if src.has_notes_slide and src.notes_slide.notes_text_frame.text.strip():
        dst.notes_slide.notes_text_frame.text = src.notes_slide.notes_text_frame.text

def from_vol1(key, title=None):
    src = M[key]; s = new_slide(title or key)
    for sh in src.shapes:
        if sh.is_placeholder or sh.name in ('直線コネクタ 6', 'テキスト ボックス 8', 'Rectangle 2'): continue
        s.shapes._spTree.append(copy.deepcopy(sh._element))
    copy_notes(src, s); return s

def from_loan(key, title=None):
    src = L[key]; s = new_slide(title or key)
    for sh in src.shapes:
        if sh.name.startswith('Google Shape') or sh.is_placeholder: continue
        assert sh.shape_type != 13, ('picture not supported', key)
        s.shapes._spTree.append(copy.deepcopy(sh._element))
    copy_notes(src, s); return s

def text_box(s, lines, box, size=22):
    x, y, w, h = box; tb = s.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True
    for k, ln_ in enumerate(lines):
        bold = ln_.startswith('**'); ln_ = ln_[2:] if bold else ln_
        red = ln_.startswith('!'); ln_ = ln_[1:] if red else ln_
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = ln_
        font(r, size, bold or red, RED if red else '333333'); p.space_after = Pt(size * 0.25)
    return tb

def table(s, rows, box, size=18, colw=None, hl=()):
    x, y, w, h = box; nr, nc = len(rows), len(rows[0]); rh = int(h / nr)
    t = s.shapes.add_table(nr, nc, x, y, w, rh * nr).table
    if colw:
        for k, cw in enumerate(colw): t.columns[k].width = int(w * cw / sum(colw))
    for r in range(nr):
        t.rows[r].height = rh
        for c in range(nc):
            cell = t.cell(r, c); cell.text = ''
            p = cell.text_frame.paragraphs[0]; run = p.add_run(); run.text = str(rows[r][c])
            hdr = r == 0; red = (r, c) in hl
            font(run, size, hdr or red, 'FFFFFF' if hdr else (RED if red else '333333'))
            p.alignment = PP_ALIGN.CENTER if (hdr or c > 0) else PP_ALIGN.LEFT
            cell.vertical_anchor = 3; cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor.from_string(ORANGE if hdr else ('FFFFFF' if r % 2 else 'FCEFE8'))

BODY = (581965, 1450000, 7905664, 4500000)
NEW = []
# 3 第1部のおさらい（vol.1のまとめを移す）
NEW.append(from_vol1('まとめ', '第1部のおさらい'))
# 4 これまでのセオリー
s = new_slide('これまでの資金計画のセオリー')
text_box(s, ['**ライフプランは「全期間固定金利」で作成',
             '　フラット35などの超長期固定で返済額を計算',
             '　→ 金利が上がっても困らない「安全な上限額」',
             '',
             '**実際は変動金利で借り、差額は運用・繰り上げ返済へ',
             '　フラット35が1%台の時代は、これで十分だった',
             '',
             '!フラット35が3.81%の今、同じやり方をすると…'], BODY, 20)
s.notes_slide.notes_text_frame.text = '協会の資金計画セミナーでは、これまでライフプランの金利を全期間固定（フラット35）で作成し、返済上限額を出してきた。低金利時代はフラット35も1%台で、この方法で借入可能額が大きく減ることはなかった。'
NEW.append(s)
# 5 同じ4000万円でも（vol.1から）
NEW.append(from_vol1('同じ4000万円でも、これだけ違う'))
# 6 固定で計画すると借りられない
s = new_slide('固定で計画すると「借りられない」')
text_box(s, ['年収600万円・毎月の返済12.5万円（返済負担率25%）・35年返済'], (581965, 1420000, 7905664, 500000), 18)
table(s, [['ライフプランの金利', '借入できる上限', '固定との差'],
          ['フラット35（3.81%）で計画', '約2,897万円', '―'],
          ['変動の天井（3.0%）で計画', '約3,248万円', '+約351万円'],
          ['今の変動金利（1.39%）で計画', '約4,155万円', '危険（上昇に耐えられない）']],
      (581965, 2050000, 7905664, 2300000), 18, [3.4, 2.4, 2.8], hl=[(2, 1), (2, 2)])
text_box(s, ['!全期間固定で計画すると、「買える家」が大きく減る',
             '今の変動金利で計画すると、金利上昇に耐えられない'], (581965, 4550000, 7905664, 900000), 18)
text_box(s, ['元利均等・ボーナス返済なしの岡崎試算'], (581965, 5600000, 7905664, 300000), 11)
s.notes_slide.notes_text_frame.text = '月12.5万円・35年で借りられる額：3.81%＝2,897万円、3.0%＝3,248万円、1.39%＝4,155万円。フラット35で計画すると、変動の天井3.0%で計画するより約351万円少なくなる。逆に今の変動金利1.39%で上限を出すと、金利が上がったときに返せなくなる。だから「変動の天井」で計画する。'
NEW.append(s)
# 7〜18 ギャップ戦略（住宅ローンセミナーから）
for k in ['固定は上がった、変動は追いかけている', 'なぜ固定金利が先に上がるのか', '固定金利＝「10年分の予想」',
          '先に上がる固定、追いかける変動', 'これまでの資金計画、これからの資金計画', '「ギャップ」とは何か',
          '5年ルール・125%ルールは「味方」', '注意：止まるのは「返済額」だけ', '変動が固定を超えたら？',
          '変動金利の「天井」は2%台後半', 'ギャップで繰り上げ返済すると', 'ライフプランは変動3.0%で組む']:
    NEW.append(from_loan(k))
# 19〜20 vol.1から
NEW.append(from_vol1('金利がある世界の原則'))
NEW.append(from_vol1('金利タイプ選択の「最適値」'))
# 21〜22 ギャップの使い道
NEW.append(from_loan('ギャップを積み立てると？'))
NEW.append(from_loan('繰り上げ返済か、資産運用か'))
# 23〜24 vol.1から
NEW.append(from_vol1('お客様に伝える3つのこと'))
NEW.append(from_vol1('工務店がやるべきこと'))
# 25 まとめ
s = new_slide('まとめ')
text_box(s, ['**これまで：ライフプランは全期間固定で作成',
             '**これから：長期金利が先に上がり、変動が追いかける',
             '　→ 追いつくまでの「ギャップ」を活かす時代',
             '',
             '① ライフプランは変動3.0%で組む',
             '② ギャップは使わずに貯める（3,500万円で月約2.9万円）',
             '③ 5年・125%ルールのある銀行を選ぶ',
             '④ ギャップは繰り上げ返済が基本、余力を運用へ',
             '',
             '!「借りられる額」と「守り方」をセットで提案する'], BODY, 19)
NEW.append(s)

# ---- vol.1 から移した分を削除 ----
lst = v1.slides._sldIdLst
for sid in list(lst)[MOVE_FROM - 1:]:
    v1.part.drop_rel(sid.rId); lst.remove(sid)
v1.save(out1)
v2.save(out2); print('vol1', len(v1.slides), 'vol2', len(v2.slides))
