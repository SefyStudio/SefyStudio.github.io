#!/usr/bin/env python3
"""Builds every page of the SefyStudio site from one template, styled by assets/site.css ("Sefy" theme 2027-01: the studio's
own brand leads, with Sefy orange on brand violet, DynaPuff for headings and Figtree for text. No single game sets the look).

    python3 _build.py

Edit the page bodies below, never the generated .html files. Files starting with "_" are not published by GitHub Pages.
Pip & Pals left the site on 2026-11-04; only its privacy, support and join pages stay (unlisted) because the app links them.

Home page games: every game in SHOWN gets the same card, in that order. To add a game, describe it in GAMES and put its
key in SHOWN; the cards, the footer and the layout follow. Loom Pop!, Mix Bar and Pip & Pals are not in SHOWN because they
are not on the App Store (checked 2027-01-01: their store links answer 404).

DealCraft: only its wide promo card at the top of /dealcraft/ uses DealCraft's own "Masa" look (styles scoped to .dc-*).
DealCraft pages: /dealcraft/ (EN), /dealcraft/tr/ (TR), each with privacy, support and terms; texts in _dealcraft.py.
App Store links: Privacy /dealcraft/privacy.html (TR /dealcraft/tr/gizlilik.html), Support /dealcraft/support.html
(TR /dealcraft/tr/destek.html), Marketing /dealcraft/.
"""
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _dealcraft as D  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://sefystudio.com"
EMAIL = "support@sefystudio.com"
LOOM_STORE = "https://apps.apple.com/app/id6822636298"
PIP_STORE = "https://apps.apple.com/app/id6819880110"
MIX_STORE = "https://apps.apple.com/app/id6823995084"
MIX_LIVE = False  # Mix Bar is in App Review: the store badge says "coming soon" until it is live
DEAL_STORE = "https://apps.apple.com/app/id6835662717"
DEAL_LIVE = True  # DealCraft is on the App Store (released 2026-11-18)
APPLE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.2-1.7-3-1.9-3.6-2'
         '-1.5-.2-3 .9-3.8.9-.8 0-2-.9-3.3-.9-1.7 0-3.3 1-4.1 2.5-1.8 3.1-.5 7.6 1.3 10.1.8 1.2 1.8 2.6 3.1 2.5 1.2 0 1.7-.8 3.2-.8s1.9.8 '
         '3.2.8c1.3 0 2.2-1.2 3-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.4-1-2.4-4.2zM14 5.4c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 '
         '1 .1 2.1-.6 2.8-1.4z"/></svg>')


def ver(rel):
    """Cache-busting query from the file's content, so browsers pick up CSS/JS changes at once."""
    return hashlib.sha1(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()[:8]


def store(url, live=True, small=False):
    if not live:
        return (f'<span class="btn store soon{" small" if small else ""}" aria-disabled="true">{APPLE}'
                '<span><small>Coming soon to the</small>App Store</span></span>')
    return (f'<a class="btn store{" small" if small else ""}" href="{url}">{APPLE}'
            '<span><small>Download on the</small>App Store</span></a>')


def band(cls, inner):
    """A rounded colour panel: the top of a game's own page."""
    return f'<div class="band {cls}">{inner}</div>'


FONTS = "family=DynaPuff:wght@600..700&amp;family=Figtree:wght@400..800"
DC_FONTS = "&amp;family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,700..800&amp;family=Schibsted+Grotesk:wght@500;700&amp;family=Martian+Mono:wght@600"  # DealCraft's promo card only

# words of the shared header, contact block and footer
UI = dict(
    en=dict(games="Games", studio="Studio", contact="Contact", main="Main", other="Türkçe", hello="Say hello",
            hello_text="Ideas, bugs, press or partnerships: we read every email and answer within a day or two.", about_game="Questions about {}? ",
            copy="Copy email", copied="Copied", line="A small independent studio making games for iPhone.", over="About the game", support="Support", privacy="Privacy",
            terms="Terms", about="How we work", brand="Brand assets",
            marks="Apple, the Apple logo and iPhone are trademarks of Apple Inc. App Store is a service mark of Apple Inc."),
    tr=dict(games="Oyunlar", studio="Stüdyo", contact="İletişim", main="Ana menü", other="English", hello="Bize yaz",
            hello_text="Fikir, hata, basın ya da iş birliği: her e-postayı okuyor, bir iki gün içinde yanıtlıyoruz.", about_game="{} hakkında bir sorun mu var? ",
            copy="E-postayı kopyala", copied="Kopyalandı", line="iPhone için oyun yapan küçük, bağımsız bir stüdyo.", over="Oyun hakkında", support="Destek", privacy="Gizlilik",
            terms="Koşullar", about="Nasıl çalışıyoruz", brand="Marka dosyaları",
            marks="Apple, Apple logosu ve iPhone, Apple Inc.’in ticari markalarıdır. App Store, Apple Inc.’in hizmet markasıdır."))



def page(path, title, desc, body, game=None, current=None, image="/assets/brand/og-image.png", icon=None, extra="", noindex=False, lang="en", alt=None):
    t = UI[lang]
    home = current == "home"
    links = [("/#games", t["games"], ""), ("/#about", t["studio"], "opt"), ("#contact" if "contact-sec" in body else "/#contact", t["contact"], "")]
    if alt:
        links.append((alt[1], t["other"], "lang"))
    if alt:
        extra += f'<link rel="alternate" hreflang="{alt[0]}" href="{SITE}{alt[1]}">\n<link rel="alternate" hreflang="{lang}" href="{SITE}{path}">\n'
    icons = (f'<link rel="icon" href="{icon}">\n<link rel="apple-touch-icon" href="{icon}">' if icon else
             '<link rel="icon" href="/favicon.ico" sizes="48x48">\n<link rel="icon" type="image/png" sizes="192x192" href="/assets/brand/favicon-192.png">\n'
             '<link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">')
    nav = "".join(f'<a href="{h}"{f" class={chr(34)}{k}{chr(34)}" if k else ""}{f" lang={chr(34)}{alt[0]}{chr(34)}" if k == "lang" else ""}>{x}</a>' for h, x, k in links)
    mark = ('<img src="/assets/brand/sefy-wordmark-white.svg" alt="" width="1163" height="660">' if home else
            '<img src="/assets/brand/sefystudio-logo-horizontal.svg" alt="" width="1853" height="660">')
    fonts = FONTS + (DC_FONTS if "dc-promo" in body else "")
    foot = "".join(f'<div><h3>{g["name"]}</h3><ul>' + "".join(f'<li><a href="{h}">{t[k]}</a></li>' for k, h in FOOTER[g["cls"]][lang]) + "</ul></div>\n    " for g in GAMES if g["cls"] in SHOWN)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    html = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}<meta name="theme-color" content="{'#7b44ff' if home else '#f7f5ff'}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:url" content="{SITE}{path}">
