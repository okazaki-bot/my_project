"""住宅ローンセミナー：毎月の金利スライド更新
- 45枚目：三菱UFJ銀行の金利表3画像を差し替え＋見出し「三菱UFJ銀行　YYYY年M月金利」
- 18枚目：変動金利ランキング画像を差し替え（--rank 指定時のみ）
画像の表示枠（幅）は維持し、高さは新画像の縦横比に合わせる。上書き前に backup/ へ退避。

使い方:
  python3 update_monthly_rates.py <pptx> --month 2026年11月 \
     --mufg hendo.png kotei.png zenkikan.png [--rank rank.png]
"""
import argparse, shutil, datetime, pathlib
from pptx import Presentation
from PIL import Image


def replace_picture(pic, img_path):
    part = pic.part
    image_part, rId = part.get_or_add_image_part(str(img_path))
    pic._element.blipFill.blip.rEmbed = rId
    w, h = Image.open(img_path).size
    old_w = pic.width
    pic.height = int(old_w * h / w)


def set_text_keep_format(shape, text):
    p = shape.text_frame.paragraphs[0]
    runs = p.runs
    runs[0].text = text
    for r in runs[1:]:
        r._r.getparent().remove(r._r)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pptx')
    ap.add_argument('--month', required=True)
    ap.add_argument('--mufg', nargs=3)
    ap.add_argument('--rank')
    a = ap.parse_args()

    src = pathlib.Path(a.pptx)
    bk = pathlib.Path(__file__).resolve().parent.parent / 'backup'
    bk.mkdir(exist_ok=True)
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    shutil.copy2(src, bk / f'{src.stem}_{stamp}{src.suffix}')

    prs = Presentation(src)

    if a.mufg:
        s = prs.slides[44]
        grp = next(sh for sh in s.shapes if sh.shape_type == 6)
        pics = sorted([sh for sh in grp.shapes if sh.shape_type == 13], key=lambda x: x.top)
        assert len(pics) == 3, pics
        # 上から順に積み直す（高さが変わっても隙間が元と同じになるように）
        gaps = [pics[i + 1].top - (pics[i].top + pics[i].height) for i in range(2)]
        for pic, img in zip(pics, a.mufg):
            replace_picture(pic, img)
        for i in range(2):
            pics[i + 1].top = pics[i].top + pics[i].height + gaps[i]
        head = next(sh for sh in s.shapes if sh.has_text_frame and '三菱UFJ銀行' in sh.text_frame.text)
        set_text_keep_format(head, f'三菱UFJ銀行　{a.month}金利')

    if a.rank:
        s = prs.slides[17]
        pic = next(sh for sh in s.shapes if sh.shape_type == 13)
        replace_picture(pic, a.rank)

    prs.save(src)
    print('saved', src, 'backup', bk)


if __name__ == '__main__':
    main()
