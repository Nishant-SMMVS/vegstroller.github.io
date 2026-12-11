"""Tap-to-play YouTube embed: shows a lazy-loaded thumbnail; the YouTube player loads only on tap."""
import html
E = html.escape
CSS = ('.yt-lite{position:relative;aspect-ratio:16/9;max-width:100%;background:#000;cursor:pointer;margin:16px 0;overflow:hidden}'
       '.yt-lite img{width:100%;height:100%;object-fit:cover;display:block;opacity:.85}'
       '.yt-lite button{position:absolute;inset:0;margin:auto;width:68px;height:48px;border:0;border-radius:12px;background:#c4302b;color:#fff;font-size:22px;cursor:pointer}'
       '.yt-lite .yt-cap{position:absolute;left:0;right:0;bottom:0;padding:8px 12px;font-size:13px;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.75))}'
       '.yt-lite iframe{position:absolute;inset:0;width:100%;height:100%;border:0}')
JS = ("document.addEventListener('click',function(e){var d=e.target.closest('.yt-lite');if(!d||d.querySelector('iframe'))return;"
      "var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+d.dataset.id+'?autoplay=1&rel=0';"
      "f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.title=d.dataset.title;d.innerHTML='';d.appendChild(f);});")
ASSETS = f'<style id="yt-lite-css">{CSS}</style>\n<script id="yt-lite-js">{JS}</script>'
def player(vid, title, caption=None):
    cap = f'<span class="yt-cap">▶ {E(caption or title)}</span>'
    return (f'<div class="yt-lite" data-id="{vid}" data-title="{E(title)}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" loading="lazy" alt="{E(title)}" width="480" height="360">'
            f'<button type="button" aria-label="Play video: {E(title)}">▶</button>{cap}</div>')
def ensure_assets(page_html):
    if 'id="yt-lite-css"' in page_html: return page_html
    return page_html.replace('</body>', ASSETS + '\n</body>', 1)
