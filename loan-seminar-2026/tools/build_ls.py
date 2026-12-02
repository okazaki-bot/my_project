import sys, copy
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from lxml import etree
A='{http://schemas.openxmlformats.org/drawingml/2006/main}'
src,out=sys.argv[1:3]
prs=Presentation(src)
S={i+1:s for i,s in enumerate(prs.slides)}   # orig numbering (70 = duplicated contents)
FONT='Meiryo'; LEFT=500000; RIGHT=8644000; TOP=1300000; TXT_BOTTOM=5800000
RED='C0392B'; ORANGE='E07B4C'

def set_font(run,size,bold=False,color=None):
    f=run.font; f.size=Pt(size); f.name=FONT; f.bold=bold
    rPr=run._r.get_or_add_rPr(); ea=rPr.find(A+'ea')
    if ea is None: ea=rPr.makeelement(A+'ea',{}); rPr.append(ea)
    ea.set('typeface',FONT)
    if color: f.color.rgb=RGBColor.from_string(color)

def parse(ln):
    big=ln.startswith('#'); ln=ln.lstrip('#')
    bold=ln.startswith('**'); ln=ln.replace('**','',1) if bold else ln
    red=ln.startswith('!'); ln=ln[1:] if red else ln
    return ln,bold,red,big

# ---------- rewrite existing text box keeping its paragraph formatting ----------
def rewrite(sh,lines,size=None):
    txb=sh.text_frame._txBody
    paras=txb.findall(A+'p')
    tmpl=[]
    for p in paras:
        pPr=p.find(A+'pPr'); r=p.find(A+'r')
        rPr=r.find(A+'rPr') if r is not None else None
        tmpl.append((copy.deepcopy(pPr) if pPr is not None else None, copy.deepcopy(rPr) if rPr is not None else None))
    tmpl=[t for t in tmpl if t[1] is not None] or tmpl
    for p in paras: txb.remove(p)
    for k,ln in enumerate(lines):
        txt,bold,red,big=parse(ln)
        pPr,rPr=tmpl[min(k,len(tmpl)-1)]
        p=etree.SubElement(txb,A+'p')
        if pPr is not None: p.append(copy.deepcopy(pPr))
        r=etree.SubElement(p,A+'r')
        rp=copy.deepcopy(rPr) if rPr is not None else etree.SubElement(r,A+'rPr')
        r.append(rp)
        for c in rp.findall(A+'solidFill'): rp.remove(c)
        if size: rp.set('sz',str(int(size*100)))
        if big: rp.set('sz','3200')
        rp.set('b','1' if (bold or red or big) else '0')
        if red:
            sf=etree.Element(A+'solidFill'); c=etree.SubElement(sf,A+'srgbClr'); c.set('val',RED)
            rp.insert(0,sf)
        t=etree.SubElement(r,A+'t'); t.text=txt
        if not txt:   # empty paragraph: keep endParaRPr only
            p.remove(r); e=copy.deepcopy(rp); e.tag=A+'endParaRPr'; p.append(e)

def shape(s,prefix):
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip().startswith(prefix): return sh
    raise KeyError(prefix)

def replace(s,old,new):
    hit=False
    for sh in s.shapes:
        if not sh.has_text_frame: continue
        for p in sh.text_frame.paragraphs:
            t=''.join(r.text for r in p.runs)
            if old in t and p.runs:
                p.runs[0].text=t.replace(old,new)
                for r in p.runs[1:]: r._r.getparent().remove(r._r)
                hit=True
    assert hit,(old)

# ---------- new slides from template slide 50 (title + line + footer) ----------
tmpl=S[50]; layout=tmpl.slide_layout
TMPL_ELS=[copy.deepcopy(el) for el in tmpl.shapes._spTree.iterchildren()
          if el.tag.split('}')[1] in ('sp','cxnSp','grpSp')]
TMPL_ELS=[el for el in TMPL_ELS if 'テキスト ボックス 8' not in etree.tostring(el,encoding='unicode')[:600]]

