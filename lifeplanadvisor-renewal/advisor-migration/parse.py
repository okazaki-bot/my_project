import re, json, sys
from bs4 import BeautifulSoup
raw = open('page71.html', encoding='utf-8').read()
visible = re.sub(r'<!--.*?-->', '', raw, flags=re.S)
allhtml = raw.replace('<!--', '').replace('-->', '')
vis_soup = BeautifulSoup(visible, 'html.parser')
vis_text = vis_soup.get_text()

def companies(html):
    soup = BeautifulSoup(html, 'html.parser')
    out = []
    area_id = None; cur = None
    if True:
        for el in soup.find_all(['h3', 'h5', 'div', 'table']):
            if el.name == 'h3':
                area_id = el.get_text(strip=True)
                continue
            if el.name == 'h5':
                cur = {'area': area_id, 'name': el.get_text(strip=True), 'advisers': [], 'info': {}}
                out.append(cur)
            elif el.name == 'div' and 'adviser_img' in (el.get('class') or []) and cur:
                img = el.find('img')
                name_p = el.find('p', class_='adviser_name')
                ann = name_p.find('span') if name_p else None
                kana = ann.get_text(strip=True).strip('（）()') if ann else ''
                if ann: ann.extract()
                catch = el.find('p', class_='txt_change01')
                body = el.find('p', class_='f_size12')
                cur['advisers'].append({
                    'name': name_p.get_text(strip=True) if name_p else '',
                    'kana': kana,
                    'img': (img.get('src') or '').replace('[tpl_url]/img/adviser/', '') if img else '',
                    'catch': catch.get_text('\n', strip=True) if catch else '',
                    'body': body.get_text().strip() if body else '',
                })
            elif el.name == 'table' and cur:
                for tr in el.find_all('tr'):
                    th, td = tr.find('th'), tr.find('td')
                    if not th or not td: continue
                    k = th.get_text(strip=True)
                    a = td.find('a', class_='common_small_btn')
                    if a:
                        cur['info']['_map'] = a.get('href')
                        a.extract()
                    mail = td.find('a', href=re.compile('^mailto:'))
                    link = td.find('a', href=re.compile('^http'))
                    v = td.get_text(' ', strip=True)
                    if link and k.upper() == 'URL': v = link.get('href')
                    cur['info'][k] = v
    return out

allc = companies(allhtml)
visc = companies(visible)
vis_map = {c['name']: c for c in visc}
for c in allc:
    v = vis_map.get(c['name'])
    c['visible'] = v is not None
    if v:
        vn = [a['name'] for a in v['advisers']]
        for a in c['advisers']:
            a['visible'] = a['name'] in vn
        c['info_visible'] = v['info']
# de-dup identical advisers within a company
for c in allc:
    seen=set(); uniq=[]
    for a in c['advisers']:
        a['name']=a['name'].split('将来')[0].strip() if len(a['name'])>12 else a['name']
        key=a['name']
        if key in seen: continue
        seen.add(key); uniq.append(a)
    c['advisers']=uniq
json.dump(allc, open('advisers.json', 'w'), ensure_ascii=False, indent=1)
for c in allc:
    print(('表示 ' if c['visible'] else '非表示'), c['area'], c['name'], '|', ', '.join(a['name']+('' if a.get('visible', True) else '(隠)') for a in c['advisers']), '|', list((c.get('info_visible') or c['info']).keys()))
