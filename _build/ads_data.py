"""A8の広告リンク（1か所にまとめる）。ads.py と contest_pages.py から読む。
新しい広告を足すときは、A8の「広告リンク作成」で掲載サイトを「うたごえナビ」、
広告タイプを「テキスト」にして作ったコードから、a8mat と www番号 を写す。
"""

def ad(mat, host, text):
    return (f'<a href="https://px.a8.net/svt/ejp?a8mat={mat}" rel="nofollow sponsored" target="_blank">{text}</a>'
            f'<img border="0" width="1" height="1" src="https://{host}.a8.net/0.gif?a8mat={mat}" alt="" loading="lazy">')

ADS = {
  'sheer':  ad('4BGDZ7+94NDSI+2UVW+6XP76', 'www12', 'シアーミュージックの公式サイトはこちら'),
  'nayutas':ad('4BGDZ7+8TC5AQ+4GDM+C164Y', 'www14', 'NAYUTAS（ナユタス）ボイトレスクールの公式サイト'),
  'eys':    ad('4BGDZ7+8SQPOY+3H64+65EOI', 'www10', '生ピアノで歌う　ヴォーカル教室'),
  'avalon': ad('4BGDZ7+941Y6Q+4FRO+60OXE', 'www16', '【アバロンミュージックスクール】'),
  'tsubaki':ad('3N1YIE+EHJQPE+4N3U+5YRHE', 'www15', '【椿音楽教室】'),
  'wacca':  ad('4BGDZ7+9A0A8I+5OGK+5YJRM', 'www19', '東京のボイトレならWACCA MUSIC SCHOOL'),
  'theatre':ad('3BQDI1+6DTFDE+1E2S+6ARKY', 'www14', '【テアトルアカデミー】演技・ダンス・ヴォーカル・声優のレッスン'),
  'theatre2':ad('3BQDI1+6DTFDE+1E2S+6A4FM', 'www18', 'テアトルアカデミー'),
  'avance': ad('3Z0M23+BX9N0Y+5DJS+5YJRM', 'www15', '坂上忍がプロデュースする芸能プロダクション【アヴァンセ】'),
  'castnet':ad('3H9XD5+21TUVM+1LZS+66WOY', 'www13', '書類選考ナシ！誰でもキッズモデル！'),
}
PR = '<span class="pr-tag">PR</span>'
START, END = '<!--ads-start-->', '<!--ads-end-->'
NOTE = '広告のリンクです。料金や教室の場所は、公式サイトでたしかめてください。'


def box(title, lead, keys):
    items = ''.join(f'<li>{ADS[k]}</li>' for k in keys)
    return (f'{START}<aside class="ad-box"><p class="ad-box-t">{PR}{title}</p><p class="ad-box-l">{lead}</p>'
            f'<ul>{items}</ul><p class="ad-box-n">{NOTE}</p></aside>{END}')


def table(title, lead, rows, note=None):
    """広告を表にして出す（1社ずつ並べるより見くらべやすい）。rows は (キー, ひとこと)。"""
    tr = ''.join(f'<tr><td>{ADS[k]}</td><td>{html_esc(t)}</td></tr>' for k, t in rows)
    return (f'{START}<aside class="ad-box"><p class="ad-box-t">{PR}{title}</p><p class="ad-box-l">{lead}</p>'
            f'<div style="overflow-x:auto"><table class="ad-t"><thead><tr><th>申しこみ先</th><th>どんなところ</th></tr></thead>'
            f'<tbody>{tr}</tbody></table></div>'
            f'<p class="ad-box-n">{note or NOTE}</p></aside>{END}')


def html_esc(s):
    import html as _h
    return _h.escape(s, quote=True)