def new_slide(title):
    s=prs.slides.add_slide(layout)
    for ph in list(s.placeholders): ph._element.getparent().remove(ph._element)
    for el in TMPL_ELS: s.shapes._spTree.append(copy.deepcopy(el))
    for sh in s.shapes:
        if sh.has_text_frame and not sh.is_placeholder and sh.text_frame.text.strip():
            sh.left,sh.width=LEFT,RIGHT-LEFT
            p=sh.text_frame.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
            p.runs[0].text=title
            for r in p.runs[1:]: r._r.getparent().remove(r._r)
            p.runs[0].font.size=Pt(32 if len(title)<=16 else 28 if len(title)<=19 else 24)
            break
    return s

def add_text(s,lines,box,size=22):
    x,y,w,h=box; tb=s.shapes.add_textbox(x,y,w,h); tf=tb.text_frame; tf.word_wrap=True
    for k,ln in enumerate(lines):
        p=tf.paragraphs[0] if k==0 else tf.add_paragraph()
        txt,bold,red,big=parse(ln)
        r=p.add_run(); r.text=txt
        set_font(r,32 if big else size,bold or red or big,RED if red else None)
        p.space_after=Pt(size*0.25)
    return tb

def add_table(s,rows,box,size=18,colw=None,hl=()):
    x,y,w,h=box; nr,nc=len(rows),len(rows[0]); rh=min(int(h/nr),600000)
    t=s.shapes.add_table(nr,nc,x,y,w,rh*nr).table
    if colw:
        tot=sum(colw)
        for k,cw in enumerate(colw): t.columns[k].width=int(w*cw/tot)
    for r in range(nr):
        t.rows[r].height=rh
        for c in range(nc):
            cell=t.cell(r,c); cell.text=''
            p=cell.text_frame.paragraphs[0]; run=p.add_run(); run.text=str(rows[r][c])
            hdr=r==0; red=(r,c) in hl
            set_font(run,size,hdr or red,'FFFFFF' if hdr else (RED if red else '333333'))
            p.alignment=PP_ALIGN.CENTER if (hdr or c>0) else PP_ALIGN.LEFT
            cell.vertical_anchor=3; cell.fill.solid()
            cell.fill.fore_color.rgb=RGBColor.from_string(ORANGE if hdr else ('FFFFFF' if r%2 else 'FCEFE8'))

def add_chart(s,cats,vals,box,title):
    x,y,w,h=box; cd=CategoryChartData(); cd.categories=cats; cd.add_series('金利',vals)
    c=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,x,y,w,h,cd).chart
    c.has_legend=False; c.font.size=Pt(13); c.font.name=FONT
    pl=c.plots[0]; pl.has_data_labels=True; pl.gap_width=60
    dl=pl.data_labels; dl.font.size=Pt(14); dl.font.bold=True; dl.number_format='0.00"%"'; dl.number_format_is_linked=False
    dl.position=XL_LABEL_POSITION.OUTSIDE_END
    ser=pl.series[0]; ser.format.fill.solid(); ser.format.fill.fore_color.rgb=RGBColor.from_string(ORANGE)
    for i in (0,):
        pt=ser.points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb=RGBColor(0xBF,0xBF,0xBF)
    va=c.value_axis; va.has_major_gridlines=True; va.major_gridlines.format.line.color.rgb=RGBColor(0xE5,0xE5,0xE5)
    va.maximum_scale=3.0; va.minimum_scale=0; va.tick_labels.font.size=Pt(11)
    c.has_title=True; c.chart_title.text_frame.text=title
    set_font(c.chart_title.text_frame.paragraphs[0].runs[0],15,True,'333333')

def text_slide(title,lines,size=22,note=None):
    s=new_slide(title); add_text(s,lines,(LEFT+300000,TOP+150000,RIGHT-LEFT-600000,TXT_BOTTOM-TOP-150000),size)
    if note: s.notes_slide.notes_text_frame.text=note
    return s

