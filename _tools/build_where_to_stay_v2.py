"""Where-to-stay pages, v2 (tiles design, shorter page).
Usage: python3 _tools/build_where_to_stay_v2.py <slug> [--out path]
Same data as v1: hotels from stays.html, copy from _tools/regions/<slug>.json.
Layout: short answer -> city jump pills -> per city: area note, tile cards for hotels with
first-hand notes, compact 'Also on our list' rows -> veg food & tips -> FAQs."""
import json, sys, html, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt
from build_where_to_stay import stays, rank, slug, ROOT
E = html.escape

FIRST = ('We stayed', 'We visited', 'My wife stayed', 'Friends stayed')

def btn(h):
    if h.get('website'):
        return f'<a href="{E(h["website"])}" class="btn-agoda" target="_blank" rel="noopener">{"View on Airbnb" if "airbnb." in h["website"] else "Visit official website"}</a>'
    u = h.get('bookingLink') or ''
    if not u: return ''
    site = 'Agoda' if 'agoda' in u else 'Booking.com'
    return f'<a href="{E(u)}" class="btn-agoda" target="_blank" rel="sponsored noopener">Check prices on {site}</a>'

def tile(h, videos):
    pros = ''.join(f'<li>{E(p)}</li>' for p in h.get('pros') or [])
    cons = ''.join(f'<li>{E(c)}</li>' for c in h.get('cons') or [])
    loc = ', '.join(x for x in [h.get('area'), h.get('city')] if x)
    first = h['basis'].startswith(FIRST)
    img = (f'<div class="card-img" style="background-image:url(\'{E(h["photo"])}\')"><div class="card-badge">{E(h["badge"])}</div></div>'
           if h.get('photo') else
           f'<div class="card-img card-placeholder"><div class="card-badge">{E(h["badge"])}</div><div class="ph-name">{E(h["name"])}</div><div class="ph-city">{E(h["city"])}</div></div>')
    pc = ''
    if pros: pc += f'<div class="pros-section"><h4 class="section-title pros-title">{"Why we love it" if first else "What we have heard"}</h4><ul class="pros-list">{pros}</ul></div>'
    if cons: pc += f'<div class="cons-section"><h4 class="section-title cons-title">Good to know</h4><ul class="cons-list">{cons}</ul></div>'
    v = videos.get(h['name'])
    vid = yt.player(v[0], v[1], 'Watch our review') if v else ''
    return f'''<article class="hotel-card" id="{h['_id']}">
{img}
<div class="card-content">
<h3>{E(h['name'])}</h3>
<div class="card-location">📍 {E(loc)}</div>
<div class="stay-verification">✨ {E(h['basis'])}</div>
<div class="pros-cons-container">{pc}</div>
{vid}{btn(h)}
</div>
</article>'''

def row(h):
    loc = h.get('area') or h.get('city', '')
    return (f'<li class="also-row" id="{h["_id"]}"><div><strong>{E(h["name"])}</strong>'
            f'<span class="also-meta">{E(loc)} · {E(h["badge"])}</span></div>{btn(h)}</li>')