<meta name="twitter:card" content="summary_large_image">
{icons}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&amp;display=swap">
<link rel="stylesheet" href="/assets/site.css?v={ver('assets/site.css')}">
{extra}</head>
<body{' class="home"' if home else ""}{f' data-game="{game}"' if game else ""}>
<header class="nav"><div class="wrap bar">
  <a class="logo" href="/" aria-label="SefyStudio">{mark}</a>
  <nav{' class="has-lang"' if alt else ""} aria-label="{t['main']}">{nav}</nav>
</div></header>
<main>
{body.strip()}
</main>
<footer><div class="wrap">
  <div class="cols">
    <div class="brand"><a class="logo" href="/" aria-label="SefyStudio"><img src="/assets/brand/sefy-wordmark-white.svg" alt="" width="1163" height="660" loading="lazy"></a>
      <p>{t['line']}</p></div>
    {foot}<div><h3>SefyStudio</h3><ul><li><a href="/#about">{t['about']}</a></li><li><a href="https://www.youtube.com/@sefystudio">YouTube</a></li>
      <li><a href="/brand/">{t['brand']}</a></li></ul></div>
  </div>
  <p class="legal">© <span id="year">2027</span> SefyStudio · <a href="/privacy.html">SefyStudio Publisher privacy</a> · <a href="/terms.html">terms</a> · <a href="/app-ads.txt">app-ads.txt</a><br>{t['marks']}</p>
</div></footer>
<script src="/assets/site.js?v={ver('assets/site.js')}" defer></script>
</body>
</html>
"""
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.strip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", os.path.relpath(out, ROOT))


def contact(game_name=None, lang="en"):
    t = UI[lang]
    what = t["about_game"].format(game_name) if game_name else ""
    return f"""<section id="contact" class="contact-sec"><div class="wrap">
  <div class="contact">
    <div><h2>{t["hello"]}</h2><p>{what}{t["hello_text"]}</p></div>
    <div class="copy-row"><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a><button class="btn primary" type="button" data-copy="{EMAIL}" data-done="{t["copied"]}">{t["copy"]}</button></div>
  </div>
</div></section>"""


def rail(folder, alts):
    return '<div class="rail reveal" tabindex="0" aria-label="Screenshots">' + "".join(
        f'<img src="/{folder}/img/shot-{i + 1}.webp" alt="{a}" width="660" height="1434" loading="lazy">' for i, a in enumerate(alts)) + "</div>"


LOOM_ALTS = ["Aim, pop and weave", "Fever combos", "Weave patterns", "Happy customers", "200 patterns to collect", "Your yarn shop"]
MIX_ALTS = ["Sort and mix drinks", "Serve every order", "Chain big combos", "Plan every pour", "Build your diner", "Open new places", "Top of the town", "Hundreds of levels"]

def dc_stub(text):
    return f'<div class="dc-stub" aria-hidden="true"><span>{text}</span></div>'


def dc_promo(lang="en", heading="h2", link=True):
    """DealCraft's wide promo card in its own 'Masa' look: landscape art on wide screens, portrait screenshot on phones."""
    tr = lang == "tr"
    base = "/dealcraft/tr/" if tr else "/dealcraft/"
    k, h, lead, chips, see = (("Yeni · iPhone", "Müşteri masada.<br><span>Satışı sen kapat.</span>",
                               "Bir satış eğitimi kart oyunu. Her turda bir cevap kartı oyna, satışı kapat. Her kartın arkasında gerçek bir satış tekniği var; bazıları tuzak.",
                               ["6 sektör", "180 müşteri", "13 teknik"], "Oyunu gör") if tr else
                              ("New · iPhone", "The client is seated.<br><span>You close.</span>",
                               "A sales-training card game. Play one reply card per turn and close the deal. Every card hides a real sales technique; some are traps.",
                               ["6 sectors", "180 customers", "13 techniques"], "See the game"))
    chips_html = "".join(f"<span>{c}</span>" for c in chips)
    soon, get = ("Yakında", "App Store'dan") if tr else ("Coming soon to the", "Download on the")
    badge = (f'<a class="dc-store" href="{DEAL_STORE}">{APPLE}<span><small>{get}</small>App Store</span></a>' if DEAL_LIVE else
             f'<span class="dc-store soon" aria-disabled="true">{APPLE}<span><small>{soon}</small>App Store</span></span>')
    more = f'<a class="dc-btn" href="{base}">{see}</a>' if link else ""
    p = "tr-" if tr else "en-"
    return f"""<article class="dc-promo reveal" lang="{lang}">
  <div class="dc-art">
    <img class="dc-wide" src="/dealcraft/img/{p}panel.webp" alt="" width="1000" height="871">
    <img class="dc-tall" src="/dealcraft/img/{p}shot-1.webp" alt="" width="660" height="1434" loading="lazy">
  </div>
  <div class="dc-ticket">{dc_stub("No.01 · DC-4539")}
    <div class="dc-copy">
      <p class="dc-kicker"><img src="/dealcraft/img/icon-180.png" alt="" width="40" height="40">DealCraft · {k}</p>
      <{heading} class="dc-h">{h}</{heading}>
      <p class="dc-lead">{lead}</p>
      <div class="dc-chips">{chips_html}</div>
      <div class="dc-actions">{badge}{more}</div>
    </div>
  </div>
</article>"""


GAMES = [
    dict(cls="dc", name="DealCraft", sub="Sales Training Card Game", page="/dealcraft/", icon="/dealcraft/img/icon.png", shot="/dealcraft/img/en-raw-turn.webp",
         text="Sit across from a customer, play one reply card per turn and close the deal. Every card hides a real sales technique; some are traps.",
         chips=["Card game", "180 customers", "TR + EN"], cta=store(DEAL_STORE, DEAL_LIVE, small=True)),
    dict(cls="loom", name="Loom Pop!", sub="Yarn Ball Shooter", page="/loom-pop/", icon="/loom-pop/img/icon.png", shot="/loom-pop/img/shot-1.webp",
         text="Aim, pop and weave. Match three yarn balls and every pop knits a picture on the loom, stitch by stitch.",
         chips=["Puzzle", "200 patterns", "Free"], cta=store(LOOM_STORE, small=True)),
    dict(cls="mix", name="Mix Bar", sub="Water Sort Puzzle", page="/mix-bar/", icon="/mix-bar/img/icon.png", shot="/mix-bar/img/shot-1.webp",
         text="Pour, mix and serve. Cherry on lemonade makes orange, and every full glass goes to the customer who ordered it.",
         chips=["Puzzle", "Hundreds of levels", "Free"], cta=store(MIX_STORE, MIX_LIVE, small=True)),
]


SHOWN = ("dc",)  # the games on the home page and in the footer, by their GAMES key
FOOTER = dict(
    dc=dict(en=[("over", "/dealcraft/"), ("support", "/dealcraft/support.html"), ("privacy", "/dealcraft/privacy.html"), ("terms", "/dealcraft/terms.html")],
            tr=[("over", "/dealcraft/tr/"), ("support", "/dealcraft/tr/destek.html"), ("privacy", "/dealcraft/tr/gizlilik.html"), ("terms", "/dealcraft/tr/kosullar.html")]),
    loom={k: [("over", "/loom-pop/"), ("support", "/loom-pop/support.html"), ("privacy", "/loom-pop/privacy.html")] for k in ("en", "tr")},
    mix={k: [("over", "/mix-bar/"), ("support", "/mix-bar/support.html"), ("privacy", "/mix-bar/privacy.html")] for k in ("en", "tr")})


