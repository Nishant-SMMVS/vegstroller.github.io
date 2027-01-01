import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE) + '/'
sys.path.insert(0, HERE)
import yt

# Same template as the Statue of Unity articles (daman-blueprint style)
tpl = open(SITE + 'statue-of-unity-tickets-blueprint.html').read()
head_top = tpl.split('<title>')[0]
styles_to_header = '<link rel="preconnect"' + tpl.split('<link rel="preconnect"', 1)[1].split('<div class="article-container">')[0]
footer = tpl.split('Back to Blueprints</a>\n            </div>\n        </div>\n', 1)[1].split('</body>')[0]

SLUG = 'meghalaya-in-december-blueprint.html'
URL = 'https://vegstroller.com/' + SLUG
TITLE = 'Meghalaya in December with Family: What to Expect (Weather, Waterfalls, Timings & Tips)'
SEO_TITLE = 'Meghalaya in December with Kids: Weather, Waterfalls & Tips | VegStroller'
DESC = ('Visiting Meghalaya in December with family? Sunset at 4:30 pm, early-closing restaurants, low waterfalls but great swimming, '
        'day and night temperatures, cash-only tickets and which mobile network works, from our family trip.')

faqs = [
    ("Is December a good time to visit Meghalaya?",
     "Yes, if you plan for short days. Days are sunny and pleasant, and many waterfall pools are good for swimming, but the sun sets around 4:30 pm and the big waterfalls have little water."),
    ("What time is sunset in Meghalaya in December?",
     "Around 4:30 pm, with sunrise around 5:45 to 6 am. Most restaurants in Sohra close by 7:30 to 8 pm."),
    ("Is Meghalaya green in December?",
     "Less than you might expect. With no rain, the hills and valleys are partly brown and bare. The very green views in most photos and videos are from the monsoon months."),
    ("Are the waterfalls dry in December?",
     "Many have very little water. Seven Sisters Falls was completely dry when we visited in late December. Several falls still have enough water for swimming in their pools."),
    ("How cold is Cherrapunji in December?",
     "In late December nights in Sohra were around 10 to 12°C. Days were warm enough for a T-shirt, but it gets cold quickly after 4:30 pm."),
    ("Can you pay by UPI at Meghalaya tourist spots?",
     "Not reliably. We paid cash for entry tickets and life jackets almost everywhere, because the network is patchy."),
    ("Which mobile network works best in Cherrapunji?",
     "Airtel worked fine for us. Jio was intermittent, and Vodafone was very poor in Sohra."),
]

article_ld = {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
              "author": {"@type": "Person", "name": "Nishant Gupta", "url": "https://vegstroller.com/"},
              "publisher": {"@type": "Organization", "name": "VegStroller", "url": "https://vegstroller.com/"},
              "datePublished": "2026-12-26", "dateModified": "2026-12-26", "mainEntityOfPage": URL}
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
        + ld(article_ld) + '\n' + ld(crumb_ld) + '\n' + ld(faq_ld) + '\n')

N = 'target="_blank" rel="noopener"'
faq_html = '\n'.join(f'<h3>{E(q)}</h3>\n<p>{E(a)}</p>' for q, a in faqs)