def table_slide(title,rows,lead=None,foot=None,size=18,colw=None,hl=(),note=None):
    s=new_slide(title); ty=TOP+150000
    if lead: add_text(s,[lead],(LEFT+100000,TOP+80000,RIGHT-LEFT-200000,550000),20); ty=TOP+700000
    add_table(s,rows,(LEFT+100000,ty,RIGHT-LEFT-200000,TXT_BOTTOM-ty-(650000 if foot else 100000)),size,colw,set(hl))
    if foot: add_text(s,[foot],(LEFT+100000,TXT_BOTTOM-600000,RIGHT-LEFT-200000,600000),11)
    if note: s.notes_slide.notes_text_frame.text=note
    return s

N={}
# ===== Section 2: 金利環境 =====
N['2a']=table_slide('固定は上がった、変動は追いかけている',
  [['金利（2026年11月）','水準','何に連動するか'],
   ['長期金利（10年国債）','3%前後','市場'],
   ['フラット35','3.81%','長期金利'],
   ['10年固定（大手平均）','約4.1%','長期金利'],
   ['変動金利（大手・最優遇）','1.39%','政策金利（日銀）']],
  lead='固定と変動の差（ギャップ）は約2.4%', hl=[(4,1)], colw=[4,2,3],
  foot='変動金利は大手5行10月平均（最優遇）、フラット35は融資率9割以下・21〜35年の最低金利【要更新】',
  note='数値は第24回集合研修vol.1と同じ（2026年11月時点）。長期金利は市場で決まるため先に大きく上がった。変動金利は日銀の政策金利（現在1.25%）に連動し、利上げのたびに後から上がる。')
N['2b']=table_slide('これまでの資金計画、これからの資金計画',
  [['','これまで','これから'],
   ['ライフプランの金利','全期間固定（3.8%前後）','変動の「天井」3.0%'],
   ['変動を選ぶ理由','固定との差額を運用','追いつくまでの「ギャップ」を貯める'],
   ['5年・125%ルール','デメリット','ギャップを守る「味方」'],
   ['差額の使い道','資産運用（NISA）','まず繰り上げ返済、余力を運用']],
  lead='ライフプランから逆算する、という基本は変わりません', size=16, colw=[2.6,3,3.6], hl=[(1,2),(2,2),(3,2),(4,2)])
# ===== Section 3: ギャップ =====
N['3a']=text_slide('「ギャップ」とは何か',
  ['**固定金利は「先に」上がった','　市場の長期金利に連動　→ フラット35は3.81%','',
   '**変動金利は「後から」追いかける','　日銀の政策金利に連動　→ 大手最優遇は1.39%','',
   '!変動が固定に追いつくまでの差＝「ギャップ」','!このギャップを、どう活かすか？'],22)
N['3b']=text_slide('5年ルール・125%ルールは「味方」',
  ['**5年ルール','　金利が上がっても、5年間は返済額が変わらない','　→ ギャップを5年間「固定」できる','',
   '**125%ルール','　5年後に上がっても、返済額の増加は1.25倍まで','　→ 急に返せなくなることはない','',
   '!デメリットと言われてきたルールを','!ギャップを守る仕組みとして使う'],21)
N['3c']=text_slide('注意：止まるのは「返済額」だけ',
  ['**金利が上がると、利息は増えている','　3,500万円の1か月の利息　1.39%：約4.1万円 → 2.4%：約7.0万円','　返済額10.5万円のうち元金の減りは　6.5万円 → 3.5万円','',
   '**だからギャップは「使わずに貯める」','　生活費に回すと、5年後に返済額が上がるだけ','',
   '**5年・125%ルールがない銀行もある','　ネット銀行の一部は半年ごとに返済額が変わる','!→ ルールのある銀行を選ぶことが前提'],18,
  note='【要確認】5年・125%ルールの採用状況は銀行ごとに異なる（一部のネット銀行は不採用）。セミナー前に主要行・地元金融機関の状況を確認。金利が大きく上がると利息が返済額を上回り「未払利息」が発生し得る。また125%ルールで返済額を抑えた分、最終回に残高が残ると一括返済が必要になる。')