def game_card(g):
    chips = "".join(f'<li class="chip">{c}</li>' for c in g["chips"])
    return f"""<article class="game card {g['cls']}">
      <a class="shot" href="{g['page']}" tabindex="-1" aria-hidden="true"><img src="{g['shot']}" alt="" width="660" height="1434" loading="lazy"></a>
      <div class="info">
        <div class="id"><img class="icon" src="{g['icon']}" alt="" width="96" height="96" loading="lazy"><div><h3>{g['name']}</h3><p class="sub">{g['sub']}</p></div></div>
        <p>{g['text']}</p>
        <ul class="chips">{chips}</ul>
        <div class="cta">{g['cta']}<a class="btn small" href="{g['page']}" aria-label="More about {g['name']}">More about it</a></div>
      </div>
    </article>"""


# Sefy, redrawn in two layers so the page edge can pass between body and paws (same shapes as assets/brand/sefy-mascot.svg)
_RAYS = ("M37150 47175 c-411 -60 -741 -278 -900 -595 -203 -405 -217 -827 -55 -1645 24 -121 49 -265 55 -320 6 -55 31 -176 55 -270 24 -93 52 -218 64 -276 11 -59 39 -164 60 -235 22 -71 47 -155 55 -186 9 -32 45 -115 80 -185 445 -886 1564 -620 1716 407 12 80 37 208 55 285 19 77 44 217 55 310 12 94 32 233 45 310 54 318 118 970 119 1210 3 772 -625 1305 -1404 1190z "
         "M42045 45504 c-460 -86 -690 -256 -1051 -773 -43 -63 -129 -184 -189 -270 -61 -86 -155 -222 -210 -304 -55 -81 -133 -196 -173 -255 -186 -274 -428 -694 -516 -892 -303 -685 17 -1333 659 -1335 308 0 770 244 1510 798 1210 907 1558 1535 1269 2292 -189 492 -791 835 -1299 739z "
         "M44380 40793 c-110 -8 -256 -35 -342 -62 -51 -17 -147 -43 -213 -60 -66 -17 -160 -44 -209 -61 -50 -16 -124 -40 -165 -51 -42 -12 -116 -38 -166 -59 -49 -21 -137 -54 -195 -73 -153 -52 -333 -121 -430 -167 -47 -22 -125 -55 -175 -74 -558 -210 -849 -560 -849 -1021 1 -498 349 -832 899 -865 1880 -114 2440 -53 2876 308 528 438 540 1315 25 1827 -270 269 -631 391 -1056 358z")
SEFY_BACK = f"""<div class="sefy back" aria-hidden="true"><svg viewBox="490 80 670 600"><defs>
<radialGradient id="hOr" cx=".35" cy=".25" r=".85"><stop offset="0" stop-color="#FFC765"/><stop offset=".55" stop-color="#FFA23A"/><stop offset="1" stop-color="#F57A1C"/></radialGradient>
<filter id="hBl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<clipPath id="hBody"><path d="M606 700 C596 470 610 330 700 270 C760 228 880 222 950 262 C1015 300 1040 380 1028 450 C1018 515 1006 600 1000 700 Z"/></clipPath></defs>
<g class="in"><g class="up"><g transform="scale(.25) translate(0 5136) scale(.1 -.1)"><path fill="#FFC765" d="{_RAYS}"/></g>
<path fill="url(#hOr)" d="M606 700 C596 470 610 330 700 270 C760 228 880 222 950 262 C1015 300 1040 380 1028 450 C1018 515 1006 600 1000 700 Z"/>
<g clip-path="url(#hBody)"><ellipse cx="760" cy="300" rx="110" ry="55" fill="#FFE0A0" opacity=".7" filter="url(#hBl)"/></g>
<g class="eyes" fill="#16112A"><g transform="rotate(16 831 392)"><rect class="lid" x="804" y="338" width="54" height="108" rx="27"/></g><g transform="rotate(16 942 428)"><rect class="lid" x="915" y="378" width="54" height="100" rx="27"/></g></g>
</g></g></svg></div>"""
SEFY_FRONT = """<div class="sefy front" aria-hidden="true"><svg viewBox="490 80 670 600"><defs>
<radialGradient id="hPaw" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#FFC25E"/><stop offset=".6" stop-color="#FFA23A"/><stop offset="1" stop-color="#F28420"/></radialGradient>
<filter id="hBl2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7"/></filter></defs>
<g class="in"><g class="up"><g transform="rotate(-8 604 562)"><ellipse cx="604" cy="562" rx="93" ry="60" fill="url(#hPaw)"/><ellipse cx="581" cy="535" rx="42" ry="13" fill="#FFE2A8" opacity=".75" filter="url(#hBl2)"/></g>
<g transform="rotate(14 1020 580)"><ellipse cx="1020" cy="580" rx="88" ry="62" fill="url(#hPaw)"/><ellipse cx="998" cy="552" rx="40" ry="14" fill="#FFE2A8" opacity=".75" filter="url(#hBl2)"/></g></g></g></svg></div>"""

HOME = f"""
<section class="hero">
  <div class="wrap"><div class="copy">
    <h1>We make games for iPhone.</h1>
    <p class="lead">SefyStudio is a small independent studio. The people who write, draw and test our games are the ones who answer your email.</p>
    <div class="actions"><a class="btn sun" href="#games">See our games</a><a class="btn line" href="#contact">Say hello</a></div>
  </div></div>
  {SEFY_BACK}
  <svg class="edge" viewBox="0 0 1000 100" preserveAspectRatio="none" aria-hidden="true"><path d="M0 88 C250 88 320 20 500 20 S750 88 1000 88 V101 H0Z"/></svg>
  {SEFY_FRONT}
  <button class="poke" type="button" aria-label="Poke Sefy"></button>
</section>

<section id="games"><div class="wrap">
  <div class="section-head"><h2>Our games</h2></div>
  <div class="games">{"".join(game_card(g) for g in GAMES if g["cls"] in SHOWN)}</div>
</div></section>

<section id="about" class="studio"><div class="wrap">
  <div><h2>Small studio, finished games.</h2><img class="mascot" src="/assets/brand/sefy-mascot.svg" alt="" width="1540" height="1460" loading="lazy"></div>
  <dl>
    <div><dt>Made by us, start to finish</dt><dd>Every game is written, drawn, tested and supported by the people who made it.</dd></div>
    <div><dt>No account needed</dt><dd>There is no sign-up. Your progress stays on your device.</dd></div>
    <div><dt>A person answers</dt><dd>If you write to us, someone who works on the game writes back.</dd></div>
  </dl>
</div></section>
{contact()}
"""


