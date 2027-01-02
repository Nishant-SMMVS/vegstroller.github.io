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

SLUG = 'statue-of-unity-itinerary-blueprint.html'
URL = 'https://vegstroller.com/' + SLUG
TITLE = 'Statue of Unity 2-Day Itinerary with Kids: Ekta Nagar Family Plan, Veg Stay & Tips'
SEO_TITLE = 'Statue of Unity 2-Day Itinerary with Kids & Grandparents | VegStroller'
DESC = ('Our 2-day Statue of Unity itinerary for families with kids and grandparents: what to see each day, '
        'how to get there from Pune and Mumbai, and the vegetarian hotel we stayed at.')
IMG = 'https://vegstroller.com/images/blueprints/statue-of-unity-from-below.jpg'

faqs = [
    ("How many days do you need for the Statue of Unity with kids?",
     "Two days is comfortable: the statue, the parks and the evening shows on day 1; Shoolpaneshwar temple, the river, Miyawaki Forest, the Jungle Safari, and the Narmada aarti or the Sardar Sarovar Dam light show on day 2."),
    ("Which time slot is best for the Statue of Unity?",
     "We suggest a 10 am to 12 noon slot, booked online as early as possible. Reach Ekta Nagar by 8 or 9 am."),
    ("Is the Statue of Unity open on Monday?",
     "No. It is closed on Mondays, so plan your 2 days between Tuesday and Sunday."),
    ("Is the Statue of Unity good for senior citizens?",
     "Yes. It is wheelchair friendly with lifts, and free air-conditioned shuttle buses run between the attractions."),
    ("How do you reach the Statue of Unity from Pune?",
     "Go to Mumbai, then take train 12927, the Dadar–Ekta Nagar Superfast Express, from Dadar (11:50 pm) to Ekta Nagar (7:30 am). Check current timings on IRCTC."),
    ("What can you do if you reach Ekta Nagar before hotel check-in?",
     "Leave your luggage in the Hotel BRG lobby, freshen up in the common washroom and start sightseeing; you get your room in the afternoon. Or book the room from the previous night so you can check in as soon as you arrive. Standard check-in is around 1 pm; confirm with the hotel."),
    ("Are the buses between attractions free?",
     "Yes, the air-conditioned shuttle buses are free. Carry a valid ticket for the attraction you're going to, in case they check."),
    ("Which attractions do kids enjoy most?",
     "Our girls loved Children Nutrition Park, the Maze Garden and the Statue of Unity."),
    ("Is there a vegetarian hotel near the Statue of Unity?",
     "Yes. We stayed at Hotel BRG Budget Stay, a vegetarian hotel about 15 to 20 minutes from the statue."),
]

article_ld = {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
              "author": {"@type": "Person", "name": "Nishant Gupta", "url": "https://vegstroller.com/"},
              "publisher": {"@type": "Organization", "name": "VegStroller", "url": "https://vegstroller.com/"},
              "datePublished": "2026-12-18", "dateModified": "2026-12-18", "mainEntityOfPage": URL, "image": IMG}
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

