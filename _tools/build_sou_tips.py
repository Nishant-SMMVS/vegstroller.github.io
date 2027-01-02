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

SLUG = 'statue-of-unity-tips-blueprint.html'
URL = 'https://vegstroller.com/' + SLUG
TITLE = 'Statue of Unity Tips: 12 Things Families Should Know Before Visiting (2027)'
SEO_TITLE = 'Statue of Unity Tips for Families: 12 Things to Know (2027) | VegStroller'
DESC = ('12 first-hand Statue of Unity tips for families with kids and grandparents: which tickets to book in advance, '
        'the cancellation rules, food and luggage, cash for autos, the best season and a vegetarian hotel nearby.')
IMG = 'https://vegstroller.com/images/blueprints/statue-of-unity-family.jpg'

faqs = [
    ("Is the Statue of Unity open on Monday?", "No. The statue is closed every Monday, so plan your visit between Tuesday and Sunday."),
    ("Which Statue of Unity tickets should you book in advance?", "Only the statue ticket and the free laser show, on soutickets.in. Most other attractions sell tickets at the counter, so you can decide on the day based on your plan and the kids' energy."),
    ("Can you take food inside the Statue of Unity?", "No. Food isn't allowed inside the statue, Children Nutrition Park and the other main attractions. Deposit it at the luggage counter at the entrance, which is free."),
    ("Can you cancel Statue of Unity tickets?", "Yes, on soutickets.in: a full refund more than 96 hours before your visit, 80% between 96 and 48 hours, 50% within 48 hours, and no refund on the day. Bus-only tickets are refundable only more than 96 hours before. Partial bookings can't be cancelled."),
    ("What is the best time to visit the Statue of Unity with family?", "September to January or February, when Gujarat isn't too hot. The Narmada's water level drops quickly after the monsoon, so the river cruise and water activities may be less active later in the season."),
    ("Is there a vegetarian hotel near the Statue of Unity?", "Yes. We stayed at Hotel BRG Budget Stay, a vegetarian hotel 15 to 20 minutes from the statue."),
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
    <div class="meta-info">By Nishant Gupta &bull; Updated January 2027 &bull; 4 min read</div>
    <h1 class="article-title">{E(TITLE)}</h1>
    <div class="article-content">
<p style="font-size:13px;color:#7A7A7A;"><em>Some links are affiliate links; booking through them costs you nothing extra.</em></p>

<div class="callout-box">
<p><strong>Short answer:</strong> book only the statue ticket and the free laser show in advance, on <a href="https://www.soutickets.in" {N}>soutickets.in</a>, never plan a Monday, and go between September and February, when Gujarat isn't too hot. The 12 tips below come from our family trip in September 2023, on food, luggage, cash, cancellations and getting around. We re-checked the ticket prices and cancellation rules for January 2027.</p>
</div>

<p>&#9654; <strong>Prefer watching?</strong> <a href="#video">Jump to our 10 important tips video</a>.</p>

<h2 id="booking">What should you know before booking tickets?</h2>
<h3>1. Don't go on a Monday</h3>
<p>The statue is closed every Monday, so plan your days between Tuesday and Sunday.</p>
<h3>2. Book only the statue and laser show in advance</h3>
<p>Book these two on the official site, <a href="https://www.soutickets.in" {N}>soutickets.in</a>; several private lookalike sites rank on Google. Most other attractions sell tickets at the counter, so you don't have to lock in your whole trip. Decide on the day, based on your plan and how much energy the kids have left.</p>
<h3>3. Buy the basic ticket</h3>
<p>We recommend the basic ₹150 entry ticket (₹90 for ages 3–15, free under 3) and skipping the viewing gallery: the view is one-sided, through a mesh, and the queues are long. More in our <a href="statue-of-unity-tickets-blueprint.html">Statue of Unity tickets guide</a>.</p>
<h3>4. Pick your laser show venue to suit your plan</h3>
<p>The laser show is free, but you have to add it to your cart when you book, so do it early. It currently runs from 7:15 to 7:45 pm, with last entry at 7 pm (timings change with sunset, so check the official website). You can watch from the statue campus or the Helipad. Choose the one that fits your evening plan: we missed the campus slot, watched from the Helipad, and still enjoyed it. More in our <a href="statue-of-unity-laser-show-blueprint.html">laser show guide</a>.</p>
<h3>5. Know the cancellation rules</h3>
<p>Plans with kids change. Here's the refund policy on soutickets.in:</p>
<div style="overflow-x:auto;">
<table>
<thead><tr><th>Ticket</th><th>More than 96 hours before</th><th>96 to 48 hours before</th><th>Within 48 hours</th><th>On the day</th></tr></thead>
<tbody>
<tr><td>Entry, Viewing Gallery or Express (with bus)</td><td>100%</td><td>80%</td><td>50%</td><td>No refund</td></tr>
<tr><td>Bus ticket only</td><td>100%</td><td colspan="3">No refund</td></tr>
</tbody>
</table>
</div>
<p>Partial bookings can't be cancelled, so pick your date carefully. Check the current <a href="https://www.soutickets.in/terms.html" {N}>terms on soutickets.in</a> before you book.</p>

<h2 id="on-the-day">How should you plan the day?</h2>
<h3>6. Reach early and take a morning slot</h3>
<p>Reach Ekta Nagar by 8 or 9 am and book a 10 am to 12 noon statue slot as early as you can. Keep 2 days if you're travelling with kids or grandparents; our <a href="statue-of-unity-itinerary-blueprint.html">2-day itinerary</a> has the plan.</p>
<h3>7. Leave food at the luggage counter</h3>
<p>Food isn't allowed inside the statue, Children Nutrition Park or the other main attractions. Each has a luggage counter at the entrance (at the statue, it's near the entrance), and it's free. Deposit your snacks and bags there.</p>
<h3>8. Carry empty water bottles</h3>
<p>Take empty bottles in and refill them inside.</p>
<h3>9. Use the free shuttle buses</h3>
<p>Free AC shuttle buses run between the attractions. Keep the ticket for the attraction you're heading to, in case they check. With grandparents, this and the statue's lifts mean very little walking.</p>
<h3>10. Check the official auto fares</h3>
<p>Auto fares are published on the official website. Check them before you get in, so you don't pay extra. Our hotel reception called an auto for us; they keep drivers' numbers.</p>
<h3>11. Carry cash</h3>
<p>Don't rely on UPI. Autos and food stalls often don't accept it; ticket counters mostly take both UPI and cash.</p>
<h3>12. Dress for the sun</h3>
<p>Carry hats, sunscreen and sunglasses, and keep everyone drinking fluids. There's a lot of open ground between attractions.</p>