def game_page(cls, name, sub, tagline, live, url, video, folder, alts, features, facts, help_links):
    feats = "".join(f'<article class="feature card reveal"><img src="/{folder}/img/shot-{n}.webp" alt="{t}" width="660" height="1434" loading="lazy"><h3>{t}</h3><p>{d}</p></article>' for n, t, d in features)
    fact = "".join(f'<div class="fact"><small>{k}</small><strong>{v}</strong></div>' for k, v in facts)
    helps = "".join(f'<a class="card reveal" href="{h}"><b>{t}</b><span>{d}</span></a>' for h, t, d in help_links)
    return f"""
<section class="ghero">
  {band(cls, f'''<div class="wrap ghero-grid">
    <div class="ghero-copy">
      <img class="icon" src="/{folder}/img/icon.png" alt="{name} app icon" width="128" height="128">
      <h1>{name}</h1><p class="sub">{sub}</p>
      <p class="lead">{tagline}</p>
      <div class="actions">{store(url, live)}</div>
    </div>
    <div class="video"><video src="/{folder}/img/preview.mp4" poster="/{folder}/img/poster.jpg" muted loop playsinline autoplay preload="metadata" aria-label="{name} gameplay"></video></div>
  </div>''')}
</section>

<section><div class="wrap">
  <div class="section-head reveal"><h2>How it plays</h2></div>
  <div class="features">{feats}</div>
</div></section>

<section><div class="wrap">
  <div class="section-head reveal"><h2>Screenshots</h2></div>
  {rail(folder, alts)}
</div></section>

<section><div class="wrap">
  <div class="facts card reveal">{fact}</div>
  <div class="help">{helps}</div>
</div></section>
{contact(name)}
"""


LOOM = game_page("loom", "Loom Pop!", "Yarn Ball Shooter",
    "Shoot yarn balls into the rolling chain, match three of a colour and watch every pop race round the loom and knit a picture, stitch by stitch.",
    True, LOOM_STORE, True, "loom-pop", LOOM_ALTS,
    [(1, "Aim, pop, weave", "Match three yarn balls of a colour. Each pop sends its yarn to the loom and the picture grows."),
     (2, "Fever combos", "Chain reactions pull the yarn back and pay out coins. Six in a row and Fever starts."),
     (5, "200 patterns", "Eight collections, from Kilim Classics to Sea Life, all in your pattern book.")],
    [("Patterns", "200 in 8 collections"), ("Device", "iPhone"), ("Price", "Free, optional No Ads"), ("Languages", "10")],
    [("support.html", "Support", "Restore No Ads, coins, progress and ad choices."), ("privacy.html", "Privacy", "No accounts, no user database. Ads by Google AdMob."),
     (LOOM_STORE, "App Store", "Free download for iPhone.")])

MIX = game_page("mix", "Mix Bar", "Water Sort Puzzle",
    "Tap a glass, then another to pour. Flavours mix when you pour them: cherry on lemonade makes orange. Fill a glass with one flavour and serve the customer who ordered it.",
    MIX_LIVE, MIX_STORE, True, "mix-bar", MIX_ALTS,
    [(1, "Sort and mix", "Pour layer onto layer. Some flavours mix into new drinks, milk and cola never do."),
     (4, "Plan every pour", "Every level has a move limit. No timers, just clever moves, and every level is solvable."),
     (5, "Build your bar", "Stars renovate the diner, then open a beach bar, an ice cream parlor and a rooftop lounge.")],
    [("Levels", "Hundreds, all solvable"), ("Device", "iPhone"), ("Price", "Free, optional No Ads"), ("Languages", "10")],
    [("support.html", "Support", "How to play, purchases, progress and ad choices."), ("privacy.html", "Privacy", "No accounts, no user database. Ads by Google AdMob."),
     ("/#contact", "Contact", "Questions or ideas? Write to us.")])