body = f'''
    <div class="meta-info">By Nishant Gupta &bull; December 2026 &bull; 5 min read</div>
    <h1 class="article-title">{E(TITLE)}</h1>
    <div class="article-content">

<div class="callout-box">
<p><strong>Short answer:</strong> December is a lovely time for a family trip to Meghalaya, as long as you plan around the <strong>short days</strong>. The sun sets around <strong>4:30 pm</strong> and restaurants in Sohra close by <strong>7:30 to 8 pm</strong>, so start by 7:30 am, eat early and carry cash. The big waterfalls are low (Seven Sisters was completely dry for us) and the hills are browner than on Instagram, but there are plenty of pools for a swim, so pack swimwear. We travelled with our two girls from 22 to 31 December 2026.</p>
</div>
<div class="meg-series" style="border:1px solid rgba(168,134,42,0.4);border-radius:10px;padding:14px 18px;margin:22px 0;">
<p style="margin:0 0 6px;"><strong>Our Meghalaya guides:</strong></p>
<ul style="margin:0;padding-left:20px;"><li><a href="meghalaya-family-itinerary-blueprint.html" style="color:var(--gold);font-weight:600;">Family itinerary: what to do and skip</a></li><li><a href="meghalaya-pure-veg-restaurants-blueprint.html" style="color:var(--gold);font-weight:600;">Pure veg restaurants in Meghalaya</a></li><li><a href="where-to-stay-meghalaya.html" style="color:var(--gold);font-weight:600;">Where to stay in Meghalaya: our 5 stays</a></li><li><a href="veg-dining.html" style="color:var(--gold);font-weight:600;">Veg Dining list (Meghalaya section)</a></li></ul>
</div>


<h2 id="at-a-glance">At a glance: Meghalaya in late December</h2>
<table>
<tbody>
<tr><td><strong>Sunrise / sunset</strong></td><td>About 5:45–6 am / 4:30 pm</td></tr>
<tr><td><strong>Restaurants close</strong></td><td>By 7:30–8 pm in Sohra</td></tr>
<tr><td><strong>Temperature (Sohra)</strong></td><td>T-shirt weather by day; 10–12°C at night</td></tr>
<tr><td><strong>Waterfalls</strong></td><td>Low water; some dry, many still good for a swim</td></tr>
<tr><td><strong>Views</strong></td><td>Dry season: brown, partly bare hills, not monsoon green</td></tr>
<tr><td><strong>Entry tickets</strong></td><td>About ₹50–100 per adult, ₹20–50 per child; cash only</td></tr>
<tr><td><strong>Mobile network</strong></td><td>Airtel fine; Jio patchy; Vodafone very poor in Sohra</td></tr>
</tbody>
</table>

<h2 id="short-days">The days are short: plan around a 4:30 pm sunset</h2>
<p>This is the one thing that shapes your whole day. It gets dark by about 4:30 pm, sightseeing more or less ends with the light, and almost every restaurant in Sohra shuts by 7:30 to 8 pm.</p>
<ul>
<li><strong>Start early.</strong> Sunrise is around 5:45 to 6 am. Aim to leave by <strong>7:30 am</strong> to get the most out of the daylight.</li>
<li><strong>Don't stop for a long lunch.</strong> Carry snacks and a packed lunch and eat on the way, so you don't lose daylight.</li>
<li><strong>Eat dinner early.</strong> Head out for dinner soon after you're back. See where we ate: <a href="meghalaya-pure-veg-restaurants-blueprint.html">pure veg restaurants in Meghalaya</a>.</li>
</ul>

<h2 id="waterfalls">Waterfalls in December: low water, but still worth it</h2>
<p>Don't expect the waterfalls at their best in December. In the last week of the month, <strong>Seven Sisters Falls was completely dry</strong>, without a trace of water, and many other falls had only a thin flow. If thundering waterfalls are the main reason for your trip, the months after the monsoon are a better bet.</p>
<p>The upside: the pools at the bottom of many falls are calm and clear, and great for a swim.</p>
<figure style="margin:24px auto;max-width:420px;text-align:center;">
<img src="images/blueprints/meghalaya-elephant-falls.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Elephant Falls in Shillong with low water in December">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Elephant Falls, Shillong, in late December: a gentle flow, not a roar.</figcaption>
</figure>

<h2 id="greenery">Don't expect monsoon-green valleys</h2>
<p>The lush green valleys you see on Instagram and YouTube are shot in and after the monsoon. December is dry, with no rain, so the valleys and viewpoints are partly covered in trees and partly bare: <strong>brown mountains and not-so-green hilltops</strong>. The views are still big and beautiful, just set your expectations, especially if the kids have seen the green videos.</p>
<figure style="margin:24px auto;max-width:420px;text-align:center;">
<img src="images/blueprints/meghalaya-dry-valley.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Meghalaya valley view in December, partly green and partly dry">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">A valley near Sohra in late December: green in patches, browner than the photos you see online.</figcaption>
</figure>

<h2 id="swimming">Pack swimwear: pools and lagoons are everywhere</h2>
<p>In Meghalaya you're rarely more than 30 minutes to an hour from a waterfall pool or a lagoon where you can take a dip. Our kids absolutely loved it, and so did we; it's wonderfully refreshing.</p>
<ul>
<li><strong>Keep swimwear handy</strong> in the car every day, along with a towel and a change of clothes.</li>
<li><strong>Swim around noon,</strong> when the sun is strongest, so the water feels less cold.</li>
<li><strong>Expect a trek.</strong> Reaching the pool usually means a long walk down, and the same climb back up after your swim. Plan your energy, especially with kids and grandparents.</li>
<li><strong>Life jackets</strong> are available to rent at the swimming spots, and there are changing rooms.</li>
</ul>

<h2 id="weather">Weather: warm days, cold evenings</h2>
<p>We stayed in Sohra from 22 to 25 December. Nights were chilly, around <strong>10 to 12°C</strong>. Days were pleasant: I walked around in a T-shirt, and our girls wore a light jacket, sometimes not even that.</p>
<p>Keep jackets and warm layers in the car anyway. Once the sun goes down at 4:30 pm, the temperature drops quickly.</p>

<h2 id="sohra-waterfalls">Pick your waterfalls in Sohra</h2>
<p>Sohra (Cherrapunji) has more waterfalls than you can fit into a short trip, so choose a few (see <a href="meghalaya-family-itinerary-blueprint.html">our family itinerary</a> for what we did and skipped). <strong>Nohkalikai Falls</strong> is the one most people recommend; we didn't get time for it. We went to <strong>Lyngksiar Falls</strong>, which was good enough for us. It's one of the easiest falls to reach, with a simple walk and only about 100 to 200 steps down, so it works with senior parents too. Dip your feet or swim with a rented life jacket.</p>

<h2 id="tickets">Entry tickets: carry cash</h2>
<p>Almost every spot has an entry ticket: about <strong>₹50 or ₹100 per adult</strong> and <strong>₹20 to ₹50 per child</strong>. Life jacket rental is extra. We paid <strong>cash</strong> almost everywhere, because Google Pay and other UPI apps often don't work with the weak network. Carry plenty of small notes.</p>

<h2 id="network">Mobile network: which SIM works</h2>
<ul>
<li><strong>Airtel:</strong> worked fine for us.</li>
<li><strong>Jio:</strong> intermittent.</li>
<li><strong>Vodafone:</strong> very poor, especially in Sohra.</li>
</ul>
<p>Download offline maps before you head out for the day.</p>

<h2 id="tips">Our family's checklist for Meghalaya in December</h2>
<ul>
<li>Leave by 7:30 am; be done with sightseeing by 4:30 pm.</li>
<li>Pack lunch and snacks for the car; have an early dinner.</li>
<li>Swimwear, towels and a change of clothes in the car every day.</li>
<li>Light layers for the day, warm jackets for the evening.</li>
<li>Cash in small notes for tickets and life jackets.</li>
<li>An Airtel SIM, or at least offline maps.</li>
<li>Comfortable shoes with a good grip for the treks down to the falls.</li>
</ul>

<h2 id="faq">Frequently asked questions</h2>
{faq_html}
</div>
<div class="cta-banner">
            <h2 id="more">Explore More</h2>
            <p>Planning your Meghalaya food stops?</p>
            <div style="display: flex; gap: 15px; justify-content: center; flex-wrap: wrap; margin-top: 20px;">
                <a href="meghalaya-family-itinerary-blueprint.html" class="btn-gold">Meghalaya itinerary</a>
                <a href="meghalaya-pure-veg-restaurants-blueprint.html" class="btn-gold">Pure veg food in Meghalaya</a>
                <a href="blueprints.html" class="btn-gold" style="background: transparent; border: 2px solid var(--gold); color: var(--gold);">Back to Blueprints</a>
            </div>
        </div>
'''
page = head + styles_to_header + '<div class="article-container">' + body + footer + '</body>\n</html>\n'
page = yt.ensure_assets(page)
open(SITE + SLUG, 'w').write(page)
print('ok', len(page))
