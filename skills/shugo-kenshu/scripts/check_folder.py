# 集合研修フォルダ内の pptx/pdf を「読めるか」「画像の中身が抜けていないか」点検する
# usage: python3 check_folder.py "<…/YYYYMMDD_第N回集合研修会>"
#  - 読込が60秒以上止まる → Googleドライブアプリの読込停止（ファイル破損ではない）。アプリ再起動で直る
#  - EMPTY_BLIP が多い → 読めない状態で PowerPoint 保存され画像が抜けた。restore_images.py で復元
#    （レイアウトに1個だけある空 blip は元からの画像プレースホルダーなので正常）
import sys, os, re, zipfile, signal
root = sys.argv[1]
def handler(*_): raise TimeoutError('read timeout (Drive not responding)')
signal.signal(signal.SIGALRM, handler)
for dp, _, fs in os.walk(root):
    for f in sorted(fs):
        if f.startswith(('~$', '.')) or not f.lower().endswith(('.pptx', '.pdf')): continue
        p = os.path.join(dp, f); rel = os.path.relpath(p, root)
        signal.alarm(90)
        try:
            data = open(p, 'rb').read(); signal.alarm(0)
            if f.lower().endswith('.pdf'):
                print('OK ' if data[:4] == b'%PDF' else 'BAD', rel); continue
            z = zipfile.ZipFile(p)
            if z.testzip() is not None: print('BAD zip', rel); continue
            n = sum(len(re.findall(rb'<a:blip/>|<a:blip>', z.read(x))) for x in z.namelist()
                    if x.endswith('.xml') and re.match(r'ppt/(slides/slide|slideLayouts/|slideMasters/)', x))
            media = sum(1 for x in z.namelist() if x.startswith('ppt/media/'))
            print('OK ' if n <= 1 else 'EMPTY_BLIP', f'blank={n} media={media} size={len(data)//1024}KB', rel)
        except Exception as e:
            signal.alarm(0); print('ERR', repr(e)[:70], rel)