def build(rs, out=None):
    cfg = json.load(open(os.path.join(ROOT, '_tools', 'regions', rs + '.json'), encoding='utf-8'))
    videos = {k: tuple(v) for k, v in cfg.get('stay_videos', {}).items()}
    hs = [h for h in stays() if h['region'] in cfg['regions']]
    pin = cfg.get('pin', [])
    hs.sort(key=lambda h: (pin.index(h['name']) if h['name'] in pin else len(pin), rank(h), h['name']))
    seen = {}
    for h in hs:
        b = slug(h['name']); seen[b] = seen.get(b, 0) + 1
        h['_id'] = b if seen[b] == 1 else f"{b}-{seen[b]}"
    # cities in order of first appearance (pinned / we-stayed first)
    cities = []
    for h in hs:
        if h['city'] not in cities: cities.append(h['city'])
    areas = cfg.get('areas', [])
    def area_for(city):
        for a in areas:
            if a['name'].lower().startswith(city.lower().split(' ')[0]): return a
        return None
    pills = ''.join(f'<a class="city-pill" href="#in-{slug(c)}">{E(c)}</a>' for c in cities) if len(cities) > 1 else ''
    used = set()
    for c in cities:
        a = area_for(c)
        if a: used.add(a['name'])
    loose = [a for a in areas if a['name'] not in used]
    sections = ''
    if loose:
        sections += ('<section class="prose-block" id="areas"><h2>Which area should families stay in?</h2>'
                     + ''.join(f'<h3>{E(a["name"])}</h3><p>{a["text"]}</p>' for a in loose) + '</section>')
    sections += '<div id="stays">'
    for c in cities:
        ch = [h for h in hs if h['city'] == c]
        full = [h for h in ch if (h.get('pros') or h.get('cons'))]
        rest = [h for h in ch if h not in full]
        a = area_for(c)
        heading = E(a['name']) if a else f'Where to stay in {E(c)}'
        note = f'<p class="area-note">{a["text"]}</p>' if a else ''
        sections += f'<section class="city-block" id="in-{slug(c)}"><h2>{heading}</h2>{note}'
        if full: sections += '<div class="hotel-grid">' + '\n'.join(tile(h, videos) for h in full) + '</div>'
        if rest:
            sections += (f'<h3 class="also-title">{"Also on our list" if full else "On our list"} in {E(c)}</h3>'
                         f'<p class="also-sub">Not reviewed by us yet.</p><ul class="also-list">' + ''.join(row(h) for h in rest) + '</ul>')
        sections += '</section>'
    sections += '</div>'
    toc = []
    if loose: toc.append(('Which area', 'areas'))
    toc.append(('Where to stay', 'stays'))
    if cfg.get('food'): toc.append(('Veg food', 'veg-food'))
    if cfg.get('tips'): toc.append(('Tips', 'tips'))
    toc.append(('FAQs', 'faq'))
    toc_html = ('<nav class="wts-toc" aria-label="On this page"><span class="nav-lbl">On this page</span><div class="toc-links">'
                + ''.join(f'<a href="#{i}">{t}</a>' for t, i in toc) + '</div></nav>')
    pills_html = (f'<nav class="wts-pills" aria-label="Stays by city"><span class="nav-lbl">Stays by city</span><div class="pill-row">{pills}</div></nav>' if pills else '')
    food_tips = ''
    if cfg.get('food'): food_tips += f'<h3 id="veg-food">Pure-veg food near your stay</h3>{cfg["food"]}'
    if cfg.get('tips'): food_tips += f'<h3 id="tips">Our family\'s tips</h3>{cfg["tips"]}'
    if food_tips: food_tips = f'<section class="prose-block" id="food-tips"><h2>Veg food and our tips</h2>{food_tips}</section>'
    rel, seen_l = [], set()
    for src in (cfg.get('quick', ''), cfg.get('answer', ''), cfg.get('food', ''), cfg.get('tips', ''), cfg.get('related', '')):
        for href, txt in re.findall(r'<a href="([^"#][^"]*)"[^>]*>(.*?)</a>', src):
            if href.startswith('http') or href in seen_l or href in ('veg-dining.html', 'stays.html', 'blueprints.html'): continue
            seen_l.add(href); rel.append(f'<li><a href="{href}">{txt[:1].upper() + txt[1:]}</a></li>')
    if rel: food_tips += f'<section class="prose-block" id="plan"><h2>Plan the trip</h2><ul>{"".join(rel)}</ul></section>'
    faqs = ''.join(f'<details class="faq"><summary>{E(q["q"])}</summary><p>{q["a"]}</p></details>' for q in cfg['faqs'])
    strip = lambda t: re.sub(r'<[^>]+>', '', t)
    url = f"https://vegstroller.com/where-to-stay-{rs}.html"
    ld = [
      {"@context": "https://schema.org", "@type": "Article", "headline": cfg.get('page_h1') or cfg['h1'], "description": cfg['description'],
       "author": {"@type": "Person", "name": "Nishant Gupta", "url": "https://vegstroller.com/"},
       "publisher": {"@type": "Organization", "name": "VegStroller", "url": "https://vegstroller.com/"},
       "datePublished": cfg['published'], "dateModified": cfg['updated'], "mainEntityOfPage": url},
      {"@context": "https://schema.org", "@type": "ItemList", "name": cfg['h1'],
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": h['name'], "url": url + '#' + h['_id']} for i, h in enumerate(hs)]},
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q['q'], "acceptedAnswer": {"@type": "Answer", "text": strip(q['a'])}} for q in cfg['faqs']]},
      {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://vegstroller.com/"},
        {"@type": "ListItem", "position": 2, "name": "Luxury Stays", "item": "https://vegstroller.com/stays.html"},
        {"@type": "ListItem", "position": 3, "name": cfg['place'], "item": url}]}]
    ldjson = '\n'.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    tpl = open(os.path.join(ROOT, '_tools', 'where_to_stay_v2_template.html'), encoding='utf-8').read()
    page = (tpl.replace('{{TITLE}}', E(cfg['title'])).replace('{{DESCRIPTION}}', E(cfg['description']))
            .replace('{{CANONICAL}}', url).replace('{{LDJSON}}', ldjson).replace('{{H1}}', E(cfg.get('page_h1') or cfg['h1']))
            .replace('{{SCOPE}}', f'<p class="wts-scope">{cfg["scope_line"]}</p>' if cfg.get('scope_line') else '')
            .replace('{{PLACE}}', E(cfg['place'])).replace('{{UPDATED_TEXT}}', cfg['updated_text'])
            .replace('{{ANSWER}}', cfg['answer']).replace('{{PILLS}}', toc_html + pills_html).replace('{{SECTIONS}}', sections)
            .replace('{{FOODTIPS}}', food_tips).replace('{{FAQS}}', faqs).replace('{{COUNT}}', str(len(hs))))
    if 'yt-lite' in page.split('<body>', 1)[1]: page = yt.ensure_assets(page)
    out = out or os.path.join(ROOT, f'where-to-stay-{rs}.html')
    open(out, 'w', encoding='utf-8').write(page)
    print('built v2', rs, len(hs), 'stays ->', out)

if __name__ == '__main__':
    a = sys.argv[1:]
    out = a[a.index('--out') + 1] if '--out' in a else None
    build(a[0], out)
