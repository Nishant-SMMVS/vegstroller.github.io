import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE) + '/'
sys.path.insert(0, HERE)
import yt

# Reuse the head, styles, header and footer of the Statue of Unity tickets article (same template as daman-blueprint.html)
tpl = open(SITE + 'statue-of-unity-tickets-blueprint.html').read()
head_top = tpl.split('<title>')[0]
styles_to_header = '<link rel="preconnect"' + tpl.split('<link rel="preconnect"', 1)[1].split('<div class="article-container">')[0]
footer = tpl.split('Back to Blueprints</a>\n            </div>\n        </div>\n', 1)[1].split('</body>')[0]

SLUG = 'statue-of-unity-laser-show-blueprint.html'
URL = 'https://vegstroller.com/' + SLUG
TITLE = 'Statue of Unity Laser Show: SOU Campus or Helipad? Timings & Family Tips (2027)'
SEO_TITLE = 'Statue of Unity Laser Show: Campus or Helipad? (2027) | VegStroller'
DESC = ('Is the Statue of Unity laser show free, and should you pick the SOU campus or the Helipad? '
        'How to add it to your ticket, timings, seating and getting back, from our family evening at the show.')
IMG = 'https://vegstroller.com/images/blueprints/statue-of-unity-from-below.jpg'

faqs = [
    ("Is the Statue of Unity laser show free?", "Yes, with any Statue of Unity ticket, but you must add it to your cart when you book on soutickets.in. There's no separate show ticket to buy."),
    ("Which is better for the laser show, the SOU campus or the Helipad?", "The campus, near the statue, is said to give the clearer view, but its slots sell out first. We watched from the Helipad and still loved it."),
    ("What time does the Statue of Unity laser show start?", "Currently 7:15 to 7:45 pm, with last entry at 7 pm. Timings change with sunset, so summer and winter times differ; cross-check on the official website before you plan."),
    ("How long is the laser show?", "About 30 minutes; it currently runs from 7:15 to 7:45 pm."),
    ("Is there a laser show on Monday?", "No. The statue and the show are closed on Mondays."),
    ("Is the laser show good for senior citizens?", "Yes. There are chairs and stone slabs to sit on and no steps at the Helipad, so grandparents can watch comfortably."),
]

article_ld = {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
              "author": {"@type": "Person", "name": "Nishant Gupta", "url": "https://vegstroller.com/"},
              "publisher": {"@type": "Organization", "name": "VegStroller", "url": "https://vegstroller.com/"},
              "datePublished": "2027-01-02", "dateModified": "2027-01-02", "mainEntityOfPage": URL, "image": IMG}
crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://vegstroller.com/"},
    {"@type": "ListItem", "position": 2, "name": "Blueprints", "item": "https://vegstroller.com/blueprints.html"},
    {"@type": "ListItem", "position": 3, "name": TITLE, "item": URL}]}
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def ld(o):
    return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + '</script>'

E = lambda s: s.replace('&', '&amp;')
head = (head_top +
        f'<title>{E(SEO_TITLE)}</title>\n'
        f'<meta name="description" content="{E(DESC)}">\n'
        f'<link rel="canonical" href="{URL}">\n'
        f'<meta property="og:title" content="{E(TITLE)}">\n'
        f'<meta property="og:description" content="{E(DESC)}">\n'
        f'<meta property="og:url" content="{URL}">\n'
        '<meta property="og:type" content="article">\n'
        f'<meta property="og:image" content="{IMG}">\n'
        + ld(article_ld) + '\n' + ld(crumb_ld) + '\n' + ld(faq_ld) + '\n')

S = 'target="_blank" rel="sponsored noopener"'
N = 'target="_blank" rel="noopener"'
faq_html = '\n'.join(f'<h3>{E(q)}</h3>\n<p>{E(a)}</p>' for q, a in faqs)

