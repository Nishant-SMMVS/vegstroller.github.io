import json, sys
sys.path.insert(0, '/home/claude/site/_tools')
import yt

SITE = '/home/claude/site/'
src = open(SITE + 'daman-blueprint.html').read().split('\n')
head_top = '\n'.join(src[0:15])          # GA, meta charset, favicon, viewport
styles_to_header = '\n'.join(src[21:285])  # fonts, styles, Stay22, </head>, header, article-container open
footer = '\n'.join(src[445:478])          # closing divs, footer, scroll button

SLUG = 'statue-of-unity-tickets-blueprint.html'
URL = 'https://vegstroller.com/' + SLUG
TITLE = 'Statue of Unity Tickets: Which One to Buy for Your Family, Timings & Where to Stay'
DESC = ('Which Statue of Unity ticket should a family buy? Our ₹150 hack, child prices, the official booking site, '
        'the laser show, a 2-day plan with kids and the vegetarian hotel we stayed at.')

faqs = [
    ("Which Statue of Unity ticket should a family buy?",
     "Buy the basic ₹150 entry ticket (₹90 for children aged 3 to 15) on soutickets.in. It takes you right up to the feet of the statue. Decide at the venue whether to upgrade to the viewing gallery or Express Entry."),
    ("Is the Statue of Unity viewing gallery worth it?",
     "We don't think so. You see the view from one side only, through a mesh, so you can't see properly, and the queue is usually long. That's why we skip it and save the extra money."),
    ("What is the child ticket price at the Statue of Unity?",
     "Children under 3 go free. Children aged 3 to 15 pay ₹90 for the entry ticket and ₹230 for the viewing gallery. Express Entry costs the same as for an adult (₹1,030). Prices as of December 2026."),
    ("Is Express Entry worth it?",
     "Only on a crowded day. If the viewing-gallery queue is very long and you still want to go up, upgrade to Express Entry (₹1,030) at the venue."),
    ("Is the Statue of Unity laser show free?",
     "Yes. The laser show is free with any Statue of Unity ticket, even the ₹150 entry ticket. But you must add laser show tickets to your cart while booking: choose the venue (SOU campus or Helipad) and add one for each person. Without them, you won't be let into the show."),
    ("What is the official website to book Statue of Unity tickets?",
     "soutickets.in, run by the Sardar Vallabhbhai Patel Rashtriya Ekta Trust. You can also buy tickets on site."),
    ("Is the Statue of Unity open on Monday?",
     "No. The statue is closed on Mondays for maintenance and is open 8 am to 6 pm, Tuesday to Sunday. Check soutickets.in before you go."),
    ("How many days are enough for the Statue of Unity with kids?",
     "Two days is comfortable. It gives you time for the statue, the parks, the Jungle Safari, the Dinosaur Trail, the Riverfront, the Sardar Sarovar Dam and both evening shows without rushing."),
    ("Is there a vegetarian hotel near the Statue of Unity?",
     "Yes. We stayed at Hotel BRG Budget Stay, a clean vegetarian 3-star hotel with an in-house restaurant, about 15 to 20 minutes from the statue."),
]

article_ld = {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
              "author": {"@type": "Person", "name": "Nishant Gupta", "url": "https://vegstroller.com/"},
              "publisher": {"@type": "Organization", "name": "VegStroller", "url": "https://vegstroller.com/"},
              "datePublished": "2026-12-15", "dateModified": "2026-12-15", "mainEntityOfPage": URL,
              "image": "https://vegstroller.com/images/blueprints/statue-of-unity-from-below.jpg"}
crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://vegstroller.com/"},
    {"@type": "ListItem", "position": 2, "name": "Blueprints", "item": "https://vegstroller.com/blueprints.html"},
    {"@type": "ListItem", "position": 3, "name": TITLE, "item": URL}]}
video_ld = {"@context": "https://schema.org", "@type": "VideoObject",
    "name": "Statue of Unity - Which Ticket To Buy | How To Save 880 in SOU",
    "description": "Which Statue of Unity ticket a family should buy, and how skipping Express Entry saves up to ₹880 per person.",
    "thumbnailUrl": ["https://i.ytimg.com/vi/rSjqVGFRZEk/hqdefault.jpg"],
    "uploadDate": "2023-11-04",
    "embedUrl": "https://www.youtube.com/embed/rSjqVGFRZEk",
    "contentUrl": "https://www.youtube.com/watch?v=rSjqVGFRZEk"}
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def ld(o):
    return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + '</script>'

