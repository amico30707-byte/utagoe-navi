#!/usr/bin/env python3
"""シニア歓迎の教室のページを作る（なんどでも実行してよい）。kyoshitsu_pages.py のあとに実行する。
- /kyoshitsu/senior/            全国のまとめ（都道府県ごとの件数）
- /kyoshitsu/senior/<県>/       シニア歓迎の教室が5件以上ある都道府県
- シニア向けの記事と、教室さがしのトップに入口を入れる
データ：_build/kyoshitsu/classrooms.json（senior が「歓迎」の教室）
"""
import os, re, json, csv, html, hashlib, collections, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DOMAIN = 'https://utagoe-navi.jp'; SITE = 'うたごえナビ'; MIN = 5
NOW = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=9)
TODAY = NOW.date().isoformat(); YM = f'{NOW.year}年{NOW.month}月'
esc = lambda s: html.escape(str(s), quote=True)
data = json.load(open('_build/kyoshitsu/classrooms.json'))
prefs = list(csv.reader(open('_build/kyoshitsu/pages-list.csv', encoding='utf-8-sig')))[1:]
PSLUG = collections.OrderedDict((r[0], r[1]) for r in prefs)
shell = open('about/index.html').read()
HEAD, rest = shell.split('<main>', 1); _, FOOT = rest.rsplit('</main>', 1)
glabel = lambda g: 'ボーカル・ボイトレ' if g == 'キッズボーカル' else g
cid = lambda e: hashlib.sha1((e['prefecture'] + '|' + e['city'] + '|' + e['name']).encode()).hexdigest()[:8]

def page(path, title, desc, body, crumbs):
    t = f'{title}｜{SITE}'; url = DOMAIN + path; h = HEAD
    h = re.sub(r'<title>.*?</title>', f'<title>{esc(t)}</title>', h, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(t)}">', h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(desc)}">', h, count=1)
    h = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', h, count=1)
    items = [{"@type": "ListItem", "position": 1, "name": "トップ", "item": DOMAIN + '/'}]
    bc = '<nav class="bc" aria-label="パンくずリスト"><a href="/">トップ</a>'
    for i, (n, p) in enumerate(crumbs, start=2):
        bc += ' <span aria-hidden="true">›</span> ' + (f'<a href="{p}">{esc(n)}</a>' if p else f'<span>{esc(n)}</span>')
        items.append({"@type": "ListItem", "position": i, "name": n, **({"item": DOMAIN + p} if p else {})})
    bc += '</nav>'
    ld = json.dumps([{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}], ensure_ascii=False)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + ld + '</script>', h, count=1, flags=re.S)
    os.makedirs('.' + path, exist_ok=True)
    open('.' + path + 'index.html', 'w').write(h + '<main>\n<div class="wrap">' + bc + body + '</div>\n</main>' + FOOT)
    return url

def card(e):
    p = f"/kyoshitsu/{PSLUG[e['prefecture']]}/s/{cid(e)}/"
    if not e['listingOnly'] and os.path.isdir('.' + p): name = f'<a href="{p}">{esc(e["name"])}</a>'
    elif e['url']: name = f'<a href="{esc(e["url"])}" target="_blank" rel="noopener nofollow">{esc(e["name"])}</a>'
    else: name = esc(e['name'])
    tags = ['シニア歓迎'] + ([e['seniorCourse']] if e.get('seniorCourse') else []) + (['オンラインあり'] if e['online'].startswith('あり') else []) + (['紹介サイトの情報'] if e['listingOnly'] else [])
    return (f'<li class="kc"><p class="kc-n">{name}</p><p class="kc-m">{esc(e["city"])}｜{esc(e["type"])}｜{esc("・".join(glabel(g) for g in e["genres"]))}</p>'
            '<p>' + ''.join(f'<span class="kc-t">{esc(x)}</span>' for x in tags) + '</p></li>')

S = [e for e in data if e.get('senior') == '歓迎' and e['prefecture'] in PSLUG]
ok_n = sum(1 for e in data if e.get('senior') == '可')
by = collections.defaultdict(list)
for e in S: by[e['prefecture']].append(e)
READ = ('<h2>シニアの方が教室をえらぶときに読みたい記事</h2><ul>'
        '<li><a href="/senior-uta-kyoshitsu/">シニアの歌の教室のえらび方（カラオケ・ボイトレ・声楽・合唱のちがい）</a></li>'
        '<li><a href="/senior-uta-hajimeru/">シニアから歌をはじめる</a></li>'
        '<li><a href="/senior-karaoke-circle/">シニアのカラオケサークルの見つけ方</a></li>'
        '<li><a href="/taiken-lesson/">歌の体験レッスンで見るべき5つのこと</a></li>'
        '<li><a href="/concours/list/senior/">シニアの方が出られる歌のコンクール一覧</a></li></ul>')
NOTE = ('<p class="kt-n">「シニア歓迎」は、公式サイトや教室の紹介サイトに、シニアの方に向けた案内やコースが書かれていた教室です。'
        '「紹介サイトの情報」とある教室は、紹介サイトでたしかめたものです。レッスンの内容や料金は、申しこむ前にそれぞれの公式サイトでご確認ください。</p>')