body = f'''
    <div class="meta-info">By Nishant Gupta &bull; Updated December 2026 &bull; 4 min read</div>
    <h1 class="article-title">{E(TITLE)}</h1>
    <div class="article-content">
<p style="font-size:13px;color:#7A7A7A;"><em>Some links are affiliate links; booking through them costs you nothing extra.</em></p>

<div class="callout-box">
<p><strong>Short answer:</strong> two days is a comfortable pace for the Statue of Unity with kids and grandparents. Spend <strong>day 1</strong> on the statue, Children Nutrition Park, the gardens, the Riverfront, a sunset at Sardar Sarovar Dam and the evening laser show. Spend <strong>day 2</strong> on Shoolpaneshwar temple, the river, Miyawaki Forest, the Jungle Safari, and in the evening either the Narmada aarti or the Sardar Sarovar Dam light show. Don't plan a Monday, when the statue is closed. We stayed at Hotel BRG Budget Stay, a vegetarian hotel 15 to 20 minutes away, on our family trip in September 2023.</p>
</div>

<h2 id="at-a-glance">At a glance</h2>
<table>
<tbody>
<tr><td><strong>Days</strong></td><td>2 is comfortable with kids and grandparents</td></tr>
<tr><td><strong>Avoid</strong></td><td>Mondays: the statue is closed</td></tr>
<tr><td><strong>Tickets</strong></td><td>Book online early; we suggest a 10 am to 12 noon statue slot. ₹150 entry (₹90 for ages 3 to 15) on <a href="https://www.soutickets.in" {N}>soutickets.in</a>; add the free laser show to your cart. <a href="statue-of-unity-tickets-blueprint.html">Which ticket to buy</a></td></tr>
<tr><td><strong>From Pune</strong></td><td>Pune to Mumbai, then train 12927 from Dadar (11:50 pm) to Ekta Nagar (7:30 am). Back: 12928, 9:25 pm, reaching Dadar at 5:30 am</td></tr>
<tr><td><strong>Getting around</strong></td><td>Auto from Hotel BRG to the statue, then the free AC shuttle buses between attractions</td></tr>
<tr><td><strong>Where we stayed</strong></td><td><a href="where-to-stay-gujarat.html#hotel-brg-budget-stay">Hotel BRG Budget Stay</a>, a vegetarian hotel</td></tr>
<tr><td><strong>Kids' favourites</strong></td><td>Children Nutrition Park, Maze Garden, the statue</td></tr>
</tbody>
</table>

<h2 id="video">Watch: our 1-day and 2-day plan</h2>
{yt.player("DMy4bSIaSHc", "SOU Itinerary for 1 Day and 2 Day Trip")}
<p>Prefer it short? Watch our <a href="https://www.instagram.com/reel/DdMKbO5vAPJ/" {N}>48 hours in Ekta Nagar Reel</a>.</p>

<h2 id="two-days">Is 2 days enough for the Statue of Unity?</h2>
<p>Yes. Two days covers everything worth seeing with children and senior citizens, at an easy pace. Aim to reach Ekta Nagar by 8 or 9 am on day 1, and book your statue slot online as early as you can.</p>

<h2 id="day-1">Day 1: the statue, the parks and the evening shows</h2>
<table>
<thead><tr><th>When</th><th>Plan</th></tr></thead>
<tbody>
<tr><td><strong>8 to 9 am</strong></td><td>Reach Ekta Nagar. We had a light breakfast at a cafe near the station, then went to Hotel BRG to leave our bags and freshen up (<a href="#early-arrival">arriving before check-in</a>).</td></tr>
<tr><td><strong>10 am to 12 noon</strong></td><td>Statue of Unity, the world's tallest statue. It's wheelchair friendly with lifts, so it's easy with grandparents.</td></tr>
<tr><td><strong>Late morning</strong></td><td>Children Nutrition Park: a toy train takes you through 7 or 8 stops, each an AC room that explains food and nutrition through fun activities.</td></tr>
<tr><td><strong>Lunch</strong></td><td>The food court (we ate at the Children Nutrition Park cafe).</td></tr>
<tr><td><strong>Afternoon</strong></td><td>Butterfly Garden and Maze Garden, then cycling at the Riverfront.</td></tr>
<tr><td><strong>Sunset</strong></td><td>Sardar Sarovar Dam.</td></tr>
<tr><td><strong>Evening</strong></td><td>The laser and light show at the statue (free; add it to your cart when booking). Then Unity Glow Garden for night photos.</td></tr>
</tbody>
</table>

<h2 id="day-2">Day 2: temple, river, forest and safari</h2>
<table>
<thead><tr><th>When</th><th>Plan</th></tr></thead>
<tbody>
<tr><td><strong>Morning</strong></td><td>Shoolpaneshwar temple (about 2 hours).</td></tr>
<tr><td><strong>Late morning</strong></td><td>The river: a cruise, rafting or boating.</td></tr>
<tr><td><strong>Lunch</strong></td><td>We ate at Hotel BRG.</td></tr>
<tr><td><strong>Afternoon</strong></td><td>Miyawaki Forest: peaceful, calm and worth lingering in. Then the Jungle Safari for the animals and birds.</td></tr>
<tr><td><strong>Evening</strong></td><td>Your choice: the Narmada aarti on the river, or the light and sound show at Sardar Sarovar Dam (a separate show from the sunset visit on day 1).</td></tr>
</tbody>
</table>

<h2 id="kids">Which attractions are best for kids?</h2>
<p>Our girls enjoyed <strong>Children Nutrition Park</strong> the most, then the <strong>Maze Garden</strong> and the <strong>Statue of Unity</strong>. We didn't find anything worth skipping. Unity Glow Garden was a bit disappointing for us; it could have been better, but it's still good for night photos.</p>

<h2 id="seniors">Is the Statue of Unity good for senior citizens?</h2>
<p>Yes. The statue is wheelchair friendly and has lifts, and the free AC shuttle buses mean little walking between attractions.</p>

<h2 id="from-pune">How do you reach Ekta Nagar from Pune?</h2>
<p>We went from Pune to Mumbai, then took the direct overnight train <strong>12927, the Dadar–Ekta Nagar Superfast Express</strong>. It leaves Dadar at 11:50 pm and reaches Ekta Nagar at 7:30 am. For the way back, <strong>12928</strong> leaves Ekta Nagar at 9:25 pm and reaches Dadar at 5:30 am. Check current timings on IRCTC before you book.</p>

<h2 id="early-arrival">What if you arrive before check-in?</h2>
<p>The train reaches Ekta Nagar at 7:30 am, well before check-in. You have two options:</p>
<ul>
<li><strong>Go straight to the hotel:</strong> leave your luggage in the Hotel BRG lobby, freshen up in the common washroom there, and head out to the Statue of Unity. You get your room when you're back in the afternoon.</li>
<li><strong>Book the room from the previous night:</strong> you can check in as soon as you arrive, freshen up in your own room and then go sightseeing, without waiting in the lobby.</li>
</ul>
<p>Standard check-in is around 1 pm; confirm the time with the hotel directly.</p>

<h2 id="getting-around">How do you get around Ekta Nagar?</h2>
<p>Hotel BRG's reception called an auto to take us to the statue. Inside the main area, free air-conditioned shuttle buses run between the attractions. Carry a valid ticket for the attraction you're heading to, in case they check.</p>

<h2 id="veg-food">Where can a vegetarian family eat?</h2>
<p>Hotel BRG is a vegetarian hotel with tasty food and a decent breakfast. On day 1 we had lunch at the Children Nutrition Park cafe, and on day 2 at the hotel.</p>

<h2 id="where-to-stay">Where should a family stay for 2 days?</h2>
<ul>
<li><strong><a href="where-to-stay-gujarat.html#hotel-brg-budget-stay">Hotel BRG Budget Stay</a></strong> (we stayed): a clean 3-star vegetarian hotel with big rooms, a huge park and a small children's play area, 15 to 20 minutes from the statue. <a href="https://youtu.be/1wrLUi-ANyg" {N}>Watch our hotel review</a>.</li>
<li><strong><a href="https://www.booking.com/hotel/in/vivanta-ekta-nagar.html" {S}>Vivanta Ekta Nagar</a></strong> (a Taj hotel; on our list): a luxury option.</li>
<li><strong><a href="https://www.booking.com/hotel/in/the-fern-sardar-sarovar-resort-kevadiya-gujarat.html" {S}>The Fern Sardar Sarovar Resort</a></strong> (on our list): a luxury option.</li>
<li><strong><a href="https://www.booking.com/hotel/in/ramada-encore-by-wyndham-statue-of-unity.html" {S}>Ramada Encore by Wyndham Statue of Unity</a></strong> (on our list).</li>
<li><strong><a href="https://www.booking.com/hotel/in/galaxysou.html" {S}>Fortune Statue of Unity</a></strong> and <strong><a href="https://www.booking.com/hotel/in/ginger-ekta-nagar.html" {S}>Ginger Ekta Nagar</a></strong> (on our list).</li>
<li>In Vadodara, we stayed at <strong>Taj Vivanta</strong>: central, 10 to 15 minutes from the railway station.</li>
</ul>
<div class="callout-box">
<p>👉 <strong>Full stay guide:</strong> <em>read <a href="where-to-stay-gujarat.html"><strong>Where to Stay near Statue of Unity &amp; Vadodara with Family</strong></a>.</em></p>
</div>

<figure style="margin:30px auto;max-width:420px;text-align:center;">
<img src="images/blueprints/statue-of-unity-from-below.jpg" width="900" height="1200" loading="lazy" style="width:100%;height:auto;display:block;" alt="The Statue of Unity seen from the base, with the garden beside the steps, Ekta Nagar, Gujarat">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Start day 1 here, on a 10 am to 12 noon slot.</figcaption>
</figure>

<h2 id="tips">Our family's tips</h2>
<ul>
<li><strong>Reach by 8 or 9 am</strong> and book a 10 am to 12 noon statue slot online, early.</li>
<li><strong>Book the free laser show</strong> when you buy tickets, and early: we missed the campus slot and watched from the Helipad.</li>
<li><strong>Use the free AC shuttle buses</strong> between attractions, and keep your tickets handy.</li>
<li><strong>Arriving early?</strong> Leave your bags in the Hotel BRG lobby and freshen up in the common washroom, or book the room from the previous night to check in straight away.</li>
<li><strong>Leave your bags at Hotel BRG</strong> on checkout day and sightsee before your train.</li>
<li>Which ticket to buy, and our ₹150 tip: <a href="statue-of-unity-tickets-blueprint.html">Statue of Unity tickets guide</a>.</li>
<li>Food, luggage, cash, cancellations and the best season: <a href="statue-of-unity-tips-blueprint.html">12 Statue of Unity tips for families</a>.</li>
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
page = head + styles_to_header + '<div class="article-container">' + body + footer + '</body>\n</html>\n'
page = yt.ensure_assets(page)
open(SITE + SLUG, 'w').write(page)
print('ok', len(page))
