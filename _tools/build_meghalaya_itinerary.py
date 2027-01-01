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

SLUG = 'meghalaya-family-itinerary-blueprint.html'
URL = 'https://vegstroller.com/' + SLUG
TITLE = 'Meghalaya Family Itinerary: Shillong & Cherrapunji with Kids and Grandparents (What to Do, What to Skip)'
SEO_TITLE = 'Meghalaya Itinerary with Kids & Seniors: What to Do and Skip | VegStroller'
DESC = ('Our family\'s honest Meghalaya itinerary: Umiam Lake, the Double Decker Living Root Bridge (about 3,500 steps each way), '
        'caves and swimming at waterfalls around Cherrapunji, what suits kids and senior citizens, and what to skip.')

faqs = [
    ("How many steps are there to the Double Decker Living Root Bridge?",
     "About 3,500 steep steps down and the same back up, plus walking between the bridges. We clocked around 14,000 steps that day."),
    ("Can senior citizens visit the Double Decker Living Root Bridge?",
     "Not if they have knee problems. The trek is almost entirely on steep steps. Umiam Lake is a much easier option with no steps at all."),
    ("Is a guide needed for the Double Decker root bridge?",
     "No, it's optional. If you hire one (ours charged about ₹1,000), first check that they can explain things well in Hindi or English. Otherwise you can follow a larger group on the trail."),
    ("Is Rainbow Falls worth it?",
     "We don't recommend it for families. The extra trek beyond the Double Decker bridge is very steep, and very few people go."),
    ("Which places in Meghalaya are easy for senior citizens?",
     "Umiam Lake is the easiest: no climbing or steps. Lyngksiar Falls is also easy, with a simple walk and only about 100 to 200 steps down. Mawphlang Sacred Forest is a gentle walk too. The steep treks to the root bridges and waterfall pools are best left out for anyone with knee trouble."),
    ("How long is the Wahkhen bamboo trek to U Mawryngkhang?",
     "About 5 km in total, roughly 1.5 hours each way. It took our family from 12:45 pm to 4 pm, including rest at the two viewpoints. It's mostly bamboo walkways with some stone stairs, so it suits kids and seniors who can manage steps."),
    ("Is Mawphlang Sacred Forest worth visiting with kids?",
     "Yes. The guided half trek takes about an hour and the walk is very gentle, so it suits kids and senior parents. A ₹350 guide fee is included in the ticket. Our kids got a little bored with the explanations, so keep it short for younger ones."),
    ("Is Elephant Falls in Shillong worth visiting?",
     "It's pleasant, but if you've already seen the waterfalls around Cherrapunji, it feels quite ordinary."),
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
    <div class="meta-info">By Nishant Gupta &bull; December 2026 &bull; 7 min read</div>
    <h1 class="article-title">{E(TITLE)}</h1>
    <div class="article-content">

<div class="callout-box">
<p><strong>Short answer:</strong> for a family, don't miss <strong>Umiam Lake</strong> (easy for everyone, no steps), the roadside <strong>pineapples</strong>, the <strong>Double Decker Living Root Bridge</strong> with a swim in the natural pool (only if everyone can manage about 3,500 steep steps each way), <strong>Lyngksiar Falls</strong> for a dip, <strong>Arwah Cave</strong> for the kids, and the <strong>Wahkhen bamboo trek</strong>. Skip <strong>Rainbow Falls</strong> and the <strong>Single Decker bridge</strong> if energy is limited. This is what our family of four did from 22 December; we'll add the rest of the trip as we go.</p>
</div>
<div class="meg-series" style="border:1px solid rgba(168,134,42,0.4);border-radius:10px;padding:14px 18px;margin:22px 0;">
<p style="margin:0 0 6px;"><strong>Our Meghalaya guides:</strong></p>
<ul style="margin:0;padding-left:20px;"><li><a href="meghalaya-in-december-blueprint.html" style="color:var(--gold);font-weight:600;">Meghalaya in December: what to expect</a></li><li><a href="meghalaya-pure-veg-restaurants-blueprint.html" style="color:var(--gold);font-weight:600;">Pure veg restaurants in Meghalaya</a></li><li><a href="where-to-stay-meghalaya.html" style="color:var(--gold);font-weight:600;">Where to stay in Meghalaya: our 5 stays</a></li><li><a href="veg-dining.html" style="color:var(--gold);font-weight:600;">Veg Dining list (Meghalaya section)</a></li></ul>
</div>


<h2 id="at-a-glance">At a glance: what to do and what to skip</h2>
<div style="overflow-x:auto;">
<table>
<thead><tr><th>Place</th><th>Kids</th><th>Senior parents</th><th>Our verdict</th></tr></thead>
<tbody>
<tr><td><strong>Umiam Lake</strong></td><td>Yes</td><td>Yes</td><td>Must do</td></tr>
<tr><td><strong>Roadside pineapples</strong></td><td>Yes</td><td>Yes</td><td>Must do</td></tr>
<tr><td><strong>Double Decker Living Root Bridge</strong> + natural pool</td><td>Only if they can walk a lot</td><td>No, unless very fit</td><td>Must do, but tough</td></tr>
<tr><td><strong>Single Decker Root Bridge</strong></td><td>Only if they can walk a lot</td><td>No</td><td>Skippable</td></tr>
<tr><td><strong>Rainbow Falls</strong></td><td>No</td><td>No</td><td>Skip</td></tr>
<tr><td><strong>Lyngksiar Falls</strong></td><td>Yes</td><td>Yes (100–200 steps)</td><td>Must do</td></tr>
<tr><td><strong>Arwah Cave</strong></td><td>Yes, they love it</td><td>Depends: some crawling</td><td>Worth it</td></tr>
<tr><td><strong>Garden of Caves</strong></td><td>Yes</td><td>Depends: some steps</td><td>Worth it, on the Shillong–Sohra drive</td></tr>
<tr><td><strong>Wahkhen bamboo trek</strong> (U Mawryngkhang)</td><td>Yes</td><td>Depends: if they can manage stairs</td><td>Must do</td></tr>
<tr><td><strong>Mawphlang Sacred Forest</strong></td><td>Yes</td><td>Yes (gentle walk)</td><td>Worth it</td></tr>
<tr><td><strong>Aircraft Museum</strong>, Shillong</td><td>Yes</td><td>Yes</td><td>Worth it, with Elephant Falls</td></tr>
<tr><td><strong>Elephant Falls</strong>, Shillong</td><td>Yes</td><td>Depends: steps to the lower falls</td><td>Ordinary after Sohra</td></tr>
<tr><td>Mawsmai Cave, Eco Park, Nohkalikai Falls</td><td>&ndash;</td><td>&ndash;</td><td>We skipped these</td></tr>
</tbody>
</table>
</div>

<h2 id="day-1">Day 1: Guwahati to Sohra, via Umiam Lake</h2>
<p><strong>Guwahati airport</strong> is a lovely start: green, built with lots of bamboo and beautifully lit. Take a moment to look around.</p>
<figure style="margin:24px auto;max-width:380px;text-align:center;">
<img src="images/blueprints/meghalaya-guwahati-airport-lotus.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Bamboo lotus sculpture inside the new Guwahati airport terminal">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">The bamboo lotus at Guwahati airport.</figcaption>
</figure>
<p><strong>Umiam Lake</strong> is beautiful and the easiest stop of the whole trip. There's no climbing and no steps, so kids, parents and senior citizens can all enjoy it.</p>
<figure style="margin:24px auto;max-width:480px;text-align:center;">
<img src="images/blueprints/meghalaya-umiam-lake.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Umiam Lake near Shillong, Meghalaya, in December">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Umiam Lake: no steps, easy for everyone.</figcaption>
</figure>
<p><strong>Buy pineapples on the way.</strong> They were the most delicious pineapples I've ever eaten, with juice dripping from every bite. Don't skip this.</p>
<p>By the time we finished at Umiam Lake and reached our hotel in Sohra it was dark, so that was day 1. In December the sun sets around 4:30 pm (<a href="meghalaya-in-december-blueprint.html">what to expect in December</a>).</p>

<h2 id="day-2">Day 2: the Double Decker Living Root Bridge</h2>
<figure style="margin:24px auto;max-width:460px;text-align:center;">
<img src="images/blueprints/meghalaya-double-decker-bridge.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Our family on the Double Decker Living Root Bridge, Nongriat, Meghalaya">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">The Double Decker Living Root Bridge: worth every step.</figcaption>
</figure>
<p>The root bridges are at <strong>Tyrna</strong> village, about an hour's drive from Sohra. We left at 9:30 am and started the trek at about 10:30; in December, leave earlier if you can.</p>

<h3 id="steps">What nobody tells you: it's about 3,500 steps each way</h3>
<p>You'll read online that it's a 2 to 3 km trek. What most people don't mention is that it's almost all on <strong>steep steps</strong>: about <strong>3,500 down and 3,500 back up</strong>, plus walking between the bridges. We clocked around <strong>14,000 steps</strong> that day. The climb back in the evening was very steep and all of us were exhausted, but it was well worth it.</p>
<figure style="margin:24px auto;max-width:380px;text-align:center;">
<img src="images/blueprints/meghalaya-trek-steps.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Steep stone steps on the trek to the living root bridges, Meghalaya">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">The steps never seem to end. Rent a bamboo stick.</figcaption>
</figure>
<ul>
<li><strong>Don't take senior citizens with knee problems.</strong></li>
<li><strong>Don't take small children who can't walk for long</strong> or struggle with stairs; you won't be able to carry them on those steps.</li>
<li><strong>Rent bamboo walking sticks</strong> at the start for about ₹20 to ₹30 each. They really help on the climb back up.</li>
</ul>

<h3 id="guide">Do you need a guide?</h3>
<p>It's not mandatory. Our guide charged about <strong>₹1,000</strong> but couldn't speak Hindi or English well, so he just led us from place to place without explaining anything. If you hire one, first make sure he can talk to you properly. Otherwise, follow a larger group ahead of you on the trail.</p>

<h3 id="choose">Choose what to cover</h3>
<ol>
<li><strong>Single Decker bridge:</strong> skippable; you get the same experience at the Double Decker.</li>
<li><strong>Double Decker bridge:</strong> the highlight. Spend your time here.</li>
<li><strong>The natural swimming pool:</strong> go for a dip; carry swimwear.</li>
<li><strong>Rainbow Falls:</strong> skip it.
 The extra trek is very steep and hardly anyone goes, even adults.</li>
</ol>
<p>The root bridges take the whole day.</p>
<figure style="margin:24px auto;max-width:480px;text-align:center;">
<img src="images/blueprints/meghalaya-natural-pool.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Natural swimming pool with boulders and a small waterfall near the living root bridges">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">The natural pool: worth carrying swimwear for.</figcaption>
</figure>

<h2 id="day-3">Day 3: caves and a waterfall swim around Sohra</h2>
<ul>
<li><strong>Garden of Caves:</strong> good. It's on the road between Shillong and Sohra, so cover it on your drive in or out and save time on your sightseeing day.</li>
</ul>
<figure style="margin:24px auto;max-width:420px;text-align:center;">
<img src="images/blueprints/meghalaya-garden-of-caves.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Garden of Caves waterfall and walkway near Sohra, Meghalaya">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Garden of Caves: easy to fit in on the Shillong–Sohra drive.</figcaption>
</figure>
<ul>
<li><strong>Lyngksiar Falls:</strong> one of the easiest waterfalls around Sohra, and good even for senior parents. The walk is simple and mostly flat, with only about 100 to 200 steps down. At the bottom you can dip your feet, or rent a life jacket and swim. We took a dip: the water was ice cold, but it was great fun.</li>
</ul>
<figure style="margin:24px auto;max-width:460px;text-align:center;">
<img src="images/blueprints/meghalaya-lyngksiar-falls.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Swimming in the pool at Lyngksiar Falls near Sohra, Meghalaya">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Lyngksiar Falls: an ice-cold but brilliant swim.</figcaption>
</figure>
<ul>
<li><strong>Arwah Cave:</strong> good, and the kids loved it. At a few spots you have to crawl or walk bent over.</li>
</ul>
<figure style="margin:24px auto;max-width:380px;text-align:center;">
<img src="images/blueprints/meghalaya-arwah-cave-trail.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Forest trail leading to Arwah Cave near Sohra, Meghalaya">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">The forest trail to Arwah Cave.</figcaption>
</figure>


<p><strong>What we skipped:</strong> <strong>Mawsmai Cave</strong> (we heard it involves much more crawling), <strong>Eco Park</strong> (it didn't look worth it from the videos) and <strong>Nohkalikai Falls</strong> (we ran out of daylight after two waterfalls and a swim).</p>

<h2 id="day-4">Day 4: Sohra to Shillong, via Mawphlang Sacred Forest</h2>
<p><strong>Mawphlang Sacred Forest</strong> was okay for us. The ticket includes a <strong>mandatory guide fee of ₹350</strong>. Only the <strong>half trek</strong> is allowed now (the full trek closed a long time ago), and it takes about <strong>an hour</strong>. The forest is lovely, and our guide explained the different trees and some of the rituals performed there. The walk is very gentle with nothing difficult, so I'd recommend it for both kids and senior parents. Ours did get a little bored with the explanations, so keep it short and fun for younger kids.</p>
<figure style="margin:24px auto;max-width:460px;text-align:center;">
<img src="images/blueprints/meghalaya-mawphlang-sign.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Our family at the Mawphlang Sacred Forest sign, Meghalaya">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">At the entrance to Mawphlang Sacred Forest.</figcaption>
</figure>
<figure style="margin:24px auto;max-width:380px;text-align:center;">
<img src="images/blueprints/meghalaya-mawphlang-forest.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Inside Mawphlang Sacred Forest, Meghalaya">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Inside the sacred forest: an easy, shaded walk.</figcaption>
</figure>

<p>We reached Shillong in the evening, checked in, and went out for chaat and jalebi in Police Bazaar.</p>

<h2 id="day-5">Day 5: the Wahkhen bamboo trek to U Mawryngkhang</h2>
<p>This was one of the most fun days of the trip, and I'd recommend it for kids, adults and senior citizens alike, as long as everyone can manage stairs and is reasonably active.</p>
<figure style="margin:24px auto;max-width:600px;text-align:center;">
<img src="images/blueprints/meghalaya-wahkhen-bamboo-trail.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Bamboo bridge walkway on the Wahkhen bamboo trek, Meghalaya">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Most of the trail is on bamboo walkways like this.</figcaption>
</figure>
<ul>
<li><strong>Distance and time:</strong> about 5 km and roughly 8,000 steps in total, around 1.5 hours each way.</li>
<li><strong>The path:</strong> mostly bamboo bridges and walkways along the hillside, with some natural stone stairs going up and some going down. The walk itself is simple.</li>
<li><strong>Two viewpoints:</strong> the first is easy to reach; the second, at the top of <strong>U Mawryngkhang</strong>, the giant rock locals call the "King of Stones", is also easy but has some steep steps at the end, which the kids found fun.</li>
<li><strong>Natural pool:</strong> on the way back you can take a dip in the Wahkhen natural swimming pool. The water is clean, and you can even jump in from the rocks. Entry was ₹30 per adult and ₹20 per child.</li>
</ul>
<figure style="margin:24px auto;max-width:420px;text-align:center;">
<img src="images/blueprints/meghalaya-wahkhen-bridge.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Blue suspension bridge with prayer flags on the Wahkhen trek, Meghalaya">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">The suspension bridge near the viewpoints.</figcaption>
</figure>
<p><strong>Our timing:</strong> we started at 12:45 pm, reached the top at about 2:10 pm, and were back at the parking by 4 pm, including about half an hour of rest in total at the two viewpoints. In December, start earlier so you finish well before sunset at 4:30 pm.</p>
<figure style="margin:24px auto;max-width:420px;text-align:center;">
<img src="images/blueprints/meghalaya-wahkhen-viewpoint.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="U Mawryngkhang, the King of Stones, seen from the suspension bridge on the Wahkhen trek">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">U Mawryngkhang, the "King of Stones", from the suspension bridge.</figcaption>
</figure>
<figure style="margin:24px auto;max-width:420px;text-align:center;">
<img src="images/blueprints/meghalaya-wahkhen-top.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="On the bamboo platform at the top of U Mawryngkhang, Wahkhen, Meghalaya">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">At the top: worth every one of those 8,000 steps.</figcaption>
</figure>

<h2 id="shillong">Shillong</h2>
<p><strong>Elephant Falls</strong> is pleasant, but after the waterfalls around Sohra it felt like an ordinary waterfall without much excitement.</p>
<p>Right next to it is the <strong>Aircraft Museum</strong>, so cover both together. It was okay for us, and good for everyone, senior parents included, if you like aircraft, history or stories of what the Air Force did during the wars. Kids will love taking photos with the aircraft and reading about the Air Force and its operations, and they can play a 10-minute flight simulator game for ₹50 each.</p>
<figure style="margin:24px auto;max-width:380px;text-align:center;">
<img src="images/blueprints/meghalaya-aircraft-museum.jpg" loading="lazy" style="width:100%;height:auto;display:block;" alt="Inside the Aircraft Museum in Shillong, Meghalaya">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">The Aircraft Museum, a short hop from Elephant Falls.</figcaption>
</figure>
<p>For food, see <a href="meghalaya-pure-veg-restaurants-blueprint.html">where we ate in Shillong</a>.</p>

<h2 id="tips">Our family's tips</h2>
<ul>
<li><strong>Match the plan to your family.</strong> With grandparents, keep the steep treks out and spend more time at easy spots like Umiam Lake and Lyngksiar Falls.</li>
<li><strong>Do Garden of Caves on the transfer</strong> between Shillong and Sohra.</li>
<li><strong>Carry swimwear every day,</strong> and swim around noon when the water feels warmest.</li>
<li><strong>Leave by 7:30 am;</strong> daylight runs out by 4:30 pm in December.</li>
<li><strong>Carry cash</strong> for entry tickets, sticks, guides and life jackets.</li>
</ul>

<h2 id="faq">Frequently asked questions</h2>
{faq_html}
</div>
<div class="cta-banner">
            <h2 id="more">Explore More</h2>
            <p>More for your Meghalaya trip</p>
            <div style="display: flex; gap: 15px; justify-content: center; flex-wrap: wrap; margin-top: 20px;">
                <a href="meghalaya-in-december-blueprint.html" class="btn-gold">Meghalaya in December</a>
                <a href="meghalaya-pure-veg-restaurants-blueprint.html" class="btn-gold">Pure veg food in Meghalaya</a>
                <a href="blueprints.html" class="btn-gold" style="background: transparent; border: 2px solid var(--gold); color: var(--gold);">Back to Blueprints</a>
            </div>
        </div>
'''
page = head + styles_to_header + '<div class="article-container">' + body + footer + '</body>\n</html>\n'
page = yt.ensure_assets(page)
open(SITE + SLUG, 'w').write(page)
print('ok', len(page))
