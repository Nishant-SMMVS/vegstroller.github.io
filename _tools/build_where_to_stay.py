"""Build static 'Where to stay in X with family' pages from the hotel data in stays.html.
Usage: python3 _tools/build_where_to_stay.py daman
Region copy (intro, areas, food, FAQs) lives in _tools/regions/<slug>.json."""
import json, sys, html, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape

def stays():
    s = open(os.path.join(ROOT, 'stays.html'), encoding='utf-8').read()
    i = s.index('const hotels = [') + len('const hotels = ')
    data, _ = json.JSONDecoder().raw_decode(s[i:])
    return data

ORDER = {'We stayed': 0, 'We visited': 1, 'Friends stayed': 2, 'Recommended': 3, 'My wife stayed': 0, 'On our list': 9}
def rank(h):
    for k, v in ORDER.items():
        if h['basis'].startswith(k): return v
    return 5
def basis_label(b):
    if b.startswith('On our list'): return 'On our list (not reviewed yet)'
    if b.startswith('Recommended'): return 'Recommended to us'
    return b

def link(h):
    return h.get('website') or h.get('bookingLink') or (h.get('agodaLink') if h.get('agodaLink') not in (None, '', '#') else '')

VIDEOS = {}
def card(h):
    pros = ''.join(f'<li>{E(p)}</li>' for p in h.get('pros') or [])
    cons = ''.join(f'<li>{E(c)}</li>' for c in h.get('cons') or [])
    body = ''
    first = h['basis'].startswith(('We stayed', 'We visited', 'My wife stayed', 'Friends stayed'))
    if pros: body += f'<p class="lbl good">{"Why we like it" if first else "What we have heard"}</p><ul class="pros">{pros}</ul>'
    if cons: body += f'<p class="lbl warn">Good to know</p><ul class="cons">{cons}</ul>'
    if not body: body = '<p class="muted">On our list for a future family trip. We will add honest notes once we have stayed or heard first-hand.</p>'
    loc = ', '.join(x for x in [h.get('area'), h.get('city')] if x)
    url = link(h)
    btn = ''
    if url:
        txt = 'Visit official website' if h.get('website') else ('Check prices on Agoda' if 'agoda' in url else 'Check prices on Booking.com')
        btn = f'<a class="btn-gold" href="{E(url)}" target="_blank" rel="sponsored noopener">{txt}</a>'
    v = VIDEOS.get(h['name'])
    if v: body += yt.player(v[0], v[1], 'Watch our review')
    return f'''<div class="stay-card" id="{h.get('_id') or slug(h['name'])}">
<div class="stay-head"><h3>{E(h['name'])}</h3><span class="badge">{E(h['badge'])}</span></div>
<p class="stay-meta">📍 {E(loc)} &nbsp;·&nbsp; <strong>{E(basis_label(h['basis']))}</strong></p>
{body}{btn}</div>'''

def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