E = lambda s: s.replace('&', '&amp;')
head = (head_top + '\n'
        f'<title>Statue of Unity Ticket Price 2026: Which Ticket to Buy | VegStroller</title>\n'
        f'<meta name="description" content="{E(DESC)}">\n'
        f'<link rel="canonical" href="{URL}">\n'
        '<meta property="og:title" content="Statue of Unity Ticket Price 2026: Which Ticket to Buy">\n'
        f'<meta property="og:description" content="{E(DESC)}">\n'
        f'<meta property="og:url" content="{URL}">\n'
        '<meta property="og:type" content="article">\n'
        '<meta property="og:image" content="https://vegstroller.com/images/blueprints/statue-of-unity-from-below.jpg">\n'
        + ld(article_ld) + '\n' + ld(crumb_ld) + '\n' + ld(faq_ld) + '\n' + ld(video_ld) + '\n')

S = 'target="_blank" rel="sponsored noopener"'
N = 'target="_blank" rel="noopener"'
faq_html = '\n'.join(f'<h3>{E(q)}</h3>\n<p>{E(a).replace("soutickets.in", f"<a href=\"https://www.soutickets.in\" {N}>soutickets.in</a>")}</p>' for q, a in faqs)

body = f'''
    <div class="meta-info">By Nishant Gupta &bull; Updated December 2026 &bull; 5 min read</div>
    <h1 class="article-title">{E(TITLE)}</h1>
    <div class="article-content">
<p style="font-size:13px;color:#7A7A7A;"><em>Some links are affiliate links; booking through them costs you nothing extra.</em></p>

<div class="callout-box">
<p><strong>Short answer:</strong> buy the basic <strong>₹150 entry ticket</strong> (₹90 for children aged 3 to 15) on the official site, <a href="https://www.soutickets.in" {N}>soutickets.in</a>. It takes you right up to the feet of the statue. Skip the viewing gallery: the view is through a mesh on one side only, and the queue is long. If you still want to go up, upgrade at the venue, and pick Express Entry only if the line is very long. That's how we did it on our family trip in September 2023, and it saves up to ₹880 per person. Prices and timings below were last checked in December 2026.</p>
</div>

<h2 id="at-a-glance">At a glance</h2>
<table>
<tbody>
<tr><td><strong>Book on</strong></td><td><a href="https://www.soutickets.in" {N}>soutickets.in</a> (official), or at the counters on site</td></tr>
<tr><td><strong>Our pick</strong></td><td>₹150 entry ticket; decide on upgrades at the venue</td></tr>
<tr><td><strong>Open</strong></td><td>8 am to 6 pm, Tuesday to Sunday; closed on Mondays</td></tr>
<tr><td><strong>Evening show</strong></td><td>Laser show: free with any ticket, but add it to your cart when booking. From 7:30 pm, except Mondays; we watched it from the Helipad</td></tr>
<tr><td><strong>How long</strong></td><td>2 days is comfortable with kids</td></tr>
<tr><td><strong>Where we stayed</strong></td><td>Hotel BRG Budget Stay, a vegetarian hotel 15 to 20 minutes away</td></tr>
</tbody>
</table>

<h2 id="video">Watch: which Statue of Unity ticket to buy</h2>
{yt.player("rSjqVGFRZEk", "Statue of Unity: Which Ticket to Buy and How to Save ₹880")}

<figure style="margin:30px auto;max-width:420px;text-align:center;">
<img src="images/blueprints/statue-of-unity-from-below.jpg" width="900" height="1200" loading="lazy" style="width:100%;height:auto;display:block;" alt="The Statue of Unity seen from the base, with the garden beside the steps up to the statue's feet, Ekta Nagar, Gujarat">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">The basic ₹150 ticket gets you this close: right up to the statue's feet.</figcaption>
</figure>

<h2 id="which-ticket">Which Statue of Unity ticket should a family buy?</h2>
<p>We bought the basic ₹150 ticket, and we recommend it to most families. It covers the statue campus and lets you walk up to the statue's feet.</p>
<table>
<thead><tr><th>Ticket</th><th>What you get</th><th>Adult</th><th>Child (3 to 15)</th></tr></thead>
<tbody>
<tr><td><strong>Entry</strong> (our pick)</td><td>Statue campus, up to the feet of the statue</td><td>₹150</td><td>₹90</td></tr>
<tr><td>Viewing Gallery</td><td>Entry plus the lift to the gallery in the chest</td><td>₹380</td><td>₹230</td></tr>
<tr><td>Express Entry</td><td>Viewing gallery with a faster queue</td><td>₹1,030</td><td>₹1,030</td></tr>
</tbody>
</table>
<p>Children under 3 go free. Prices as of December 2026; please check <a href="https://www.soutickets.in" {N}>soutickets.in</a> before you book.</p>

<h3>Why we skipped the viewing gallery</h3>
<ul>
<li><strong>A restricted view:</strong> you look out from one side only, through a mesh in the statue's chest, so you can't see properly.</li>
<li><strong>Long queues:</strong> there is usually a long line for the lift, which eats into your day.</li>
<li><strong>Not worth the money</strong> for a family of four, in our opinion.</li>
</ul>

<h3>The ₹880 hack: upgrade at the venue</h3>
<p>Book the ₹150 ticket online. After you've seen the statue, if you still want to go up, upgrade your ticket at the venue. Look at the crowd first: if the viewing-gallery line is short, the normal gallery ticket is enough. If it's too crowded and the line is very long, Express Entry is worth it. Skipping Express Entry is where the ₹880 saving comes from (₹1,030 minus ₹150).</p>

<h2 id="booking">How do you book Statue of Unity tickets online?</h2>
<p>Book only on <a href="https://www.soutickets.in" {N}>soutickets.in</a>, the official site run by the Sardar Vallabhbhai Patel Rashtriya Ekta Trust. Several private sites also sell tickets and show up high on Google.</p>
<ol>
<li>Add your Statue of Unity tickets to the cart (the ₹150 entry ticket is enough).</li>
<li>Go to the laser show, select the venue (SOU campus or Helipad) and add a laser show ticket for every person. It's free.</li>
<li>Check that both are in your cart, then pay.</li>
</ol>
<div class="callout-box">
<p><strong>Don't skip step 2.</strong> The laser show comes free with your ticket, but only if it's in your cart when you pay. Without it, you won't be let into the show.</p>
</div>
<p>We walk through the booking steps in our <a href="https://youtu.be/W1l0HN_5-Rs" {N}>online ticket booking video</a>.</p>

<h2 id="laser-show">Is the laser show worth it with kids?</h2>
<p>Yes, and it's free with your Statue of Unity ticket (see the booking steps above). We didn't get a slot for the show on the statue campus, so we watched the projection show from the Helipad ground. It was good and well worth watching: a once-in-a-lifetime experience that the kids and everyone else enjoyed. Add it to your cart early, as slots fill up. We compare the two venues in our <a href="https://youtu.be/Kb8-bC7hasM" {N}>campus vs Helipad video</a>.</p>

<h2 id="itinerary">How many days do you need, and what can kids do?</h2>
<p>We did a 2-day trip, and that's a comfortable pace with kids. Here's what you can fit in:</p>
<ul>
<li>Statue of Unity</li>
<li>Miyawaki Forest</li>
<li>Maze Garden</li>
<li>Children Nutrition Park</li>
<li>Jungle Safari</li>
<li>Glow Garden</li>
<li>Dinosaur Trail</li>
<li>Butterfly Garden</li>
<li>The Riverfront, where you can go cycling</li>
<li>Sardar Sarovar Dam, with its own light and sound show in the evening (we suggest day 2)</li>
<li>The laser and projection show at the statue in the evening</li>
<li>Optional: the river cruise and the Narmada Ghat aarti</li>
</ul>
<p>For our hour-by-hour plan, watch our <a href="https://www.instagram.com/reel/DdMKbO5vAPJ/" {N}>48 hours in Ekta Nagar Reel</a> and the <a href="https://youtu.be/DMy4bSIaSHc" {N}>1-day and 2-day itinerary video</a>. Or read our full <a href="statue-of-unity-itinerary-blueprint.html">Statue of Unity 2-day itinerary with kids</a> and our <a href="statue-of-unity-tips-blueprint.html">12 Statue of Unity tips for families</a>.</p>

<h2 id="where-to-stay">Where should a family stay near the Statue of Unity?</h2>
<ul>
<li><strong><a href="https://agoda.stay22.com/vegstroller/IP82G78_hs" {S}>Hotel BRG Budget Stay</a></strong> (we stayed): a neat, clean 3-star vegetarian hotel with big rooms, tasty food, a decent breakfast, a huge park and a small children's play area. Reception can call an auto for you and will store your luggage. About 15 to 20 minutes from the statue. <a href="https://youtu.be/1wrLUi-ANyg" {N}>Watch our hotel review</a>.</li>
<li><strong><a href="https://www.booking.com/hotel/in/vivanta-ekta-nagar.html" {S}>Vivanta Ekta Nagar</a></strong> (a Taj hotel; on our list): a luxury option.</li>
<li><strong><a href="https://www.booking.com/hotel/in/the-fern-sardar-sarovar-resort-kevadiya-gujarat.html" {S}>The Fern Sardar Sarovar Resort Ekta Nagar</a></strong> (Series by Marriott; on our list): a luxury option.</li>
<li><strong><a href="https://www.booking.com/hotel/in/ramada-encore-by-wyndham-statue-of-unity.html" {S}>Ramada Encore by Wyndham Statue of Unity</a></strong> (on our list).</li>
<li><strong><a href="https://www.booking.com/hotel/in/ginger-ekta-nagar.html" {S}>Ginger Ekta Nagar</a></strong> (on our list).</li>
<li><strong><a href="https://www.booking.com/hotel/in/galaxysou.html" {S}>Fortune Statue of Unity, Ekta Nagar</a></strong> (ITC Hotels group; on our list).</li>
<li><strong><a href="https://www.booking.com/hotel/in/sankalp-garden-inn.html" {S}>D Square Hotel Kevadia</a></strong> (a member of Radisson Individuals; on our list).</li>
</ul>
<div class="callout-box">
<p>👉 <strong>Full stay guide:</strong> <em>read <a href="where-to-stay-gujarat.html"><strong>Where to Stay near Statue of Unity &amp; Vadodara with Family</strong></a>, including Taj Vivanta in Vadodara, where we also stayed.</em></p>
</div>

<figure style="margin:30px auto;max-width:420px;text-align:center;">
<img src="images/blueprints/statue-of-unity-family.jpg" width="900" height="1200" loading="lazy" style="width:100%;height:auto;display:block;" alt="Our family of four at the base of the Statue of Unity in September 2023, on the basic ₹150 ticket">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Our family at the statue's base, September 2023.</figcaption>
</figure>

<h2 id="tips">Our family's tips</h2>
<ul>
<li><strong>Don't plan a Monday visit:</strong> the statue is closed.</li>
<li><strong>Add the free laser show to your cart</strong> when you book, and do it early: we missed out on the campus slot.</li>
<li><strong>Store your bags at Hotel BRG</strong> if you check out before sightseeing.</li>
<li><strong>Ask BRG's reception for an auto:</strong> they keep drivers' numbers.</li>
<li>More in our <a href="https://youtu.be/87NgM_CRD-o" {N}>10 important tips video</a>.</li>
</ul>

<h2 id="faq">Frequently asked questions</h2>
{faq_html}
</div>
<div class="cta-banner">
            <h2 id="more">Explore More</h2>
            <p>Looking for family-friendly hotels with easy vegetarian food, or more trip blueprints?</p>
            <div style="display: flex; gap: 15px; justify-content: center; flex-wrap: wrap; margin-top: 20px;">
                <a href="where-to-stay-gujarat.html" class="btn-gold">Stays near Statue of Unity</a>
                <a href="blueprints.html" class="btn-gold" style="background: transparent; border: 2px solid var(--gold); color: var(--gold);">Back to Blueprints</a>
            </div>
        </div>
'''
# styles_to_header ends with the article-container opening div
page = head + styles_to_header.split('<div class="article-container">')[0] + '<div class="article-container">' + body + '\n' + footer + '\n</body>\n</html>\n'
page = page.replace('.article-content table { display: block; overflow-x: auto; max-width: 100%; }',
                    '.article-content table { display: block; overflow-x: auto; max-width: 100%; }\n    .article-content tbody, .article-content thead { width: 100%; }')
page = yt.ensure_assets(page)
open(SITE + SLUG, 'w').write(page)
print('ok', len(page))