# ===== Section 4: 変動3.0% =====
N['4a']=text_slide('変動が固定を超えたら？',
  ['多くの人が心配するのは','「変動金利が、今の固定金利より上がったら？」','',
   '答えは2つ','',
   '**① 上がり方の「天井」が見えてきた','　市場（OIS）と日銀の中立金利から読む','',
   '**② ギャップで繰り上げ返済すれば耐えられる','　3.5%まで上がっても、計画は崩れない'],21)
N['4b']=text_slide('市場は「2年後の金利」を予想している',
  ['**OIS（翌日物金利スワップ）とは','　「固定金利」と「翌日物金利（≒政策金利）」の交換取引','　→ OISレート＝市場が予想する政策金利の平均','',
   '**「2年先1年金利」とは','　2年物と3年物のOISから逆算した「2年後から1年間」の金利','　→ 利上げが一巡した後の「到達点」が見える','',
   '**なぜ変動金利の予測に使えるのか','　政策金利 → 短期プライムレート → 変動金利 と連動するから','',
   '!「専門家の予想」ではなく「市場がお金を賭けている予想」'],17,
  note='OISは元本交換がなく信用リスクがほぼ乗らないため、国債利回りより純粋に政策金利の予想を映す。5年先・10年先になるとタームプレミアムや財政不安の影響が大きくなるため、利上げの到達点を見るには2年先1年がよく使われる。')
s=new_slide('計算してみると「2年後は2.24%」')
add_text(s,['2026年11月12日時点のOIS','1年物 1.65%','2年物 1.85%','3年物 1.98%','',
  '計算式','(1.0198)³ ÷ (1.0185)² − 1','＝ 2.24%','',
  '現在の政策金利1.25%から','!あと約1.0%の上昇','を市場は織り込んでいる'],(LEFT,TOP+150000,3100000,TXT_BOTTOM-TOP-150000),16)
add_chart(s,['現在の\n政策金利','今後1年','1年後\nから1年','2年後\nから1年','3年後\nから2年'],[1.25,1.65,2.05,2.24,2.53],
  (LEFT+3200000,TOP+100000,RIGHT-LEFT-3200000,TXT_BOTTOM-TOP-100000),'OISから逆算した政策金利の道筋（%）')
s.notes_slide.notes_text_frame.text='データ：TONA OIS（BlueGamma、2026/11/12終値 https://www.bluegamma.io/swap-rates/tona-swap-rates ）。1年先1年＝(1.0185)²÷1.0165−1＝2.05%、3年先2年＝√((1.022)⁵÷(1.0198)³)−1＝2.53%（5年物2.20%）。【要更新】セミナー直前に最新値で再計算'
N['4c']=s
N['4d']=table_slide('変動金利の「天井」は2%台後半',
  [['','政策金利','変動金利（大手最優遇）'],
   ['現在（2026年11月）','1.25%','1.39%'],
   ['市場予想　2年後','約2.25%','約2.4%'],
   ['市場予想　3〜5年後','約2.5%','約2.6〜2.7%'],
   ['日銀の中立金利（上限）','2.5%','約2.6〜2.7%'],
   ['ライフプランの金利','―','3.0%（余裕を持たせる）']],
  lead='今の変動金利（大手最優遇）は、政策金利＋0.1〜0.2%', hl=[(5,2)], colw=[3.4,2.2,3.4],
  foot='政策金利の上昇分がそのまま変動金利に反映すると仮定（岡崎試算）。OISは2026/11/12時点、中立金利は日銀推計の1〜2.5%。報道ベースのターミナルレートは1.75〜2.0%【要更新】',
  note='変動金利は短期プライムレート連動。政策金利の引き上げ幅と同じだけ短プラ・変動金利が上がるのが通例。OISにはタームプレミアムが含まれ高めに出やすい。→ 今のフラット35（3.81%）を変動金利が超える可能性は低い。')