urls = []; made = {}
for pref, L in by.items():
    if len(L) < MIN: continue
    ps = PSLUG[pref]; n = len(L)
    gc = collections.Counter(glabel(g) for e in L for g in e['genres'])
    cities = collections.Counter(e['city'] for e in L if e['city'] != '県内に複数')
    ctxt = '、'.join(c for c, _ in cities.most_common(4))
    title = f'{pref}のシニア歓迎の歌の教室・ボイトレ教室{n}件'
    desc = f'{pref}で、シニアの方を歓迎している歌の教室・ボイトレ教室・声楽教室を{n}件まとめました。{ctxt}など。カラオケを楽しく歌いたい方、声を出す習い事をさがしている方へ（{YM}時点）。'
    L2 = sorted(L, key=lambda e: (e['listingOnly'], e['city'], e['name']))
    body = (f'<article class="art"><h1>{esc(title)}</h1>'
            f'<p>{esc(pref)}で、シニアの方を歓迎している歌の教室を{n}件のせています（{YM}時点）。{esc("、".join(f"{k}{v}件" for k, v in gc.most_common(4)))}です。'
            'カラオケを気持ちよく歌いたい方は、ボーカル・ボイトレの教室で、すきな曲を使って習えます。</p>' + NOTE +
            '<ul class="kl">' + ''.join(card(e) for e in L2) + '</ul>' + READ +
            f'<p><a href="/kyoshitsu/{ps}/">{esc(pref)}の歌の教室をすべて見る</a> ／ <a href="/kyoshitsu/senior/">全国のシニア歓迎の教室</a></p></article>')
    path = f'/kyoshitsu/senior/{ps}/'
    urls.append(page(path, title, desc, body, [('歌の教室さがし', '/kyoshitsu/'), ('シニア歓迎の教室', '/kyoshitsu/senior/'), (pref, None)]))
    made[pref] = (path, n)
# 全国のまとめ
rows = ''.join(f'<li><a href="{made[p][0]}">{esc(p)}（{made[p][1]}）</a></li>' for p in PSLUG if p in made)
few = '、'.join(f'<a href="/kyoshitsu/{PSLUG[p]}/">{esc(p)}</a>' for p in PSLUG if p in by and p not in made)
title = f'シニア歓迎の歌の教室・ボイトレ教室{len(S)}件｜都道府県からさがす'
desc = f'シニアの方を歓迎している歌の教室・ボイトレ教室・声楽教室を、全国で{len(S)}件まとめました。都道府県からさがせます。カラオケを楽しく歌いたい方、声を出す習い事をはじめたい方へ（{YM}時点）。'
body = (f'<article class="art"><h1>シニア歓迎の歌の教室・ボイトレ教室{len(S)}件</h1>'
        f'<p>うたごえナビにのせている教室のうち、シニアの方を歓迎している教室は{len(S)}件です（{YM}時点）。'
        f'このほかに、年れいの上限がなくシニアの方も受けられる教室が{ok_n}件あります。お住まいの都道府県からえらんでください。</p>' + NOTE +
        '<section class="city-box"><h2>都道府県からさがす</h2><ul>' + rows + '</ul></section>' +
        (f'<p>シニア歓迎の教室が少ない県は、県のページからさがせます：{few}</p>' if few else '') + READ +
        '<p><a href="/kyoshitsu/">全国の歌の教室さがし</a></p></article>')
urls.append(page('/kyoshitsu/senior/', title, desc, body, [('歌の教室さがし', '/kyoshitsu/'), ('シニア歓迎の教室', None)]))
# 入口：シニアの記事（地域の記事は、その県のページへ）
A, B = '<!--sn-->', '<!--/sn-->'
SL = {v: k for k, v in PSLUG.items()}; n_in = 0
for d in sorted(x for x in os.listdir('.') if x.startswith('senior-') and os.path.isfile(f'{x}/index.html')):
    p = f'{d}/index.html'; s = open(p).read()
    s = re.sub(re.escape(A) + '.*?' + re.escape(B), '', s, flags=re.S)
    pref = SL.get(d[7:])
    if pref and pref in made: u, t = made[pref][0], f'{pref}のシニア歓迎の歌の教室{made[pref][1]}件'
    else: u, t = '/kyoshitsu/senior/', f'シニア歓迎の歌の教室{len(S)}件（都道府県からさがす）'
    box = f'{A}<p style="background:#fff8ef;border:1px solid #eadfce;border-radius:12px;padding:10px 14px">教室をさがす方へ：<a href="{u}">{esc(t)}</a></p>{B}'
    k = s.find('<h2', s.find('<div class="art-body">'))
    if k > 0: s = s[:k] + box + s[k:]; n_in += 1
    open(p, 'w').write(s)
p = 'kyoshitsu/index.html'; s = open(p).read()
s = re.sub(re.escape(A) + '.*?' + re.escape(B), '', s, flags=re.S)
i = s.rfind('</main>')
s = s[:i] + f'{A}<div class="wrap"><p style="background:#fff8ef;border:1px solid #eadfce;border-radius:12px;padding:10px 14px">シニアの方へ：<a href="/kyoshitsu/senior/">シニア歓迎の歌の教室{len(S)}件を、都道府県からさがす</a></p></div>{B}' + s[i:]
open(p, 'w').write(s)
# sitemap
sm = open('sitemap.xml').read()
old = dict(re.findall(r'<url><loc>(https://utagoe-navi\.jp/kyoshitsu/senior/[^<]*)</loc><lastmod>([^<]*)</lastmod></url>', sm))
sm = re.sub(r'<url><loc>https://utagoe-navi\.jp/kyoshitsu/senior/[^<]*</loc>.*?</url>\n', '', sm)
sm = sm.replace('</urlset>', ''.join(f'<url><loc>{u}</loc><lastmod>{old.get(u, TODAY)}</lastmod></url>\n' for u in urls) + '</urlset>')
open('sitemap.xml', 'w').write(sm)
print('senior pages:', len(urls), 'article links:', n_in)
