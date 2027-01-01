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

SLUG = 'meghalaya-pure-veg-restaurants-blueprint.html'
URL = 'https://vegstroller.com/' + SLUG
TITLE = 'Pure Veg Restaurants in Meghalaya: Where Our Vegetarian Family Ate in Cherrapunji, Shillong and on the Road'
SEO_TITLE = 'Pure Veg Restaurants in Meghalaya: Cherrapunji, Shillong & Guwahati Road | VegStroller'
DESC = ('Where a pure-vegetarian family can eat in Meghalaya: the veg restaurants we tried in Cherrapunji (Sohra) and Shillong, '
        'what we ordered, stops on the Guwahati to Shillong road, and why dinner should be early in winter.')

faqs = [
    ("Is there pure vegetarian food in Cherrapunji?",
     "Yes. We ate at Orange Roots and Green Leaf, both pure veg. Orange Roots serves Indian thalis, combos and dosas; Green Leaf serves North Indian, South Indian and Chinese."),
    ("Where is Green Leaf in Cherrapunji?",
     "Green Leaf is right next to the Sohra police station, at the crossroads you reach when coming back from the Double Decker Living Root Bridge."),
    ("What time do restaurants close in Cherrapunji?",
     "In December most restaurants in Sohra close by 7:30 to 8 pm, because the sun sets around 4:30 pm. Plan an early dinner."),
    ("Where can vegetarians eat in Shillong?",
     "Police Bazaar has several pure-veg options. We tried Delhi Mishtan Bhandar, a sweet, chaat and snack shop; the jalebi was the highlight. Shreem Snacks & Restaurant, just ahead, is another pure-veg option."),
    ("Is there a pure veg restaurant between Guwahati and Shillong?",
     "Yes. Jiva Veg on the Guwahati to Shillong road comes highly recommended, though we haven't eaten there ourselves. Satviq by Swad East (with Jain food) and Dijon are other pure-veg options on the same road. Avoid Sardarji Da Dhaba if you want a fully pure-veg place: it also serves non-veg."),
    ("Is there a pure veg restaurant between Shillong and Cherrapunji?",
     "Cloud Country is a pure-veg place on the road from Shillong to Sohra, and Extra Butter is a pure-veg restaurant on the Shillong side of the drive. We saw them on the way but didn't eat there."),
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
<p><strong>Short answer:</strong> yes, a pure-vegetarian family can eat well in Meghalaya. In Cherrapunji (Sohra) we ate at <strong>Orange Roots</strong> and <strong>Green Leaf</strong>; in Shillong, <strong>Police Bazaar</strong> has several veg places; and on the drive up from Guwahati, try <strong>Jiva Veg</strong>, <strong>Satviq by Swad East</strong> or <strong>Dijon</strong>. One thing to plan for: in December the sun sets around 4:30 pm and most restaurants in Sohra close by <strong>7:30 to 8 pm</strong>, so eat dinner early. We're travelling through Meghalaya as a family this December and will keep adding to this list.</p>
</div>
<div class="meg-series" style="border:1px solid rgba(168,134,42,0.4);border-radius:10px;padding:14px 18px;margin:22px 0;">
<p style="margin:0 0 6px;"><strong>Our Meghalaya guides:</strong></p>
<ul style="margin:0;padding-left:20px;"><li><a href="meghalaya-family-itinerary-blueprint.html" style="color:var(--gold);font-weight:600;">Family itinerary: what to do and skip</a></li><li><a href="meghalaya-in-december-blueprint.html" style="color:var(--gold);font-weight:600;">Meghalaya in December: what to expect</a></li><li><a href="where-to-stay-meghalaya.html" style="color:var(--gold);font-weight:600;">Where to stay in Meghalaya: our 5 stays</a></li><li><a href="veg-dining.html" style="color:var(--gold);font-weight:600;">Veg Dining list (Meghalaya section)</a></li></ul>
</div>


<h2 id="at-a-glance">At a glance</h2>
<div class="table-scroll" style="overflow-x:auto;">
<table>
<thead><tr><th>Restaurant</th><th>Where</th><th>Food</th><th>Our take</th></tr></thead>
<tbody>
<tr><td><strong>Orange Roots</strong></td><td>Cherrapunji (Sohra)</td><td>Thalis, combos, dosas, snacks</td><td>We ate here</td></tr>
<tr><td><strong>Green Leaf</strong></td><td>Near Sohra police station</td><td>North Indian, South Indian, Chinese</td><td>We ate here</td></tr>
<tr><td><strong>Delhi Mishtan Bhandar</strong></td><td>Police Bazaar, Shillong</td><td>Sweets, chaat, snacks</td><td>We ate here</td></tr>
<tr><td><strong>Jiva Veg</strong></td><td>Guwahati–Shillong road</td><td>Pure veg restaurant</td><td>Highly recommended (not tried yet)</td></tr>
<tr><td><strong>Satviq by Swad East</strong></td><td>Food court just after the first toll plaza (left side, towards Shillong)</td><td>Pure veg and Jain</td><td>On our list</td></tr>
<tr><td><strong>Dijon</strong></td><td>Guwahati–Shillong road</td><td>Pure veg</td><td>On our list</td></tr>
<tr><td><strong>Sardarji Da Dhaba</strong></td><td>Guwahati–Shillong road</td><td>Separate veg section; serves non-veg too</td><td>We ate here: 2.75/5</td></tr>
<tr><td><strong>Shreem Snacks</strong></td><td>Police Bazaar, Shillong</td><td>Thalis, North Indian, Chinese, snacks</td><td>Spotted</td></tr>
<tr><td><strong>Extra Butter</strong></td><td>Near Shillong</td><td>Pure veg</td><td>Seen on the way</td></tr>
<tr><td><strong>Cloud Country</strong></td><td>Shillong–Sohra road</td><td>Pure veg</td><td>Seen on the way</td></tr>
</tbody>
</table>
</div>

<h2 id="cherrapunji">Cherrapunji (Sohra)</h2>

<h3 id="orange-roots">Orange Roots: thalis, combos and dosas</h3>
<figure style="margin:24px auto;max-width:600px;text-align:center;">
<img src="images/blueprints/meghalaya-orange-roots.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Orange Roots pure vegetarian restaurant entrance, Cherrapunji, Meghalaya">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Orange Roots, decorated for Christmas.</figcaption>
</figure>
<p>Orange Roots is a clean, bright pure-veg restaurant on the Sohra–Shella Road, run mostly by women staff. We ordered a <strong>paneer, roti and dal combo</strong>, a <strong>rajma, roti and dal combo</strong>, a <strong>cheese masala dosa</strong> and a <strong>butter masala dosa</strong>. All four were good. The menu changes through the day:</p>
<table>
<thead><tr><th>When</th><th>What's on</th></tr></thead>
<tbody>
<tr><td><strong>Lunch</strong></td><td>Thali combos</td></tr>
<tr><td><strong>Late lunch</strong></td><td>Thalis and dosas</td></tr>
<tr><td><strong>6 to 6:30 pm</strong></td><td>Evening snacks: pakoda, sandwiches, tea and coffee</td></tr>
<tr><td><strong>Dinner</strong></td><td>A la carte</td></tr>
</tbody>
</table>
<p>These are the timings we saw in December; check on the day.</p>

<h3 id="greenleaf">Green Leaf: North Indian, South Indian and Chinese</h3>
<p>Green Leaf was our other regular in Sohra for lunch and dinner, and it serves breakfast too. It's easy to find: right next to the <strong>Sohra police station</strong>, at the crossroads you reach when coming back from the <strong>Double Decker Living Root Bridge</strong> (see <a href="meghalaya-family-itinerary-blueprint.html">our Meghalaya itinerary</a>). The interior is cosy, with good vibes, and the wider menu is handy when the kids want a break from thalis. We had <strong>manchow soup</strong> and <strong>sweet corn soup</strong> (perfect in the cold), then <strong>Hakka noodles</strong>, <strong>Manchurian</strong> and <strong>French fries</strong>.</p>
<figure style="margin:24px auto;max-width:420px;text-align:center;">
<img src="images/blueprints/meghalaya-green-leaf.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Green Leaf pure vegetarian restaurant near Sohra police station, Cherrapunji">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Green Leaf, next to the Sohra police station.</figcaption>
</figure>
<p><strong>Washrooms:</strong> we used both. Green Leaf's was very neat and clean. Orange Roots' was good too; it was being cleaned when we went in.</p>
<p><strong>Egg and Jain food:</strong> neither Orange Roots nor Green Leaf serves egg. We believe both can make Jain food on request, but we didn't try it, so ask when you order.</p>

<h2 id="shillong">Shillong</h2>
<figure style="margin:24px auto;max-width:380px;text-align:center;">
<img src="images/blueprints/meghalaya-shillong-christmas-lights.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Christmas angel lights over Police Bazaar, Shillong">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Police Bazaar during Christmas week.</figcaption>
</figure>

<h3 id="delhi-mishtan-bhandar">Delhi Mishtan Bhandar, Police Bazaar</h3>
<figure style="margin:24px auto;max-width:600px;text-align:center;">
<img src="images/blueprints/meghalaya-delhi-mishtan-bhandar.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Delhi Mishtan Bhandar sweet and chaat shop, Police Bazaar, Shillong">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Delhi Mishtan Bhandar on Christmas evening.</figcaption>
</figure>
<p>A sweet shop, chaat counter and snack place in one. We went on the evening of 25 December and it was packed; we ate standing outside, though there is seating inside. Here's what we thought:</p>
<ul>
<li><strong>Jalebi:</strong> really yummy. Our pick, and the one thing we'd tell everyone to try.</li>
<li><strong>Pani puri:</strong> okay; the puris weren't very fresh.</li>
<li><strong>Dahi bhalla and raj kachori (katori chaat):</strong> average; the tamarind chutney was too sweet for us.</li>
</ul>
<p>The menu also has pav bhaji, dosas and other snacks. A few more veg restaurants sit just ahead on the same Police Bazaar road, so you have choices if it's full.</p>
<figure style="margin:24px auto;max-width:380px;text-align:center;">
<img src="images/blueprints/meghalaya-jalebi.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Hot jalebi from Delhi Mishtan Bhandar, Shillong">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">The jalebi: order this.</figcaption>
</figure>

<h3 id="shreem-snacks">Shreem Snacks &amp; Restaurant, Police Bazaar</h3>
<p>Just ahead of Delhi Mishtan Bhandar, in Radharani Building, we spotted <strong>Shreem Snacks &amp; Restaurant</strong>, another pure-veg place. It does all-day dining from 8:30 am, with veg thalis, chole bhature, puri bhaji, pav bhaji, momos, North Indian, Chinese and chai. We didn't eat here, but it's handy if Delhi Mishtan Bhandar is too crowded.</p>
<figure style="margin:24px auto;max-width:360px;text-align:center;">
<img src="images/blueprints/meghalaya-shreem-snacks.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Shreem Snacks and Restaurant pure veg menu board, Police Bazaar, Shillong">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Shreem Snacks' menu board.</figcaption>
</figure>

<h2 id="on-the-road">On the road</h2>

<h3 id="guwahati-shillong">Guwahati to Shillong</h3>
<ul>
<li><strong>Jiva Veg:</strong> comes highly recommended. We haven't eaten here yet, but saw it on the drive and it's the first place we'd try next time.</li>
<li><strong>Satviq by Swad East:</strong> pure veg, with Jain food too, so a good stop for Jain families. Easy to find: driving from Guwahati to Shillong, it's on your left just after the first toll plaza, inside a food court.</li>
<li><strong>Dijon:</strong> another pure-veg restaurant on the highway.</li>
<li><strong>Sardarji Da Dhaba:</strong> we had lunch here on the way back to Guwahati, and it was very average (2.75/5). It is <strong>not a fully pure-veg place</strong>: the non-veg section is inside, and a separate pure-veg section with its own kitchen is outside. The veg kitchen didn't look very hygienic and the food was just okay. We'd pick one of the places above instead.</li>
</ul>

<h3 id="sohra-shillong">Shillong to Sohra</h3>
<p><strong>Cloud Country</strong> is a pure-veg restaurant on the road between Shillong and Sohra, and <strong>Extra Butter</strong> is another near Shillong, about 40 km before Sohra. We saw them while driving but didn't eat there, so treat them as leads.</p>

<h2 id="tips">Our family's tips for veg food in Meghalaya</h2>
<ul>
<li><strong>Eat dinner early in Sohra.</strong> In December the sun sets around 4:30 pm and most restaurants close by 7:30 to 8 pm.</li>
<li><strong>Use the 6 pm snack window</strong> at Orange Roots if you're back late from sightseeing.</li>
<li><strong>Order hot soups</strong> in the evenings; it gets cold quickly once the sun goes down.</li>
<li><strong>Go early to Police Bazaar</strong> during the holidays; it fills up by evening.</li>
<li><strong>Carry a snack bag</strong> for long sightseeing days, especially with fussy eaters.</li>
<li><strong>Need a clean washroom stop in Sohra?</strong> Green Leaf and Orange Roots both had good ones.</li>
<li><strong>Ask before you order</strong> anywhere not on this list: most eateries in Meghalaya serve meat.</li>
</ul>

<h2 id="faq">Frequently asked questions</h2>
{faq_html}
</div>
<div class="cta-banner">
            <h2 id="more">Explore More</h2>
            <p>Looking for more pure-veg restaurants and family trip blueprints?</p>
            <div style="display: flex; gap: 15px; justify-content: center; flex-wrap: wrap; margin-top: 20px;">
                <a href="meghalaya-family-itinerary-blueprint.html" class="btn-gold">Meghalaya itinerary</a>
                <a href="meghalaya-in-december-blueprint.html" class="btn-gold">Meghalaya in December</a>
                <a href="veg-dining.html" class="btn-gold">Veg Dining list</a>
                <a href="blueprints.html" class="btn-gold" style="background: transparent; border: 2px solid var(--gold); color: var(--gold);">Back to Blueprints</a>
            </div>
        </div>
'''
page = head + styles_to_header + '<div class="article-container">' + body + footer + '</body>\n</html>\n'
page = yt.ensure_assets(page)
open(SITE + SLUG, 'w').write(page)
print('ok', len(page))