N['4e']=table_slide('ギャップで繰り上げ返済すると',
  [['期間','変動金利（想定）','何もしない','5年目に176万円\n繰り上げ返済'],
   ['1〜5年目','1.39→1.8→2.4%','105,289円','105,289円'],
   ['6〜10年目','3.0%','131,611円','128,074円'],
   ['11年目〜','3.5%','144,324円','135,207円']],
  lead='3,500万円・35年。変動金利が3.5%まで上がる厳しめのケース', hl=[(3,3)], colw=[2,2.8,2.4,2.8], size=17,
  foot='3.0%で計画した返済額は134,698円、フラット35（3.81%）なら151,008円。5年・125%ルールあり、繰り上げ返済は返済額軽減型（岡崎試算）',
  note='繰り上げ返済した場合、3.5%まで上がっても毎月135,207円で、3.0%で計画した134,698円とほぼ同じ。何もしなくても144,324円で、フラット35より低い。総返済額は何もしない場合5,751万円、繰り上げ返済した場合5,633万円（繰り上げ返済額を含む）。')
N['4f']=text_slide('ライフプランは変動3.0%で組む',
  ['**なぜ3.0%か','　市場が予想する変動金利の天井（2%台後半）に','　余裕を持たせた水準','',
   '**なぜ3.5%ではないのか','　3.5%の返済額は144,652円。フラット35（151,008円）と','　大差がなく、変動を選ぶ意味が薄れる','',
   '!ライフプランは変動3.0%で組む。','!3.5%は繰り上げ返済で吸収する。'],20,
  note='旧資料の「5年後に3.0%、10年後に3.5%」を置き換える。3,500万円・35年：3.0%＝134,698円、3.5%＝144,652円、3.81%（フラット35）＝151,008円。')
# ===== Section 7: 返済か運用か =====
N['7a']=text_slide('ギャップの使い道は2つ',
  ['**① 繰り上げ返済','　確実に金利上昇への備えになる（基本はこちら）','',
   '**② 資産運用（新NISA）','　インフレの時代、お金を増やす選択肢','　ただし相場が下がると「備え」にならないリスク'],24)
N['7b']=table_slide('ギャップを積み立てると？',
  [['毎月29,409円を積み立て','5年間','10年間'],
   ['積立元本','約176万円','約353万円'],
   ['年3.5%で運用した場合','約193万円','約422万円']],
  lead='ギャップを新NISAで運用すると', hl=[(2,1),(2,2)], colw=[3.6,2.5,2.5], size=20,
  foot='年3.5%・月複利の試算（岡崎試算）。運用成果は保証されず、元本割れの可能性もある。10年間はギャップが続いた場合の参考')
N['7c']=text_slide('繰り上げ返済か、資産運用か',
  ['**基本は「繰り上げ返済」で安全を買う','',
   '**運用は「作戦」として選ぶ','　・5年後、金利の状況を見て繰り上げ返済か運用継続かを決める','　・半分は繰り上げ返済用、半分は運用に','',
   '!大切なのは、ギャップを生活費に溶かさないこと'],22)

# ===== edit existing slides =====
items=['住宅ローンを組む前に','金利環境が変わった','「ギャップ」を活かす','ライフプランは変動3.0%で組む','返済上限額の逆算','返済期間を比較する','ギャップを返済か運用か']
for n,cur in [(3,0),(12,2),(44,3),(70,4),(25,5),(54,6),(57,7)]:
    sh=shape(S[n],'これからの住宅ローン') if n in (3,12) else shape(S[n],'資金計画セミナー')
    lines=['**これからの住宅ローン！？' if n in (3,12) else '**資金計画セミナー','']+[('**' if k+1==cur else '')+f'{k+1}．{t}' for k,t in enumerate(items)]
    rewrite(sh,lines,20)
