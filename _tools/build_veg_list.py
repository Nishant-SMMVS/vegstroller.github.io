"""Render a static, search-readable list of the Veg Dining restaurants into veg-dining.html.
Reads the restaurants array from the page itself (via node) and rewrites the block between markers."""
import json, subprocess, os, html, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'veg-dining.html')
E = html.escape
s = open(P, encoding='utf-8').read()
a = s.index('const restaurants = ['); b = s.index('];', a) + 2
js = s[a:b] + '\nprocess.stdout.write(JSON.stringify(restaurants));'
rs = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)
groups = [("Pune", lambda r: r['city'] == 'Pune'), ("Mumbai", lambda r: r['city'] == 'Mumbai'),
          ("Leh, Ladakh", lambda r: r['city'] == 'Leh'),
          ("Cherrapunji, Meghalaya", lambda r: r['city'] == 'Cherrapunji'), ("Shillong, Meghalaya", lambda r: r['city'] == 'Shillong'),
          ("On the road in Meghalaya", lambda r: r['region'] == 'Meghalaya' and 'road' in r['city']), ("Chains across India", lambda r: r['region'] == 'Across India')]
def item(r):
    diets = ', '.join(l for k, l in (('jain', 'Jain'), ('vegan', 'vegan'), ('gf', 'gluten-free')) if r.get(k))
    who = f"We've eaten here · our rating {r['rating']:g}/5" if r.get('visited') else "On our list"
    where = 'Multiple outlets' if r['area'] == 'Multiple outlets' else r['area']
    bits = [E(r['cuisine']), E(r['format']), E(where)]
    if r.get('seating'): bits.append(E(r['seating']))
    line = f"<li><strong>{E(r['name'])}</strong> ({' · '.join(bits)}). {E(r['note'])}."
    if diets: line += f" Options for: {E(diets)}."
    return line + f" <em>{who}</em></li>"
out = ['<section class="veg-static" id="all-restaurants">', '<h2>All our pure-veg restaurants</h2>',
       '<p>Every place below is 100% vegetarian: no meat, no fish, no egg. "We\'ve eaten here" means our family has been; "On our list" means we haven\'t yet.</p>']
for title, f in groups:
    g = sorted([r for r in rs if f(r)], key=lambda r: (not r.get('visited'), -r['rating'], r['name']))
    if g: out += [f'<h3>{E(title)}</h3>', '<ul>'] + [item(r) for r in g] + ['</ul>']
out.append('</section>')
block = '<!-- VEG-LIST:START -->\n' + '\n'.join(out) + '\n<!-- VEG-LIST:END -->'
if '<!-- VEG-LIST:START -->' in s:
    s = re.sub(r'<!-- VEG-LIST:START -->.*?<!-- VEG-LIST:END -->', lambda m: block, s, flags=re.S)
else:
    css = '<style>.veg-static{max-width:900px;margin:10px auto 50px;padding:0 20px;font-family:"Lato",sans-serif;line-height:1.7}.veg-static h2{font-family:"Cinzel",serif;font-weight:400;font-size:26px;text-align:center}.veg-static h3{font-family:"Cinzel",serif;font-weight:400;font-size:20px;margin-top:26px;border-bottom:1px solid #E0E0E0;padding-bottom:6px}.veg-static li{margin-bottom:8px}.veg-static em{color:#7A7A7A}</style>\n'
    s = s.replace('<div class="join-club">', css + block + '\n\n<div class="join-club">', 1)
open(P, 'w', encoding='utf-8').write(s)
print('listed', len(rs))