<h2 id="video">Watch: our 10 important tips</h2>
{yt.player("87NgM_CRD-o", "Statue of Unity - 10 Important Tips")}

<h2 id="season">When is the best time to visit?</h2>
<p><strong>September to January or February</strong>, when it isn't too hot in Gujarat. We went in September. After the monsoon the Narmada's water level drops fairly quickly, so the river cruise and water activities may be less active later in the season. If they matter to you, go earlier.</p>

<figure style="margin:30px auto;max-width:420px;text-align:center;">
<img src="images/blueprints/statue-of-unity-family.jpg" width="900" height="1200" loading="lazy" style="width:100%;height:auto;display:block;" alt="Our family of four at the base of the Statue of Unity, Ekta Nagar, in September 2023">
<figcaption style="font-size:13px;color:#7A7A7A;margin-top:8px;">Our family trip to the Statue of Unity, September 2023.</figcaption>
</figure>

<h2 id="where-to-stay">Where should a family stay?</h2>
<ul>
<li><strong><a href="where-to-stay-gujarat.html#hotel-brg-budget-stay">Hotel BRG Budget Stay</a></strong> (we stayed): a clean 3-star vegetarian hotel with big rooms, a huge park and a small play area, 15 to 20 minutes from the statue. Arriving before check-in? Leave your bags in the lobby and freshen up in the common washroom.</li>
<li><strong><a href="https://www.booking.com/hotel/in/vivanta-ekta-nagar.html" {S}>Vivanta Ekta Nagar</a></strong> (on our list): luxury.</li>
<li><strong><a href="https://www.booking.com/hotel/in/the-fern-sardar-sarovar-resort-kevadiya-gujarat.html" {S}>The Fern Sardar Sarovar Resort</a></strong> (on our list): luxury.</li>
<li><strong><a href="https://www.booking.com/hotel/in/ramada-encore-by-wyndham-statue-of-unity.html" {S}>Ramada Encore by Wyndham Statue of Unity</a></strong>, <strong><a href="https://www.booking.com/hotel/in/galaxysou.html" {S}>Fortune Statue of Unity</a></strong> and <strong><a href="https://www.booking.com/hotel/in/ginger-ekta-nagar.html" {S}>Ginger Ekta Nagar</a></strong> (on our list).</li>
</ul>
<div class="callout-box">
<p>👉 <strong>Full stay guide:</strong> <em>read <a href="where-to-stay-gujarat.html"><strong>Where to Stay near Statue of Unity &amp; Vadodara with Family</strong></a>.</em></p>
</div>

<h2 id="faq">Frequently asked questions</h2>
{faq_html}

<p><strong>Plan the rest of your trip:</strong> <a href="statue-of-unity-tickets-blueprint.html">Statue of Unity tickets: which one to buy</a> &middot; <a href="statue-of-unity-itinerary-blueprint.html">Statue of Unity 2-day itinerary with kids</a> &middot; <a href="statue-of-unity-laser-show-blueprint.html">Laser show: campus or Helipad</a></p>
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