body = f"""
    <div class="meta-info">By Nishant Gupta &bull; Updated January 2027 &bull; 3 min read</div>
    <h1 class="article-title">{E(TITLE)}</h1>
    <div class="article-content">
<p style="font-size:13px;color:#7A7A7A;"><em>Some links are affiliate links; booking through them costs you nothing extra.</em></p>

<div class="callout-box">
<p><strong>Short answer:</strong> the laser show is free with any Statue of Unity ticket, but only if you add it to your cart when you book on <a href="https://www.soutickets.in" {N}>soutickets.in</a>. Pick the <strong>SOU campus</strong> if you can get a slot, as it's said to give the clearer view; the <strong>Helipad</strong> is a good backup, and it's where we watched. This is from our family trip in September 2023; the booking steps were re-checked in January 2027.</p>
</div>
<p>&#9654; <strong>Prefer watching?</strong> <a href="#video">Jump to our campus vs Helipad video</a>.</p>

<h2 id="free">Is the Statue of Unity laser show free?</h2>
<p>Yes. There's no separate ticket to buy: when you book your statue ticket on soutickets.in, add the laser show to the same cart and choose your venue, the SOU campus or the Helipad. Do it early, because campus slots sell out first. Ignore private sites that sell the show as a separate paid ticket. More on booking in our <a href="statue-of-unity-tickets-blueprint.html">Statue of Unity tickets guide</a>.</p>

<h2 id="campus-or-helipad">SOU campus or Helipad: which is better for families?</h2>
<div style="overflow-x:auto;">
<table>
<thead><tr><th></th><th>SOU campus</th><th>Helipad</th></tr></thead>
<tbody>
<tr><td><strong>Slots</strong></td><td>Sell out first (we missed out)</td><td>Easier to get</td></tr>
<tr><td><strong>View of the statue</strong></td><td>Closer and clearer, from what others told us</td><td>Good; we loved it</td></tr>
<tr><td><strong>Plan your day</strong></td><td>End your sightseeing back at the statue by evening</td><td>See the Valley of Flowers, Unity Glow Garden and nearby sights first, then come here</td></tr>
<tr><td><strong>Getting back</strong></td><td>Free shuttle bus or auto</td><td>Free shuttle bus or auto (we took the shuttle to Ramada circle, then an auto to our hotel)</td></tr>
</tbody>
</table>
</div>
<p>Our pick is the campus, if you can get a slot. We haven't watched from there ourselves, so this is based on what other visitors told us. The Helipad was still a great experience, and the kids and grandparents enjoyed it.</p>

<h2 id="timings">What time does the show start, and how long is it?</h2>
<p>The show currently runs from <strong>7:15 to 7:45 pm</strong>, with <strong>last entry at 7 pm</strong>. Timings shift with sunset, so summer and winter times differ: cross-check on the official website before you plan your evening. There's no show on Mondays, when the statue is closed.</p>

<h2 id="tips">Our family's tips for the evening</h2>
<ul>
<li><strong>Arrive by 6:45 pm.</strong> Last entry is at 7 pm, seats aren't numbered, and the front fills up fast.</li>
<li><strong>Seating is easy for grandparents.</strong> There are chairs and stone slabs to sit on, and no steps at the Helipad.</li>
<li><strong>Carry a jacket in winter</strong> and mosquito repellent for younger children; it can get buggy after dark.</li>
<li><strong>Buy snacks and water there.</strong> Vendors sell bhel and other light snacks, and water bottles.</li>
<li><strong>Getting around is easy.</strong> Free shuttle buses and autos run between the attractions. After the show, we took the shuttle to Ramada circle and an auto from there to our hotel.</li>
</ul>

<h2 id="video">Watch: SOU campus vs Helipad</h2>
{yt.player("Kb8-bC7hasM", "SOU Projection Mapping - SOU Campus vs Helipad - Which is Better")}

<h2 id="where-to-stay">Where should a family stay?</h2>
<ul>
<li><strong><a href="where-to-stay-gujarat.html#hotel-brg-budget-stay">Hotel BRG Budget Stay</a></strong> (we stayed): a clean 3-star vegetarian hotel, 15 to 20 minutes from the statue. Reception calls autos for you.</li>
<li><strong><a href="https://www.booking.com/hotel/in/vivanta-ekta-nagar.html" {S}>Vivanta Ekta Nagar</a></strong> and <strong><a href="https://www.booking.com/hotel/in/the-fern-sardar-sarovar-resort-kevadiya-gujarat.html" {S}>The Fern Sardar Sarovar Resort</a></strong> (on our list): luxury.</li>
<li><strong><a href="https://www.booking.com/hotel/in/ramada-encore-by-wyndham-statue-of-unity.html" {S}>Ramada Encore by Wyndham Statue of Unity</a></strong>, <strong><a href="https://www.booking.com/hotel/in/galaxysou.html" {S}>Fortune Statue of Unity</a></strong> and <strong><a href="https://www.booking.com/hotel/in/ginger-ekta-nagar.html" {S}>Ginger Ekta Nagar</a></strong> (on our list).</li>
</ul>
<div class="callout-box">
<p>👉 <strong>Full stay guide:</strong> <em>read <a href="where-to-stay-gujarat.html"><strong>Where to Stay near Statue of Unity &amp; Vadodara with Family</strong></a>.</em></p>
</div>

<h2 id="faq">Frequently asked questions</h2>
{faq_html}

<p><strong>Plan the rest of your trip:</strong> <a href="statue-of-unity-tickets-blueprint.html">Statue of Unity tickets</a> &middot; <a href="statue-of-unity-itinerary-blueprint.html">2-day itinerary with kids</a> &middot; <a href="statue-of-unity-tips-blueprint.html">12 tips for families</a></p>
</div>
<div class="cta-banner">
            <h2 id="more">Explore More</h2>
            <p>Looking for family-friendly hotels with easy vegetarian food, or more trip blueprints?</p>
            <div style="display: flex; gap: 15px; justify-content: center; flex-wrap: wrap; margin-top: 20px;">
                <a href="where-to-stay-gujarat.html" class="btn-gold">Stays near Statue of Unity</a>
                <a href="blueprints.html" class="btn-gold" style="background: transparent; border: 2px solid var(--gold); color: var(--gold);">Back to Blueprints</a>
            </div>
        </div>
"""
page = head + styles_to_header + '<div class="article-container">' + body + footer + '</body>\n</html>\n'
page = yt.ensure_assets(page)
open(SITE + SLUG, 'w').write(page)
print('ok', len(page))