replace(S[23],'住宅ローン選びが簡単でない時代','インフレ時代の資金計画へ')
rewrite(shape(S[23],'約20年ぶり'),['約20年ぶりの金利上昇で、住宅ローンの前提が変わりました。','',
  '長期金利が先に大きく上がり、全期間固定金利で計画すると、借入可能額が大きく減ってしまいます。','',
  'これまでの前提ではなく、インフレ・金利上昇に合った資金計画を立てましょう。'])
replace(S[24],'後悔しないための3つのポイント','インフレ時代の3つのポイント')
rewrite(shape(S[24],'後悔しないための住宅'),['インフレ時代の住宅ローンにするためには、3つのポイントがあります。','',
  'ポイント① 変動金利の「ギャップ」を活かす。','','ポイント② ライフプランは変動3.0%で組む。','','ポイント③ ギャップを繰り上げ返済・資産運用に回す。'])
replace(S[29],'金利は全期間固定金利で作成する。','金利は変動3.0%で作成する。')
rewrite(shape(S[30],'金利は全期間'),['金利は変動3.0%で作成',
  '　全期間固定金利（フラット35 3.81%）で作成すると、借入可能額が大きく減ってしまいます。',
  '　ライフプランの目的は返済上限額の算出です。変動金利が上がっても返していける「天井」の3.0%で作成すれば、安全に上限額を出せます。'])
rewrite(shape(S[45],'借入金額の上限額'),['借入金額の上限額を算出できれば、ライフプランは2段階目に入ります。','',
  '2段階目では、返済期間を比較し、ギャップ（3.0%で計画した返済額と、実際の変動金利の返済額の差）の使い道を決めます。'])
replace(S[46],'金利パターンを比較する。','ギャップはいくら？')
rewrite(shape(S[46],'全期間固定金利で'),['変動3.0%で計画して、','変動金利の住宅ローンを借りた場合','',
  '借入金額：3,500万円（35年返済）','','3.0%で計画　　　　 134,698円','変動金利（1.39%）　105,289円','',
  '　その差額　毎月　29,409円','','#5年間で約176万円','ギャップを「使わずに貯める」のが作戦。'])
rewrite(shape(S[55],'全期間固定金利で'),['変動3.0%で計画して、','返済期間を比べた場合','',
  '借入金額：3,500万円','','35年返済（3.0%）　134,698円','50年返済（3.0%）　112,692円','',
  '　その差額　毎月　22,005円','','#22年間で約581万円','大学卒業までの差額。完済年齢にも注意。'])
rewrite(shape(S[69],'ローン商品'),['住宅ローンの前提は変わりました。','',
  '長期金利が先に上がった今、変動金利が追いつくまでの「ギャップ」を活かす作戦が有効です。','',
  'ライフプランは変動3.0%で組み、ギャップは貯めて、繰り上げ返済か資産運用に回す。','',
  'どの商品を選ぶにしても、その商品にあった作戦とシミュレーションが大切です。','',
  'まずは、計画のたたき台となるライフプランを作成しましょう。'])

# ===== order =====
ORDER=[1,2,3]+list(range(4,12))+[12,13,14,15,16,17,18,19,20,'2a',23,'2b',24,
  44,'3a',47,48,49,'3b',46,'3c',
  70,'4a','4b','4c','4d','4e','4f',
  25,26,27,28,29,30,31]+list(range(33,44))+[45,
  54,55,
  57,'7a',58,59,60,'7b',64,65,66,67,68,'7c',69]
DROP=[21,22,32,50,51,52,53,56,61,62,63]
el={k:s for k,s in S.items()}; el.update(N)
used=set(ORDER); assert used|set(DROP)==set(el.keys()), (set(el)-used-set(DROP), used-set(el))
lst=prs.slides._sldIdLst
idmap={}
for sid in list(lst):
    idmap[sid.rId]=sid
part2rid={prs.part.related_part(r):r for r in idmap}
for sid in list(lst): lst.remove(sid)
for k in ORDER: lst.append(idmap[part2rid[el[k].part]])
for k in DROP: prs.part.drop_rel(part2rid[el[k].part])
prs.save(out); print('saved',len(prs.slides))
