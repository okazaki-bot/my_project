# 集合研修vol.1：スライド7「市場が見る利上げの到達点」の直後に「12月利上げの見込みが強い」を挿入
# 記事：日経〈ポジション〉「日銀利上げ、年3回なら37年ぶり　市場混乱も確率予想7割」、「米0.5%利上げ観測浮上」
# usage: python3 add_dec_hike_slide.py in.pptx out.pptx
import sys, copy, os
from pptx import Presentation
from pptx.util import Pt
from lxml import etree
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
src, out = sys.argv[1:3]
prs = Presentation(src)
ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
BASE_TITLE = '市場が見る利上げの到達点'
idx, base = next((i, s) for i, s in enumerate(prs.slides)
                 for sh in s.shapes if sh.name == 'テキスト ボックス 8' and sh.text_frame.text.strip() == BASE_TITLE)

s = prs.slides.add_slide(base.slide_layout)
for ph in list(s.placeholders): ph._element.getparent().remove(ph._element)
for sh in base.shapes:
    if sh.shape_type != 13: s.shapes._spTree.append(copy.deepcopy(sh._element))   # 写真以外をコピー
title = next(sh for sh in s.shapes if sh.name == 'テキスト ボックス 8')
p = title.text_frame.paragraphs[0]; p.runs[0].text = '12月利上げの見込みが強い'
for r in p.runs[1:]: r._r.getparent().remove(r._r)

# 本文：スライド7の段落書式（通常＝1段落目、赤太字＝「1.75〜2.0%程度」）を流用
body = next(sh for sh in s.shapes if sh.name == 'TextBox 9')
txb = body.text_frame._txBody
paras = txb.findall(A + 'p')
normal = copy.deepcopy(paras[0])
red = copy.deepcopy(next(q for q in paras if '1.75' in ''.join(t.text or '' for t in q.iter(A + 't'))))
for q in paras: txb.remove(q)
LINES = ['12月の日銀利上げ確率', '!76%（11/10時点）', '株安で一時52%→回復', '',
         '実現すれば「年3回」は', '!37年ぶり', '',
         '米国は物価が予想を上回り', '!0.5%の大幅利上げ観測', '',
         '!米国に引っ張られ、', '!日本も12月利上げか']
for ln in LINES:
    is_red = ln.startswith('!'); ln = ln[1:] if is_red else ln
    q = copy.deepcopy(red if is_red else normal)
    runs = q.findall(A + 'r')
    for r in runs[1:]: q.remove(r)
    if ln:
        runs[0].find(A + 't').text = ln
        runs[0].find(A + 'rPr').set('sz', '1800')
    else:
        rp = copy.deepcopy(runs[0].find(A + 'rPr')); q.remove(runs[0])
        rp.tag = A + 'endParaRPr'; rp.set('sz', '1800')
        old = q.find(A + 'endParaRPr')
        if old is not None: q.remove(old)
        q.append(rp)
    txb.append(q)

# 記事2枚（右）：スライド7と同じ高さ・上端
TOPY, H = 1340000, 4940000
x = 4300000
for name, w_px in (('nikkei_3.png', 1018), ('nikkei_4.png', 666)):
    w = int(H * w_px / 2000)
    pic = s.shapes.add_picture(os.path.join(ASSET, name), x, TOPY, w, H)
    pic.line.color.rgb = __import__('pptx').dml.color.RGBColor(0xA6, 0xA6, 0xA6); pic.line.width = Pt(0.75)
    x += w + 100000

s.notes_slide.notes_text_frame.text = (
    '出典：日本経済新聞〈ポジション〉「日銀利上げ、年3回なら37年ぶり　市場混乱も確率予想7割」（2026年11月）、'
    '「米0.5%利上げ観測浮上　10月消費者物価 予想上回る0.4%上昇」（2026年11月）。'
    '12月日銀利上げの確率予想（金利スワップ市場、東短リサーチ計算）は、11/6に米AI規制への警戒から株価が急落し79%→52%に低下したが、'
    '11/10には76%まで回復。12月に利上げすれば6月・9月に続き年3回で、1989年以来37年ぶり。'
    '米国では10月CPIが前月比0.4%と予想（0.3%）を上回り、FRB理事からは0.5%の利上げを検討すべきとの声も。'
    '米国が利上げすれば日米金利差から円安圧力が強まり、日銀も12月に利上げしやすくなる。次回の日銀会合は12月17〜18日。')

lst = prs.slides._sldIdLst; e = list(lst)[-1]; lst.remove(e); lst.insert(idx + 1, e)
prs.save(out); print('inserted at', idx + 2, 'total', len(prs.slides))