def build(rs):
    cfg = json.load(open(os.path.join(ROOT, '_tools', 'regions', rs + '.json'), encoding='utf-8'))
    VIDEOS.clear(); VIDEOS.update({k: tuple(v) for k, v in cfg.get('stay_videos', {}).items()})
    fv = cfg.get('featured_video')
    video_html = (f'<h2 id="video">Watch: {E(fv["heading"])}</h2>' + yt.player(fv['id'], fv['title'])) if fv else ''
    hs = [h for h in stays() if h['region'] in cfg['regions']]
    pin = cfg.get('pin', [])
    hs.sort(key=lambda h: (pin.index(h['name']) if h['name'] in pin else len(pin), rank(h), h['name']))
    seen = {}
    for h in hs:
        b = slug(h['name']); seen[b] = seen.get(b, 0) + 1
        h['_id'] = b if seen[b] == 1 else f"{b}-{seen[b]}"
    url = f"https://vegstroller.com/where-to-stay-{rs}.html"
    rows = ''.join(f"<tr><td><a href='#{h['_id']}'>{E(h['name'])}</a></td><td>{E(h.get('area') or h.get('city',''))}</td><td>{E(h['badge'])}</td><td>{E(cfg['best_for'].get(h['name'], '—'))}</td><td>{E(basis_label(h['basis']))}</td></tr>" for h in hs)
    areas = ''.join(f"<h3>{E(a['name'])}</h3><p>{a['text']}</p>" for a in cfg['areas'])
    faqs = ''.join(f"<h3>{E(q['q'])}</h3><p>{q['a']}</p>" for q in cfg['faqs'])
    strip = lambda t: re.sub(r'<[^>]+>', '', t)
    ld = [
      {"@context": "https://schema.org", "@type": "Article", "headline": cfg['h1'], "description": cfg['description'],
       "author": {"@type": "Person", "name": "Nishant Gupta", "url": "https://vegstroller.com/"},
       "publisher": {"@type": "Organization", "name": "VegStroller", "url": "https://vegstroller.com/"},
       "datePublished": cfg['published'], "dateModified": cfg['updated'], "mainEntityOfPage": url,
       **({"image": "https://vegstroller.com/" + cfg['hero']} if cfg.get('hero') else {})},
      {"@context": "https://schema.org", "@type": "ItemList", "name": cfg['h1'],
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": h['name'], "url": url + '#' + h['_id']} for i, h in enumerate(hs)]},
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q['q'], "acceptedAnswer": {"@type": "Answer", "text": strip(q['a'])}} for q in cfg['faqs']]},
      {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://vegstroller.com/"},
        {"@type": "ListItem", "position": 2, "name": "Stays", "item": "https://vegstroller.com/stays.html"},
        {"@type": "ListItem", "position": 3, "name": cfg['place'], "item": url}]}]
    tpl = open(os.path.join(ROOT, '_tools', 'where_to_stay_template.html'), encoding='utf-8').read()
    out = (tpl.replace('{{TITLE}}', E(cfg['title'])).replace('{{DESCRIPTION}}', E(cfg['description']))
           .replace('{{CANONICAL}}', url).replace('{{OGIMG}}', f'<meta property="og:image" content="https://vegstroller.com/{cfg["hero"]}">\n' if cfg.get('hero') else '')
           .replace('{{HEROIMG}}', f'    <img class="hero-img" src="{cfg["hero"]}" alt="{E(cfg.get("hero_alt",""))}">\n' if cfg.get('hero') else '')
           .replace('{{H1}}', E(cfg['h1'])).replace('{{UPDATED_TEXT}}', cfg['updated_text'])
           .replace('{{ANSWER}}', cfg['answer']).replace('{{QUICK}}', cfg['quick'])
           .replace('{{ROWS}}', rows).replace('{{AREAS}}', areas).replace('{{CARDS}}', '\n'.join(card(h) for h in hs))
           .replace('{{FOOD}}', cfg['food']).replace('{{TIPS}}', cfg['tips']).replace('{{FAQS}}', faqs)
           .replace('{{RELATED}}', cfg['related']).replace('{{VIDEO}}', video_html).replace('{{PLACE}}', E(cfg['place'])).replace('{{COUNT}}', str(len(hs)))
           .replace('{{LDJSON}}', '\n'.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)))
    if 'yt-lite' in out.split('<body>', 1)[1]: out = yt.ensure_assets(out)
    open(os.path.join(ROOT, f'where-to-stay-{rs}.html'), 'w', encoding='utf-8').write(out)
    print('built', rs, len(hs), 'stays')

if __name__ == '__main__':
    # Since Dec 2026 the live pages use the v2 (tiles) layout; pass --v1 for the old layout.
    args = [a for a in sys.argv[1:] if a != '--v1']
    if '--v1' in sys.argv:
        for r in args: build(r)
    else:
        import build_where_to_stay_v2 as v2
        for r in args: v2.build(r)
