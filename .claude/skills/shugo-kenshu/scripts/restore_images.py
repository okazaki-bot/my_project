# 画像の中身が抜けた（<a:blip/> が空の）pptx に、同じ構成の正常版から画像を戻す
# usage: python3 restore_images.py broken.pptx good.pptx out.pptx
#  - スライドは「同じ番号・同じタイトル」の正常版スライドから、画像を出現順に対応づけて戻す
#  - レイアウト／マスターは名前で対応づける
import sys, copy
from io import BytesIO
from pptx import Presentation
from pptx.opc.package import Part
from pptx.opc.packuri import PackURI
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
SVG = '{http://schemas.microsoft.com/office/drawing/2016/SVG/main}svgBlip'
RT_IMG = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image'
bad, good, out = sys.argv[1:4]
cur, ref = Presentation(bad), Presentation(good)

def tt(s):
    t = [sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
    return t[0] if t else ''

pairs = []
rs = list(ref.slides)
for i, s in enumerate(cur.slides):
    if i < len(rs) and tt(rs[i]) == tt(s): pairs.append((f'slide{i+1}', s.part, rs[i].part))
rl = {l.name: l for m in ref.slide_masters for l in m.slide_layouts}
for m_c, m_r in zip(cur.slide_masters, ref.slide_masters):
    pairs.append(('master', m_c.part, m_r.part))
    for l in m_c.slide_layouts:
        if l.name in rl: pairs.append((f'layout:{l.name}', l.part, rl[l.name].part))

svg_n = [0]
def add_svg(part, blob):
    svg_n[0] += 1
    p = Part(PackURI(f'/ppt/media/restored_svg{svg_n[0]}.svg'), 'image/svg+xml', part.package, blob)
    return part.relate_to(p, RT_IMG)

fixed = left = 0
for label, cp, rp in pairs:
    cb = list(cp._element.iter(A + 'blip')); rb = list(rp._element.iter(A + 'blip'))
    empties = [k for k, b in enumerate(cb) if not b.get(R + 'embed') and not b.get(R + 'link')]
    if not empties: continue
    if len(cb) != len(rb):
        print('SKIP count mismatch', label, len(cb), len(rb)); left += len(empties); continue
    for k in empties:
        src = rb[k]; rid = src.get(R + 'embed')
        if not rid: print('SKIP no src', label, k); left += 1; continue
        _, new_rid = cp.get_or_add_image_part(BytesIO(rp.related_part(rid).blob))
        nb = copy.deepcopy(src); nb.set(R + 'embed', new_rid)
        for sv in nb.iter(SVG):
            sv.set(R + 'embed', add_svg(cp, rp.related_part(sv.get(R + 'embed')).blob))
        cb[k].getparent().replace(cb[k], nb); fixed += 1
    print('fixed', label, len(empties))
# 対応する正常版がない空画像
for i, s in enumerate(cur.slides):
    n = sum(1 for b in s._element.iter(A + 'blip') if not b.get(R + 'embed') and not b.get(R + 'link'))
    if n: print('STILL EMPTY slide', i + 1, n, tt(s)[:30])
cur.save(out); print('restored', fixed, 'unresolved', left)