# ───────────────────────── DealCraft ─────────────────────────
def deal_page(lang):
    tr = lang == "tr"
    p = "tr-" if tr else "en-"
    T = (dict(how="Neler var?", shots="Oyundan kareler", faq="Sık sorulanlar",
              feats=[(2, "Her kart bir teknik", "SPIN soruları, Hissediyorum-Hissetti-Buldu, BANT, değer çerçeveleme… Masada öğrenirsin."),
                     (3, "İnandırıcı tuzaklar", "Abartılı vaat, sahte aciliyet, kestirme yol. Kulağa doğru gelir; bedelini müşteri sonra ödetir."),
                     (5, "180 elle yazılmış müşteri", "Emlak, perakende, telekom, otomotiv, yazılım ve sigorta: her sektörde 30 bölüm."),
                     (4, "Neden doğru, neden yanlış", "Her hamleden sonra kısa bir açıklama, her bölüm sonunda bir ders kartı."),
                     (6, "Teknik Kütüphanesi", "13 teknik ve 8 tuzak; ne zaman işe yarar, ne zaman geri teper."),
                     (7, "Unvan, madalya, sertifika", "Stajyerden Satış Efsanesine unvanlar, maraton ve sıralama tablosu.")],
              facts=[("Sektör", "6"), ("Müşteri", "180"), ("Teknik", "13 + 8 tuzak"), ("Fiyat", "Ücretsiz başla, tek seferlik tam sürüm")],
              faqs=[("Ücretli mi?", "Perakende sektörü (30 bölüm) ücretsiz. Diğer sektörler, Satış Maratonu ve reklamsız oyun tek seferlik tam sürüm satın almasıyla açılır. Abonelik yoktur."),
                    ("Hesap açmam gerekir mi?", "Hayır. İlerlemen cihazında saklanır. Sıralama tablosu isteğe bağlıdır ve yalnızca bir görünen ad ister."),
                    ("İnternet gerekir mi?", "Hayır, internetsiz de oynanır. Sıralama tablosu için çevrimiçi oynanan bölümler sayılır."),
                    ("Gerçek satış eğitimi yerine geçer mi?", "DealCraft bir eğitim oyunudur. Bölümlerdeki yasal ve teknik bilgiler sadeleştirilmiştir; hukuki ya da mali tavsiye değildir.")],
              helps=[("destek.html", "Destek", "Nasıl oynanır, satın alma, sıralama."), ("gizlilik.html", "Gizlilik", "Hesap yok; reklamlar Google AdMob ile."),
                     ("kosullar.html", "Kullanım koşulları", "Lisans, tam sürüm, sıralama kuralları."), ("/dealcraft/", "English", "Read this page in English.")])
         if tr else
         dict(how="What's inside", shots="From the game", faq="Questions",
              feats=[(2, "Every card is a technique", "SPIN questions, Feel-Felt-Found, BANT, value framing… You learn it at the table."),
                     (3, "Traps that sound right", "Over-promises, fake urgency, shortcuts. They sound reasonable; the customer makes you pay later."),
                     (5, "180 hand-written customers", "Real estate, retail, telecom, automotive, software and insurance: 30 chapters each."),
                     (4, "Why it worked, or didn't", "A short explanation after every move and a lesson card after each chapter."),
                     (6, "Technique library", "13 techniques and 8 pitfalls: when each works and when it backfires."),
                     (7, "Titles, medals, certificate", "From Sales Trainee to Sales Legend, the Sales Marathon and a leaderboard.")],
              facts=[("Sectors", "6"), ("Customers", "180"), ("Techniques", "13 + 8 pitfalls"), ("Price", "Free to start, one-time full version")],
              faqs=[("Is it free?", "Retail (30 chapters) is free. The other sectors, the Sales Marathon and ad-free play come with a one-time full-version purchase. No subscription."),
                    ("Do I need an account?", "No. Your progress stays on your device. The leaderboard is optional and only asks for a display name."),
                    ("Does it need internet?", "No, it plays offline too. For the leaderboard, chapters played online count."),
                    ("Is it real sales training?", "DealCraft is a training game. Legal and technical details in the chapters are simplified; they are not legal or financial advice.")],
              helps=[("support.html", "Support", "How to play, purchases, leaderboard."), ("privacy.html", "Privacy", "No accounts; ads by Google AdMob."),
                     ("terms.html", "Terms of use", "License, full version, leaderboard rules."), ("/dealcraft/tr/", "Türkçe", "Bu sayfayı Türkçe oku.")]))
    feats = "".join(f'<article class="feature card reveal"><img src="/dealcraft/img/{p}shot-{n}.webp" alt="{t}" width="660" height="1434" loading="lazy"><h3>{t}</h3><p>{d}</p></article>' for n, t, d in T["feats"])
    rail = '<div class="rail reveal" tabindex="0" aria-label="Screenshots">' + "".join(
        f'<img src="/dealcraft/img/{p}shot-{i}.webp" alt="DealCraft screenshot {i}" width="660" height="1434" loading="lazy">' for i in range(1, 9)) + "</div>"
    fact = "".join(f'<div class="fact"><small>{k}</small><strong>{v}</strong></div>' for k, v in T["facts"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in T["faqs"])
    helps = "".join(f'<a class="card reveal" href="{h}"><b>{t}</b><span>{d}</span></a>' for h, t, d in T["helps"])
    return f"""
<section class="spotlight"><div class="wrap">{dc_promo(lang, "h1", link=False)}</div></section>
<section><div class="wrap">
  <div class="section-head reveal"><h2>{T["how"]}</h2></div>
  <div class="features dc-feats">{feats}</div>
</div></section>
<section><div class="wrap">
  <div class="section-head reveal"><h2>{T["shots"]}</h2></div>
  {rail}
</div></section>
<section><div class="wrap">
  <div class="facts card reveal">{fact}</div>
  <div class="faq card reveal"><h2>{T["faq"]}</h2>{faq}</div>
  <div class="help">{helps}</div>
</div></section>
{contact("DealCraft", lang)}
"""


def doc(title, inner):
    return f'<div class="wrap"><article class="doc card">{inner.strip()}</article></div>'


LOOM_SUPPORT = f"""
<h1>Support</h1>
<p>Questions, bugs or ideas? Email us at <a href="mailto:{EMAIL}">{EMAIL}</a>. Please tell us your device, iOS version and the level you were playing.</p>
<h2>Restore my No Ads purchase</h2>
<p>Open the shop and tap “Restore Purchases”. Use the same Apple ID you bought it with. Coin packs are consumable and cannot be restored.</p>
<h2>I bought coins but didn’t get them</h2>
<p>Close and reopen the game while online; pending purchases are delivered on launch. If they still don’t arrive, email us with the date of the purchase.</p>
<h2>My progress is gone</h2>
<p>Progress is saved on your device and, when iCloud is on for your Apple ID, backed up to your iCloud. Sign in with the same Apple ID on your new phone and open the game.</p>
<h2>Change my ad privacy choices</h2>
<p>In the EEA, UK and Switzerland, open Settings in the game and tap “Privacy Choices”. Tracking permission can be changed in iOS Settings → Privacy &amp; Security → Tracking.</p>
<h2>Request a refund</h2>
<p>Purchases are handled by Apple: visit <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
<p style="margin-top:28px"><a class="btn ghost small" href="privacy.html">Privacy Policy</a> <a class="btn ghost small" href="./">Loom Pop! home</a></p>
"""

LOOM_PRIVACY = f"""
<h1>Privacy Policy</h1>
<p><small>Loom Pop! · Last updated: October 15, 2026 · Developer: SefyStudio · Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></small></p>
<h2>The short version</h2>
<p>There are no accounts and no sign-up. We do not run servers or a user database, and we do not collect your name, email or contacts. Your progress stays on your device (and in your own iCloud). The game shows ads through Google AdMob unless you buy No Ads.</p>
<h2>What stays on your device</h2>
<p>Your progress (levels, coins, boosters, woven pieces, settings) is stored on your device. We cannot see it. Game statistics used to balance the game are only logged on your device and are not sent to us.</p>
<h2>iCloud backup</h2>
<p>If iCloud is on for your Apple ID, the game backs up your progress to your private iCloud storage (iCloud key-value storage) so you can continue on a new device. This data is stored by Apple under your Apple ID and is governed by Apple’s privacy policy. We cannot access it.</p>
<h2>Ads (Google AdMob)</h2>
<p>The game shows rewarded videos (only when you choose to watch one) and occasional full-screen ads between levels, served by Google AdMob. Google and its partners may collect and use your device’s advertising identifier (IDFA), IP address, approximate (coarse) location, ad interaction data and diagnostic data (such as crash and performance data) to deliver, measure and, with your permission, personalize ads and to prevent fraud. See <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from apps that use its services</a> and <a href="https://policies.google.com/privacy">Google’s Privacy Policy</a>.</p>
<p><b>Consent (EEA, UK, Switzerland).</b> Where required, a consent form from Google’s User Messaging Platform (UMP) asks for your choices before ads load. You can change them at any time in the game: Settings → Privacy Choices.</p>
<p><b>Tracking permission (App Tracking Transparency).</b> iOS asks whether the app may track you across other companies’ apps and websites. If you decline, the advertising identifier is not shared and you see non-personalized ads. You can change this in iOS Settings → Privacy &amp; Security → Tracking.</p>
<h2>Purchases</h2>
<p>Coin packs and the No Ads purchase are handled entirely by Apple through the App Store (StoreKit). We never see your payment details or your Apple ID. The game only learns which product was bought, so it can deliver coins or remove ads. With No Ads, no ads are shown and rewards are given without videos.</p>
<h2>Sharing pictures</h2>
<p>When you share a woven piece or your album, the game creates a picture and hands it to the iOS share sheet. Nothing is uploaded by us; the app you choose to share with handles it.</p>
<h2>Children</h2>
<p>Loom Pop! is a general-audience game and is not directed to children under 13. We do not knowingly collect personal information from children. If you believe a child has given us personal information, contact us and we will help remove it.</p>
<h2>Your rights</h2>
<p>Because we do not keep personal data about you, there is usually nothing for us to export or delete. To reset on-device data, delete the app (and, if you want, its iCloud data in iOS Settings → [your name] → iCloud → Manage Storage). For ad data held by Google, use your ad choices above or Google’s privacy tools. For any privacy question or request, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Changes</h2>
<p>If this policy changes, we will update the date above.</p>
<p style="margin-top:28px"><a class="btn ghost small" href="support.html">Support</a> <a class="btn ghost small" href="./">Loom Pop! home</a></p>
"""

# ───────────────────────── Mix Bar ─────────────────────────
MIX_SUPPORT = f"""
<h1>Support</h1>
<p>Something not working, an idea, or a level you love? Email <a href="mailto:{EMAIL}">{EMAIL}</a> (please add your iPhone model and the level number). We answer within a few days.</p>
<h2>How do I play?</h2>
<p>Tap a glass, then tap another glass to pour. A glass full of one flavour goes to the customer who ordered it. Pour Cherry onto Lemonade for Orange, Lemonade onto Blue Fizz for Kiwi, Cherry onto Blue Fizz for Grape. Milk and Cola never mix. Drinks mix only when you pour.</p>
<h2>“Wrong mix!”, what now?</h2>
<p>When a level can no longer be finished, the bar at the bottom offers Rewind (back three pours), Undo, or a free Restart.</p>
<h2>I bought something but did not get it</h2>
<p>Open the Shop and tap “Restore Purchases” at the bottom. Coin packs are delivered once per purchase; No Ads and the Starter Pack restore on every device with the same Apple Account.</p>
<h2>My progress on a new phone</h2>
<p>Turn on iCloud for your Apple Account before you open the game on the new phone; your levels, stars and bar come back automatically.</p>
<h2>Change my ad privacy choices</h2>
<p>In the EEA, UK and Switzerland, open Settings in the game and tap “Privacy Choices”. Tracking permission can be changed in iOS Settings → Privacy &amp; Security → Tracking.</p>
<h2>Request a refund</h2>
<p>Purchases are handled by Apple: visit <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
<p style="margin-top:28px"><a class="btn ghost small" href="privacy.html">Privacy Policy</a> <a class="btn ghost small" href="./">Mix Bar home</a></p>
"""

MIX_PRIVACY = f"""
<h1>Privacy Policy</h1>
<p><small>Mix Bar: Water Sort Puzzle · Last updated: October 18, 2026 · Developer: SefyStudio · Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></small></p>
<h2>The short version</h2>
<p>There are no accounts and no sign-up. We do not run a user database. Your progress stays on your device (and in your own iCloud, if it is on). The free version shows ads through Google AdMob.</p>
<h2>What stays on your device</h2>
<p>Your progress (levels, stars, coins, boosters, your bar, settings) is stored on your device. We cannot see it. Deleting the app deletes it.</p>
<h2>iCloud backup</h2>
<p>If iCloud is on for your Apple Account, the game keeps the same progress in your private iCloud storage (iCloud key-value storage) so a new phone can continue where you left off. This data is stored by Apple under your Apple Account and governed by Apple’s privacy policy. We cannot access it.</p>
<h2>Anonymous game statistics</h2>
<p>To balance the levels we may count anonymous game events (for example: a level was started, won or lost, a booster or ad was used, a purchase was made). They carry a random number made on your device, never your name, email, advertising ID or location, and they are not used for advertising or shared with advertisers. They are processed by TelemetryDeck, a privacy-focused analytics service in the EU.</p>
<h2>Ads (Google AdMob)</h2>
<p>The game shows rewarded videos (only when you choose to watch one) and occasional full-screen ads between levels, served by Google AdMob. Google and its partners may collect and use your device’s advertising identifier (IDFA), IP address, approximate (coarse) location, ad interaction data and diagnostic data (such as crash and performance data) to deliver, measure and, with your permission, personalize ads and to prevent fraud. See <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from apps that use its services</a> and <a href="https://policies.google.com/privacy">Google’s Privacy Policy</a>.</p>
<p><b>Consent (EEA, UK, Switzerland).</b> Where required, a consent form from Google’s User Messaging Platform (UMP) asks for your choices before ads load. You can change them at any time in the game: Settings → Privacy Choices.</p>
<p><b>Tracking permission (App Tracking Transparency).</b> iOS asks whether the app may track you across other companies’ apps and websites. If you decline, the advertising identifier is not shared and you see non-personalized ads. You can change this in iOS Settings → Privacy &amp; Security → Tracking.</p>
<h2>Purchases</h2>
<p>Coin packs, the Starter Pack and No Ads are bought through the Apple App Store (StoreKit). We never see your payment details or your Apple Account. The game only learns which product was bought, so it can deliver it.</p>
<h2>Game Center and reminders</h2>
<p>If you are signed in to Game Center, the game reports achievements and scores to Apple’s Game Center (Apple’s privacy policy applies). Reminders are local notifications scheduled on your device; nothing is sent to a server.</p>
<h2>Children</h2>
<p>Mix Bar is a general-audience game and is not directed to children under 13. We do not knowingly collect personal information from children. If you believe a child has given us personal information, contact us and we will help remove it.</p>
<h2>Your rights</h2>
<p>Because we do not keep personal data that identifies you, there is usually nothing for us to export or delete. To reset your progress, delete the app (and, if you want, its iCloud data in iOS Settings → [your name] → iCloud → Manage Storage). For ad data held by Google, use your ad choices above or Google’s privacy tools. For any privacy question or request, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Changes</h2>
<p>If this policy changes, we will update the date above.</p>
<p style="margin-top:28px"><a class="btn ghost small" href="support.html">Support</a> <a class="btn ghost small" href="./">Mix Bar home</a></p>
"""

PIP_SUPPORT = f"""
<h1>Support</h1>
<p>Questions, bugs or ideas? Email us at <a href="mailto:{EMAIL}">{EMAIL}</a>. Please tell us your device and OS version.</p>
<h2>Restore my Plus purchase</h2>
<p>Open the shop, tap the Plus card, then “Restore purchase”. Use the same Apple ID / Google account you bought it with.</p>
<h2>My progress is gone</h2>
<p>Progress is stored on your device only. Reinstalling the app or switching phones starts fresh. In the browser version, progress is kept in that browser; clearing site data resets it.</p>
<h2>Co-op won’t connect</h2>
<p>Every player needs an internet connection and the same 4-letter room code. App and browser players can share a room.</p>
<p style="margin-top:28px"><a class="btn ghost small" href="privacy.html">Privacy Policy</a> <a class="btn ghost small" href="/">SefyStudio home</a></p>
"""

PIP_PRIVACY = f"""
<h1>Privacy Policy</h1>
<p><small>Pip &amp; Pals: Hide &amp; Seek · Last updated: October 6, 2026 · Developer: SefyStudio · Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></small></p>
<h2>The short version</h2>
<p>There are no accounts and no sign-up. We do not run a user database. Your game progress stays on your device. The game shows ads (through Google AdMob) in the free version.</p>
<h2>What stays on your device</h2>
<p>Your progress (levels, stars, coins, hats and skins, settings) and the player name you choose are stored only on your device. We cannot see them. If you delete the app, this data is deleted with it.</p>
<h2>Co-op with friends</h2>
<p>In online co-op, the game sends your chosen character, player name and in-game movement to the friends in your room through a small relay server. Rooms are temporary: nothing is saved, and the data is discarded when the room closes. Player names are filtered for inappropriate words. Please do not use your real full name or personal details as a player name.</p>
<h2>Ads</h2>
<p>The free version shows ads served by Google AdMob. AdMob and its partners may collect and use device identifiers (such as the advertising ID), IP address, approximate location and ad interaction data to deliver and measure ads, and, with your permission, to personalize them. On iOS the app asks for your permission before tracking (App Tracking Transparency). Where required (EEA, UK, Switzerland), a consent form lets you accept, reject or manage your choices. You can change your choices in your device settings (iOS: Settings → Privacy &amp; Security → Tracking; Android: Settings → Privacy → Ads). See <a href="https://policies.google.com/technologies/partner-sites">how Google uses data</a>.</p>
<h2>Purchases</h2>
<p>The optional “Pip &amp; Pals Plus” purchase is handled entirely by the Apple App Store or Google Play. We never see your payment details. We only learn whether the purchase was made, so we can unlock Plus.</p>
<h2>Game Center</h2>
<p>On iOS, if you are signed in to Game Center, the game reports achievements and scores to Apple’s Game Center. This is governed by Apple’s privacy policy.</p>
<h2>Children</h2>
<p>Pip &amp; Pals is a general-audience game and is not directed to children under 13. We do not knowingly collect personal information from children. If you believe a child has given us personal information, contact us and we will delete it.</p>
<h2>Your rights</h2>
<p>Because we do not keep personal data about you, there is usually nothing for us to delete or export. To reset on-device data, delete the app. For any privacy question or request, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Changes</h2>
<p>If this policy changes, we will update the date above.</p>
<p style="margin-top:28px"><a class="btn ghost small" href="support.html">Support</a> <a class="btn ghost small" href="/">SefyStudio home</a></p>
"""

PIP_JOIN = f"""
<h1>Join my Pip &amp; Pals game!</h1>
<p>Your friend saved you a seat. Here is the room code:</p>
<div class="room-code" id="code">····</div>
<div class="actions-row">
  <a class="btn primary" id="open" href="pippals://join">Open in the app</a>
</div>
<p><small>Have the app? Tap “Open in the app”. If nothing happens, open Pip &amp; Pals, tap <b>Play with friends → Join</b> and type the code. No app? Get it free on the <a href="{PIP_STORE}">App Store</a>.</small></p>
<script>
(function () {{
  var m = /[?&#](?:join|code)=([A-Za-z0-9]{{4}})/.exec(location.hash + location.search), c = m ? m[1].toUpperCase() : '';
  if (c) {{ document.getElementById('code').textContent = c; document.getElementById('open').href = 'pippals://join?code=' + c; }}
  else document.getElementById('open').hidden = true;
}})();
</script>
"""

BRAND = """
<h1>Brand assets</h1>
<p>Logos and icons of SefyStudio for press and partners. Please keep the colours and proportions as they are.</p>
<div class="brand-grid">
  <a href="/assets/brand/sefystudio-logo-horizontal.svg"><img src="/assets/brand/sefystudio-logo-horizontal.svg" alt="Horizontal logo"><span>Horizontal logo · SVG</span></a>
  <a class="dark" href="/assets/brand/sefystudio-logo-horizontal-white.svg"><img src="/assets/brand/sefystudio-logo-horizontal-white.svg" alt="Horizontal logo, white"><span>For dark backgrounds · SVG</span></a>
  <a href="/assets/brand/sefy-wordmark.svg"><img src="/assets/brand/sefy-wordmark.svg" alt="Word mark"><span>Word mark · SVG</span></a>
  <a class="dark" href="/assets/brand/sefy-wordmark-white.svg"><img src="/assets/brand/sefy-wordmark-white.svg" alt="Word mark, white"><span>Word mark for dark backgrounds · SVG</span></a>
  <a href="/assets/brand/sefystudio-logo.png"><img src="/assets/brand/sefystudio-logo.png" alt="Stacked logo"><span>Stacked logo · PNG</span></a>
  <a href="/assets/brand/sefy-avatar.png"><img src="/assets/brand/sefy-avatar.png" alt="Avatar" style="border-radius:50%"><span>Avatar · PNG</span></a>
</div>
<h2>Colours</h2>
<ul class="swatches"><li><i style="background:#7B44FF"></i>Violet<br>#7B44FF</li><li><i style="background:#FFA23A"></i>Orange<br>#FFA23A</li><li><i style="background:#FFC765"></i>Sunny<br>#FFC765</li><li><i style="background:#3F3BF2"></i>Deep Blue<br>#3F3BF2</li><li><i style="background:#14101F"></i>Ink<br>#14101F</li><li><i style="background:#F7F5FF"></i>Paper<br>#F7F5FF</li></ul>
"""

NOTFOUND = """
<div class="wrap lost">
  <img src="/assets/brand/sefy-mascot.svg" alt="" width="1540" height="1460">
  <h1>Sefy can’t find that page.</h1>
  <p>The link may be old, or the address has a typo.</p>
  <a class="btn primary" href="/">Go to the home page</a>
</div>
"""

PUBLISHER_PRIVACY = f"""
<h1>Privacy Policy</h1>
<p><small>SefyStudio Publisher · Last updated: October 20, 2026 · Developer: SefyStudio · Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></small></p>
<p>SefyStudio Publisher is an internal tool run by SefyStudio. It posts SefyStudio’s own videos and posts to SefyStudio’s own accounts on YouTube, Instagram and X. It has no public users, no sign-up and no other customers.</p>
<h2>What the tool accesses</h2>
<p>Only the SefyStudio accounts that the studio owner has connected. For YouTube, the tool uses the <code>youtube.upload</code> permission to upload videos to SefyStudio’s own channel. For Instagram and X, it uses the permissions needed to read basic account information and publish SefyStudio’s own content.</p>
<h2>What we store</h2>
<p>Access tokens for these accounts are kept as encrypted environment secrets in our own production environment. They are never shared, sold or written into code, logs or public files. Videos waiting to be published are kept briefly in our own cloud storage and deleted after publishing.</p>
<h2>What we do not do</h2>
<p>We do not collect personal data about anyone else, and we do not sell or share data with third parties. We do not use data from Google APIs for advertising.</p>
<h2>Google API Services</h2>
<p>SefyStudio Publisher’s use of information received from Google APIs adheres to the <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, including the Limited Use requirements.</p>
<p>SefyStudio Publisher uses YouTube API Services. By using it you agree to be bound by the <a href="https://www.youtube.com/t/terms">YouTube Terms of Service</a>; see the <a href="https://policies.google.com/privacy">Google Privacy Policy</a> for how Google handles data.</p>
<h2>Removing access</h2>
<p>Access can be withdrawn at any time from the connected account’s security settings (for Google: <a href="https://myaccount.google.com/permissions">myaccount.google.com/permissions</a>). Stored tokens are then deleted from our environment.</p>
<h2>Changes</h2>
<p>If this policy changes, we will update the date above.</p>
<p style="margin-top:28px"><a class="btn ghost small" href="/terms.html">Terms of Service</a> <a class="btn ghost small" href="/">SefyStudio home</a></p>
"""

PUBLISHER_TERMS = f"""
<h1>Terms of Service</h1>
<p><small>SefyStudio Publisher · Last updated: October 20, 2026 · Developer: SefyStudio · Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></small></p>
<p>SefyStudio Publisher is an internal tool that publishes SefyStudio’s own content to SefyStudio’s own accounts on YouTube, Instagram and X. It is not offered to the public, and no one outside SefyStudio can sign in to it.</p>
<h2>Use</h2>
<p>The tool is used only by SefyStudio, only for its own accounts, and in line with the terms of each platform, including the <a href="https://www.youtube.com/t/terms">YouTube Terms of Service</a> and the <a href="https://developers.google.com/youtube/terms/api-services-terms-of-service">YouTube API Services Terms of Service</a>.</p>
<h2>Content</h2>
<p>SefyStudio is responsible for everything the tool publishes. The tool publishes only content SefyStudio has made or has the rights to use.</p>
<h2>No warranty</h2>
<p>The tool is provided as is, for SefyStudio’s internal use.</p>
<p style="margin-top:28px"><a class="btn ghost small" href="/privacy.html">Privacy Policy</a> <a class="btn ghost small" href="/">SefyStudio home</a></p>
"""

if __name__ == "__main__":
    page("/", "SefyStudio · Games for iPhone", "SefyStudio is a small independent studio making games for iPhone.", HOME, current="home")
    for lang, base in (("en", "/dealcraft/"), ("tr", "/dealcraft/tr/")):
        tr = lang == "tr"
        oth = "/dealcraft/" if tr else "/dealcraft/tr/"
        kw = dict(game="dc", current="deal", icon="/dealcraft/img/icon-180.png", image=f"/dealcraft/img/{lang}-og.jpg", lang=lang)
        page(base, "DealCraft: Satış Eğitimi Kart Oyunu" if tr else "DealCraft: Sales Training Card Game",
             ("Müşteri masada, satışı sen kapat. Her kart gerçek bir satış tekniği, bazıları tuzak. 6 sektör, 180 müşteri. iPhone için." if tr else
              "The client is seated, you close. Every card is a real sales technique; some are traps. 6 sectors, 180 customers. For iPhone."),
             deal_page(lang), alt=("en" if tr else "tr", oth), **kw)
        for en_name, tr_name, title_en, title_tr, body_en, body_tr in (
                ("privacy.html", "gizlilik.html", "DealCraft Privacy Policy", "DealCraft Gizlilik Politikası", D.PRIVACY_EN, D.PRIVACY_TR),
                ("support.html", "destek.html", "DealCraft Support", "DealCraft Destek", D.SUPPORT_EN, D.SUPPORT_TR),
                ("terms.html", "kosullar.html", "DealCraft Terms of Use", "DealCraft Kullanım Koşulları", D.TERMS_EN, D.TERMS_TR)):
            page(base + (tr_name if tr else en_name), title_tr if tr else title_en, (title_tr if tr else title_en) + " · SefyStudio",
                 doc("", body_tr if tr else body_en), alt=("en" if tr else "tr", oth + (en_name if tr else tr_name)), **kw)
    page("/loom-pop/", "Loom Pop! Yarn Ball Shooter", "Aim, pop and weave: match three yarn balls and knit 200 patterns. Free for iPhone.", LOOM,
         game="loom", current="loom", image="/loom-pop/img/poster.jpg", icon="/loom-pop/img/icon-180.png", extra='<meta name="apple-itunes-app" content="app-id=6822636298">\n', noindex=True)
    page("/loom-pop/support.html", "Loom Pop! Support", "Help with Loom Pop!: purchases, progress and ad choices.", doc("", LOOM_SUPPORT), game="loom", current="loom", icon="/loom-pop/img/icon-180.png")
    page("/loom-pop/privacy.html", "Loom Pop! Privacy Policy", "Privacy policy of Loom Pop! by SefyStudio.", doc("", LOOM_PRIVACY), game="loom", current="loom", icon="/loom-pop/img/icon-180.png")
    page("/mix-bar/", "Mix Bar: Water Sort Puzzle", "Pour, mix and serve: a water sort puzzle where flavours mix when you pour them. Free for iPhone.", MIX,
         game="mix", current="mix", image="/mix-bar/img/poster.jpg", icon="/mix-bar/img/icon-180.png", noindex=True)
    page("/mix-bar/support.html", "Mix Bar Support", "Help with Mix Bar: how to play, purchases, progress and ad choices.", doc("", MIX_SUPPORT), game="mix", current="mix", icon="/mix-bar/img/icon-180.png")
    page("/mix-bar/privacy.html", "Mix Bar Privacy Policy", "Privacy policy of Mix Bar: Water Sort Puzzle by SefyStudio.", doc("", MIX_PRIVACY), game="mix", current="mix", icon="/mix-bar/img/icon-180.png")
    # the first Mix Bar build links /mix-bar/support/ and /mix-bar/privacy/: forward them
    for old in ("support", "privacy"):
        os.makedirs(os.path.join(ROOT, "mix-bar", old), exist_ok=True)
        with open(os.path.join(ROOT, "mix-bar", old, "index.html"), "w", encoding="utf-8") as f:
            f.write(f'<!doctype html><meta charset="utf-8"><title>Mix Bar</title><link rel="canonical" href="/mix-bar/{old}.html">'
                    f'<meta http-equiv="refresh" content="0; url=/mix-bar/{old}.html"><a href="/mix-bar/{old}.html">Mix Bar {old}</a>')
    # Pip & Pals: not on the site any more, but the app's listing and invite links still point here (unlisted)
    page("/pip-and-pals/support.html", "Pip & Pals Support", "Help with Pip & Pals: purchases, progress and co-op.", doc("", PIP_SUPPORT), noindex=True)
    page("/pip-and-pals/privacy.html", "Pip & Pals Privacy Policy", "Privacy policy of Pip & Pals: Hide & Seek by SefyStudio.", doc("", PIP_PRIVACY), noindex=True)
    page("/pip-and-pals/join.html", "Join a Pip & Pals room", "Your friend invited you to a Pip & Pals co-op room.", doc("", PIP_JOIN), noindex=True)
    page("/privacy.html", "Privacy Policy · SefyStudio Publisher", "Privacy policy of SefyStudio Publisher, SefyStudio's internal publishing tool.", doc("", PUBLISHER_PRIVACY))  # linked by the Google / Meta consent screens of our posting tool
    page("/terms.html", "Terms of Service · SefyStudio Publisher", "Terms of service of SefyStudio Publisher, SefyStudio's internal publishing tool.", doc("", PUBLISHER_TERMS))
    page("/brand/", "Brand assets · SefyStudio", "SefyStudio logos and icons for press and partners.", doc("", BRAND))
    page("/404.html", "Page not found · SefyStudio", "This page could not be found.", NOTFOUND)
