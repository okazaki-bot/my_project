# 集合研修スライド（4:3・Meiryo・36ptタイトル＋点線）を python-pptx で追加するための共通部品
# 使い方：
#   import sys; sys.path.insert(0, '<このscriptsフォルダ>')
#   from kenshu_slide import Deck
#   d = Deck('in.pptx')
#   s = d.new_slide('12月利上げの見込みが強い', after_title='市場が見る利上げの到達点')
#   d.text(s, ['**太字', '!赤字', '~灰色の小さい注記', '普通'], d.BODY, 20)
#   d.table(s, rows, (x, y, w, h), 18, colw=[3, 2, 2], hl=[(2, 1)])
#   d.picture(s, 'img.png', x, y, w, frame_px=(x0, y0, w0, h0))   # 赤枠つき画像
#   d.save('out.pptx')
import copy, os
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from PIL import Image

A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
FONT = 'Meiryo'; RED = 'C0392B'; ORANGE = 'E07B4C'; GRAY = '595959'; TEXT = '333333'
TITLE = 'テキスト ボックス 8'; FRAME_NAMES = ('直線コネクタ 6', TITLE, 'Rectangle 2')

class Deck:
    BODY = (581965, 1450000, 7905664, 4500000)   # タイトル下の本文エリア (x, y, w, h) EMU
    L, W = 500000, 8144000                         # 左端と幅（画像・表を横いっぱいに置くとき）

    def __init__(self, path):
        self.prs = Presentation(path)
        self.src = next(s for s in self.prs.slides
                        if any(sh.name == TITLE for sh in s.shapes) and any(sh.name == '直線コネクタ 6' for sh in s.shapes))

    def title_of(self, s):
        for sh in s.shapes:
            if sh.name == TITLE and sh.has_text_frame: return sh.text_frame.text.strip()

    def find(self, title):
        return next(s for s in self.prs.slides if self.title_of(s) == title)

    def move(self, slide, index0):
        lst = self.prs.slides._sldIdLst
        ids = list(lst)
        me = next(e for e in ids if self.prs.part.related_part(e.rId) is slide.part)
        lst.remove(me); lst.insert(index0, me)

    def new_slide(self, title, after_title=None):
        s = self.prs.slides.add_slide(self.src.slide_layout)
        for ph in list(s.placeholders): ph._element.getparent().remove(ph._element)
        for sh in self.src.shapes:   # 見本スライドのフッター・番号と枠（点線・タイトル）を複製
            if sh.is_placeholder or sh.name in FRAME_NAMES: s.shapes._spTree.append(copy.deepcopy(sh._element))
        t = next(sh for sh in s.shapes if sh.name == TITLE)
        p = t.text_frame.paragraphs[0]; p.runs[0].text = title
        for r in p.runs[1:]: r._r.getparent().remove(r._r)
        p.runs[0].font.size = Pt(36 if len(title) <= 15 else 30 if len(title) <= 19 else 26)
        if after_title:
            idx = list(self.prs.slides).index(self.find(after_title)); self.move(s, idx + 1)
        return s

    @staticmethod
    def font(run, size, bold=False, color=TEXT):
        f = run.font; f.size = Pt(size); f.name = FONT; f.bold = bold; f.color.rgb = RGBColor.from_string(color)
        rPr = run._r.get_or_add_rPr(); ea = rPr.find(A + 'ea')
        if ea is None: ea = rPr.makeelement(A + 'ea', {}); rPr.append(ea)
        ea.set('typeface', FONT)

    def text(self, s, lines, box, size=20, align=PP_ALIGN.LEFT):
        x, y, w, h = box; tb = s.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True
        for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'): setattr(tf, m, 0)
        for k, ln in enumerate(lines):
            bold = ln.startswith('**'); ln = ln[2:] if bold else ln
            red = ln.startswith('!'); ln = ln[1:] if red else ln
            gray = ln.startswith('~'); ln = ln[1:] if gray else ln
            p = tf.paragraphs[0] if k == 0 else tf.add_paragraph(); p.alignment = align
            r = p.add_run(); r.text = ln
            self.font(r, size, bold or red, RED if red else (GRAY if gray else TEXT)); p.space_after = Pt(size * 0.25)
        return tb

    def table(self, s, rows, box, size=18, colw=None, hl=()):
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
                self.font(run, size, hdr or red, 'FFFFFF' if hdr else (RED if red else TEXT))
                p.alignment = PP_ALIGN.CENTER if (hdr or c > 0) else PP_ALIGN.LEFT
                cell.vertical_anchor = 3; cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor.from_string(ORANGE if hdr else ('FFFFFF' if r % 2 else 'FCEFE8'))
        return t

    def picture(self, s, path, x, y, w, frame_px=None, border=True):
        pw, ph = Image.open(path).size; h = int(w * ph / pw)
        pic = s.shapes.add_picture(path, int(x), int(y), int(w), h)
        if border: pic.line.color.rgb = RGBColor(0xBF, 0xBF, 0xBF); pic.line.width = Pt(0.75)
        if frame_px:
            sc = w / pw; fx, fy, fw, fh = frame_px
            f = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, int(x + fx * sc), int(y + fy * sc), int(fw * sc), int(fh * sc))
            f.fill.background(); f.line.color.rgb = RGBColor.from_string(RED); f.line.width = Pt(2.5); f.shadow.inherit = False
        return pic, h

    def notes(self, s, text): s.notes_slide.notes_text_frame.text = text

    def save(self, out): self.prs.save(out)
