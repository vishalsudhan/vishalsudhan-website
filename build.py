#!/usr/bin/env python3
"""Builds the static site into ./dist. Run: python3 build.py"""
import os, re, html, json, shutil
from content import SITE, FAQ, TESTIMONIALS, INDUSTRY_PAGES, CDO_FAQ, SKILLS, EXPERTISE_FAQ, BIO, TIMELINE, TOOLS, CREDENTIALS, MEDIA, CASE_STUDIES, DT_OVERVIEW
from expertise_data import PILLARS, PAGES, PAGE, PILLAR, NEEDS, REDIRECTS, SKILL_LINKS, PILLAR_PAGES

OUT = os.path.join(os.path.dirname(__file__), "dist")
E = html.escape

def logo_svg(h=34):
    s = open(os.path.join(os.path.dirname(__file__), "assets", "logo-white.svg")).read()
    return s.replace("<svg", f'<svg height="{h}" role="img" aria-label="{SITE["name"]}"', 1)

ARROW = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
CHEV = '<svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'

# Previous service slugs (Dec 2026 rename) -> current slugs
RENAMED = {"gap-analysis": "requirement-analysis", "mvp-phasing-strategy": "requirement-analysis", "mvp-strategy": "requirement-analysis", "tech-advisory": "ai-consulting-strategy", "tech-stack-advisory": "ai-consulting-strategy", "ai-implementation-integration": "workflow-automation", "ux-audits": "ui-ux-audits",
           "business-process-automation": "workflow-automation", "bi-dashboards": "data-analytics-bi", "ai-search-visibility": "ai-search-seo"}

def sp(slug):
    """Path of a service page: expertise/<group>/<service>.html"""
    return f'expertise/{PAGE[slug]["pillar"]}/{slug}.html'

def grp_url(r, pl):
    return f'{r}expertise/{pl["slug"]}.html'

def mega(r):
    cols = []
    for pl in PILLARS:
        c = f'<div><a class="mh" href="{grp_url(r, pl)}">{E(pl["title"])}{ARROW}</a><p class="mt-s">{E(pl["sub"])}</p><ul class="mx">'
        c += "".join(f'<li><a href="{r}{sp(x["slug"])}"><b>{E(x["title"])}</b><span>{E(x["desc"])}</span></a></li>' for x in pl["items"])
        cols.append(c + "</ul></div>")
    return "".join(cols)

def mobile_menu(r):
    acc = ""
    for pl in PILLARS:
        inner = f'<a class="mm-all" href="{grp_url(r, pl)}">{E(pl["sub"])}</a>' + "".join(f'<a href="{r}{sp(x["slug"])}">{E(x["title"])}</a>' for x in pl["items"])
        acc += f'<details><summary>{E(pl["title"])}</summary><div class="mm-in">{inner}</div></details>'
    return acc

NAV = [("Fractional AI Consultant", "fractional-ai-consultant.html"), ("Case Studies", "case-studies.html"), ("Insights", "insights.html"), ("About", "about.html")]

def header(r, active):
    nav = "".join(f'<a href="{r}{h}"{" aria-current=page" if active==h else ""}>{t}</a>' for t, h in NAV)
    mnav = "".join(f'<a class="mm-top" href="{r}{h}">{t}</a>' for t, h in NAV)
    return f'''<header class="hd">
<div class="hd-in">
<a class="brand" href="{r}index.html">{logo_svg(36)}</a>
<nav class="nav" aria-label="Main">
<a class="exp-btn{" on" if active.startswith("expertise") else ""}" href="{r}expertise.html" aria-expanded="false" aria-controls="mega"{' aria-current="page"' if active == "expertise" else ""}>Expertise{CHEV}</a>
{nav}
</nav>
<a class="btn btn-w hd-cta" href="{r}book-a-call.html">Book a Call</a>
<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mmenu"><span></span><span></span></button>
</div>
<div class="mega" id="mega" hidden><div class="mega-in">{mega(r)}</div></div>
<div class="mmenu" id="mmenu" hidden>
<a class="mm-label mm-link" href="{r}expertise.html">Expertise {ARROW}</a>{mobile_menu(r)}
<div class="mm-nav">{mnav}</div>
<a class="btn btn-w mm-cta" href="{r}book-a-call.html">Book a Call</a>
</div>
</header>'''

LI_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.75h4v11H3v-11Zm6.5 0h3.8v1.5h.06c.53-1 1.84-2.06 3.79-2.06 4.05 0 4.8 2.67 4.8 6.13v5.43h-4v-4.82c0-1.15-.02-2.63-1.6-2.63-1.6 0-1.85 1.25-1.85 2.55v4.9h-4v-11Z"/></svg>'

def seo_block(r, seo):
    if not seo: return ""
    h, t = seo
    return f'''<section class="seo-band" aria-label="About this page"><div class="wrap seo-in"><h2>{E(h)}</h2><p>{E(t)} <a href="{r}book-a-call.html">Book a free consultation</a>.</p></div></section>'''

AREAS_TXT = "I work on-site with businesses across Qatar, on-site or remotely across the GCC including Saudi Arabia, Kuwait, Bahrain and Oman, and remotely with clients worldwide."

# ---------- Locations ----------
# Footer "Locations" block and mega-menu "Where I work" column. Add a country here only once its page exists.
LOCATIONS = [("Qatar (Doha)", "qatar.html"), ("Fractional CDO in Qatar", "qatar/fractional-cdo.html"), ("GCC and worldwide", "gcc.html")]
WHERE = [("Qatar", "On-site in Doha, Lusail and across Qatar", "qatar.html", "On-site"),
         ("GCC", "Saudi Arabia, Kuwait, Bahrain and Oman, on-site or remote", None, "On-site or remote"),
         ("Worldwide", "Remote engagements in your time zone", None, "Remote")]

WIW_DOHA = ["On-site workshops and meetings in Doha, Lusail and across Qatar", "Face-to-face discovery with your team and vendors", "WhatsApp for quick decisions between visits", "Build and delivery by WebCastle's team"]
WIW_WORLD = ["Remote engagements across the GCC and worldwide", "Calls scheduled in your time zone", "Shared workspace, weekly check-ins and a monthly report", "On-site visits in the GCC when they add value"]

def where_i_work(r, title="Two ways to work with me"):
    def pan(k, h, t, L, lab, href, btn):
        return (f'<div class="panel wiw-p"><span class="tag">{E(k)}</span><h3>{E(h)}</h3><p>{E(t)}</p>'
                f'<ul class="ticks">{"".join(f"<li>{E(x)}</li>" for x in L)}</ul>'
                f'<div class="wiw-b"><a class="btn {btn}" href="{r}book-a-call.html#calendar">Book a call</a></div></div>')
    return (f'<div class="wiw"><div class="sec-head mt"><h2>{E(title)}</h2><p>Based in Qatar · Consulting across GCC &amp; Worldwide. On-site across Qatar, on-site or remote across the GCC, remote everywhere else.</p></div><div class="wiw-g">'
            + pan("In Doha and across Qatar", "Working with me in Doha", "On-site with your team, so decisions happen in the room.", WIW_DOHA, "Working in Qatar", "qatar.html", "btn-k")
            + pan("Across the GCC and worldwide", "Working with me remotely", "The same senior support, wherever your business is.", WIW_WORLD, "Working across the GCC", "gcc.html", "btn-k")
            + '</div></div>')

def wiw_band(r, dark=False):
    return f'<section class="band{" dark" if dark else ""}"><div class="wrap">{where_i_work(r)}</div></section>'

def delivery(r, light=True):
    t = " dark-t" if light else ""
    return f'''<div class="deliv{"" if light else " deliv-d"}"><div class="dv-h"><p class="st-k">How delivery works</p><h3>One senior point of contact. A full team behind it.</h3></div>
<div class="dv-c"><p class="dv-t"><span class="st-num">1</span>I lead</p><ul class="ticks{t}"><li>Discovery, audits and strategy</li><li>Solution design and requirements</li><li>Project oversight and quality checks</li><li>You deal with me directly, start to finish</li></ul></div>
<div class="dv-c"><p class="dv-t"><span class="st-num">2</span>WebCastle builds</p><ul class="ticks{t}"><li>Websites, apps and e-commerce</li><li>ERP, CRM and custom software</li><li>Automation, integrations and AI agents</li><li>An experienced in-house engineering team</li></ul><a class="link" href="https://www.webcastle.qa" rel="noopener" target="_blank">About WebCastle {ARROW}</a></div></div>'''

def footer(r):
    cols = "".join(
        f'<div><a class="fh" href="{grp_url(r, pl)}">{E(pl["title"])}</a><ul>' +
        "".join(f'<li><a href="{r}{sp(x["slug"])}">{E(x["title"])}</a></li>' for x in pl["items"]) +
        "</ul></div>" for pl in PILLARS)
    return f'''<footer class="ft">
<div class="wrap ft-grid">
<div class="ft-about">{logo_svg(32)}<p>{E(SITE["role"])}, based in {E(SITE["city"])} and working with clients worldwide.</p>
<p><a href="https://wa.me/{SITE["phone_wa"]}">WhatsApp {E(SITE["phone"])}</a><br><a href="mailto:{SITE["email"]}">{E(SITE["email"])}</a></p>
<a class="li-link" href="{SITE["linkedin"]}" rel="me noopener" target="_blank">{LI_ICON}Connect on LinkedIn</a></div>
{cols}
<div><p class="fh">Company</p><ul><li><a href="{r}expertise.html">All Expertise</a></li><li><a href="{r}fractional-ai-consultant.html">Fractional AI Consultant</a></li><li><a href="{r}case-studies.html">Case Studies</a></li><li><a href="{r}testimonials.html">Testimonials</a></li><li><a href="{r}insights.html">Insights</a></li><li><a href="{r}about.html">About</a></li><li><a href="{r}ai-readiness-check.html">AI Readiness Check</a></li><li><a href="{r}book-a-call.html">Book a Call</a></li></ul></div>
</div>
<div class="wrap ft-base"><span>© 2026 {E(SITE["name"])}</span><span class="ft-legal"><a href="{r}sitemap.html">Sitemap</a><a href="{r}privacy.html">Privacy</a><a href="{r}terms.html">Terms</a><button type="button" class="linkbtn" data-cookie-settings>Cookie settings</button></span></div>
</footer>'''

SITEMAP = []
GEO_AREAS = ["Qatar", "Saudi Arabia", "Kuwait", "Bahrain", "Oman"]
AREA_SERVED = [{"@type": "Country", "name": c} for c in GEO_AREAS] + [{"@type": "Place", "name": "Worldwide"}]

def abs_url(path):
    return SITE["url"] + "/" + ("" if path == "index.html" else path)

def person_ld():
    p = {"@type": "Person", "@id": SITE["url"] + "/#vishal", "name": SITE["name"], "jobTitle": "AI-first Digital Transformation Consultant",
         "worksFor": {"@type": "Organization", "name": "WebCastle", "url": "https://www.webcastle.qa"},
         "address": {"@type": "PostalAddress", "addressLocality": "Doha", "addressCountry": "QA"},
         "url": SITE["url"] + "/", "image": SITE["url"] + "/assets/vishal-hero-c.jpg",
         "knowsLanguage": ["English", "Malayalam"], "knowsAbout": ["Digital Transformation"] + [x["title"] for x in PAGES]}
    if SITE.get("linkedin"): p["sameAs"] = [SITE["linkedin"]]
    return p

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": t, **({"item": abs_url(h)} if h else {})} for i, (t, h) in enumerate(items)]}

def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

WC_URL = "https://www.webcastle.qa"
def link_webcastle(doc):
    """Link every visible 'WebCastle' mention in the body to webcastle.qa (skips head, scripts, existing links)."""
    head, sep, body = doc.partition("<body>")
    parts = re.split(r"(<[^>]+>)", body)
    skip = 0  # depth inside <a>, <script>, <style>, <title>
    for i, s in enumerate(parts):
        if s.startswith("<"):
            t = re.match(r"</?\s*([a-zA-Z0-9]+)", s)
            if t and t.group(1).lower() in ("a", "script", "style", "title", "button", "label", "option"):
                if s.startswith("</"): skip = max(0, skip - 1)
                elif not s.endswith("/>"): skip += 1
        elif not skip and "WebCastle" in s:
            parts[i] = re.sub(r"\bWebCastle\b", f'<a class="wc-link" href="{WC_URL}" target="_blank" rel="noopener">WebCastle</a>', s)
    return head + sep + "".join(parts)

def page(path, title, desc, body, active="", seo=None, ld=None, ogtype="website", img="assets/og-image.jpg", prio="0.7", lastmod="2026-11-30", preload=None, sticky=True, index=True, social_title=None, social_desc=None):
    st, sd = social_title or title.replace(" in Qatar & GCC", ""), social_desc or desc
    depth = path.count("/")
    r = "../" * depth
    url = abs_url(path)
    if index: SITEMAP.append((url, lastmod, prio))
    graph = ld or []
    ldjson = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/") if graph else ""
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Google Tag Manager -->
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('consent', 'default', {{analytics_storage: (function(){{try{{return localStorage.getItem('vs-consent')==='denied'?'denied':'granted'}}catch(e){{return 'granted'}}}})(), ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied'}});
  gtag('js', new Date());
</script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-NDFWWGSM"></script>
<!-- End Google Tag Manager -->
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{"index, follow, max-image-preview:large" if index else "noindex, follow"}">
<link rel="canonical" href="{url}">
<meta name="author" content="{E(SITE["name"])}">
<meta name="theme-color" content="#111111">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="{E(SITE["name"])}">
<meta property="og:title" content="{E(st)}">
<meta property="og:description" content="{E(sd)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE["url"]}/{img}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(st)}">
<meta name="twitter:description" content="{E(sd)}">
<meta name="twitter:image" content="{SITE["url"]}/{img}">
<link rel="icon" href="{r}assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}assets/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@500;600&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{r}assets/site.css">
{f'<link rel="preload" as="image" href="{r}{preload}">' if preload else ""}
{f'<script type="application/ld+json">{ldjson}</script>' if ldjson else ""}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header(r, active)}
<main id="main">
{body(r)}
</main>
{seo_block(r, seo)}
{footer(r)}
{sticky_cta(r) if sticky else ""}
<script src="{r}assets/site.js"></script>
</body>
</html>'''
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(link_webcastle(doc))

MAIL_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M3 6.5h18v11H3z"/><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="m3.5 7 8.5 6.5L20.5 7"/></svg>'
PIN_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3" fill="currentColor"/></svg>'
WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1 2.7.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>'

def sticky_cta(r):
    wa = f"https://wa.me/{SITE['phone_wa']}?text=" + __import__("urllib.parse").parse.quote("Hello Vishal, I found your website and would like to discuss my business.")
    return f'''<a class="wa-float" href="{wa}" aria-label="Chat with Vishal on WhatsApp">{WA_ICON}<span>Chat on WhatsApp</span></a>
<div class="mbar" role="region" aria-label="Quick contact"><a class="btn btn-line" href="{wa}">{WA_ICON}WhatsApp</a><a class="btn btn-k" href="{r}book-a-call.html">Book a free call</a></div>'''

def hook(r, title, text, label, href, light=True, second=None):
    b1 = "btn-k" if light else "btn-w"
    s = f'<a class="btn {"btn-line" if light else "btn-o"}" href="{second[1]}">{E(second[0])}</a>' if second else ""
    return f'''<div class="hook{"" if light else " hook-d"}"><div><p class="hook-t">{E(title)}</p><p>{E(text)}</p></div><div class="btns"><a class="btn {b1}" href="{href}">{E(label)}</a>{s}</div></div>'''

def cta(r, title="Let's find your first win", text="A free 30-minute call to understand where you are and what would make the biggest difference. No obligation, and you get clear next steps either way.", light=True):
    tone, b1, b2 = ("light", "btn-k", "btn-line") if light else ("dark", "btn-w", "btn-o")
    return f'''<section class="band {tone} cta-band"><div class="wrap cta-in">
<div><h2>{E(title)}</h2><p>{E(text)}</p></div>
<div class="btns"><a class="btn {b1}" href="{r}book-a-call.html#calendar">Book a free call</a><a class="btn {b2}" href="https://wa.me/{SITE["phone_wa"]}">WhatsApp me</a></div>
</div></section>'''

def crumbs(r, items):
    return '<nav class="crumbs" aria-label="Breadcrumb">' + " / ".join(
        f'<a href="{r}{h}">{E(t)}</a>' if h else f'<span>{E(t)}</span>' for t, h in items) + "</nav>"

def faq_html(items):
    return "".join(f'<details class="faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items)

# ---------- Home ----------
VDRAW = '<svg class="vdraw" viewBox="0 0 320 320" role="img" aria-label="The V from the logo: Analyze, Automate, Grow"><g transform="translate(34 30) scale(3.5)"><path class="vd-hair" d="M10 14 L36 60 L62 14" pathLength="100"/><circle class="vd-ring n0" cx="10" cy="14" r="8" pathLength="100"/><circle class="vd-ring n1" cx="36" cy="60" r="8" pathLength="100"/><circle class="vd-ring n2" cx="62" cy="14" r="8" pathLength="100"/><path class="vd-solid" d="M10 14 L36 60 L62 14"/><circle class="vd-dot n0" cx="10" cy="14" r="8"/><circle class="vd-dot n1" cx="36" cy="60" r="8"/><circle class="vd-dot n2" cx="62" cy="14" r="8"/></g><text class="vd-lb l0" x="69" y="39" text-anchor="middle">Analyze</text><text class="vd-lb l1" x="160" y="298" text-anchor="middle">Automate</text><text class="vd-lb l2" x="251" y="39" text-anchor="middle">Grow</text></svg>'

MINI_V = '''<svg class="mini-v" viewBox="0 0 320 320" role="img" aria-label="Connected V from the logo: Analyze, Automate, Grow">
<g transform="translate(34 30) scale(3.5)">
<path class="mv-line" d="M10 14 L36 60 L62 14"/>
<g class="mv-n"><circle cx="10" cy="14" r="8"/><circle cx="36" cy="60" r="8"/><circle cx="62" cy="14" r="8"/></g>
<circle class="mv-token" r="2.2"/>
</g>
<text x="69" y="39" text-anchor="middle">1 Analyze</text><text x="160" y="298" text-anchor="middle">2 Automate</text><text x="251" y="39" text-anchor="middle">3 Grow</text>
</svg>'''

def reach_section():
    """Homepage: where I work (Qatar home base, GCC, worldwide)."""
    pin = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="10" r="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
    reg = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-dasharray="3 3"/></svg>'
    glb = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M2.5 12h19M12 2.5c2.8 3 2.8 16 0 19M12 2.5c-2.8 3-2.8 16 0 19" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
    return f'''<section class="reach" aria-labelledby="reach-h"><div class="wrap">
<div class="reach-head"><div><p class="reach-k">Where I work</p><h2 id="reach-h">Based in Doha.<br>Working across the GCC and worldwide.</h2></div>
<p class="reach-sub">On-site with teams in Qatar, on-site or remote across the GCC, and remote for clients everywhere else. 250+ brands consulted globally.</p></div>
<div class="reach-g">
<div class="reach-c home"><div class="reach-ic">{pin}</div><p class="reach-t">Home base · On-site</p><h3>Qatar</h3><p>In-person workshops, discovery and reviews with your team in Doha, Lusail and across Qatar.</p></div>
<div class="reach-c"><div class="reach-ic">{reg}</div><p class="reach-t">On-site or remote</p><h3>GCC</h3><p>Saudi Arabia, UAE, Kuwait, Bahrain and Oman, with on-site visits when they add value.</p></div>
<div class="reach-c"><div class="reach-ic">{glb}</div><p class="reach-t">Remote</p><h3>Worldwide</h3><p>Europe, North America, Asia and Australia, with calls scheduled in your time zone.</p></div>
</div></div></section>'''

def home(r):
    stage = ["Analyze", "Automate", "Grow"]
    stages_html = ""
    for i, pl in enumerate(PILLARS):
        groups = " · ".join(f'<a href="{r}{sp(x["slug"])}">{E(x["title"])}</a>' for x in pl["items"])
        groups = "".join(f'<li><a href="{r}{sp(x["slug"])}">{E(x["title"])}</a></li>' for x in pl["items"])
        svc = "".join(f'<li><a href="{r}{sp(x["slug"])}"><b>{E(x["title"])}</b><span>{E(x["desc"])}</span></a></li>' for x in pl["items"])
        stages_html += f'''<a class="st-acc st-go" href="{grp_url(r, pl)}"><span class="st-ttl"><b>{E(pl["title"])}</b><span>{E(pl["sub"])}</span></span><span class="st-hl">{E(pl["headline"])}</span><span class="st-chev" aria-hidden="true"></span></a>'''
    featured = ["ai-consulting-strategy", "workflow-automation", "ai-search-seo", "process-digitization"]
    feat = "".join(f'''<a class="card" href="{r}{sp(s)}"><span class="tag">{E(PILLAR[PAGE[s]["pillar"]]["title"])}</span><h3>{E(PAGE[s]["title"])}</h3><p>{E(PAGE[s]["desc"])}</p><span class="more">Learn more {ARROW}</span></a>''' for s in featured)

    return f'''
<section class="hero dark"><div class="wrap hero-in">
<div class="hero-txt">
<p class="kicker">{E(SITE["role"][0].upper()+SITE["role"][1:])}</p>
<h1>Put AI to work in your business.</h1>
<p class="lead">I help businesses across the GCC and around the world see clearly where they stand, automate what slows them down, and build the platforms that grow them.</p>
<div class="btns"><a class="btn btn-w" href="{r}book-a-call.html">Book a free 30-minute call</a><a class="btn btn-o" href="{r}ai-readiness-check.html">Take the AI readiness check</a></div>
<p class="trust">250+ brands consulted globally · Free 30-minute call</p>
</div>
<figure class="hero-photo"><img src="{r}assets/vishal-hero-blend.jpg" width="960" height="1200" alt="Vishal Sudhan, AI-first digital transformation consultant in Doha, Qatar" fetchpriority="high"></figure>
</div></section>

{reach_section()}

<section class="band dark"><div class="wrap">
<div class="st-intro"><h2>Three stages, one direction</h2>
<p>Every engagement follows the same logic as the V in my logo: understand first, automate what matters, then grow on solid platforms.</p></div>
<div class="st-wrap"><div class="st-left"><div class="st-v">{VDRAW}</div></div>
<div class="st-accs">{stages_html}</div></div>
</div>
<div class="wrap">{hook(r, "Not sure which stage you are at?", "Answer eight quick questions and get a recommendation in two minutes.", "Take the AI readiness check", f"{r}ai-readiness-check.html")}</div>
</section>

<section class="band"><div class="wrap split">
<div><h2>Fractional AI Consultant: Your <span class="nw">90-Day</span> AI Partner.</h2>
<p>Senior AI leadership inside your business for 90 days. We find where AI pays back, build the automations and train your team to run them.</p>
<div class="btns"><a class="btn btn-k" href="{r}fractional-ai-consultant.html">Explore the 90-day programme</a><a class="btn btn-line" href="{r}book-a-call.html?topic=fractional-ai-consultant">Book a free intro call</a></div></div>
<ol class="fai-mini"><li><b>Days 1–30</b><span>Audit &amp; roadmap: AI opportunities ranked and a plan agreed</span></li><li><b>Days 31–60</b><span>Build &amp; automate: two or three automations live in your systems</span></li><li><b>Days 61–90</b><span>Train &amp; embed: team trained, results measured, handover</span></li></ol>
</div></section>

<section class="band dark wcs"><div class="wrap">
<div class="sec-head row"><div><h2>Next Step: Unlock immediate growth.</h2><p>The services that deliver the fastest, most visible results.</p></div><a class="link" href="{r}expertise.html">All expertise {ARROW}</a></div>
<div class="cards4">{feat}</div>
{hook(r, "Your challenge not listed here?", "Tell me what is slowing your business down. I will tell you honestly whether I can help.", "Book a free call", f"{r}book-a-call.html", light=False, second=("WhatsApp me", f"https://wa.me/{SITE['phone_wa']}"))}
</div></section>

<section class="band"><div class="wrap split">
<div><h2>AI Audit: Where are you leaking revenue?</h2><p>Tick what sounds like your business. Your score updates as you go.</p>
<a class="link" href="{r}ai-readiness-check.html">Take the full check {ARROW}</a></div>
<div class="quiz" data-quiz>
<label><input type="checkbox"> Enquiries arrive on phone, WhatsApp and web at the same time</label>
<label><input type="checkbox"> Your team re-types the same data into more than one system</label>
<label><input type="checkbox"> Managers cannot see sales and operations numbers in real time</label>
<label><input type="checkbox"> Calls and messages go unanswered after hours</label>
<label><input type="checkbox"> Your website rarely produces qualified enquiries</label>
<div class="q-res"><span class="q-score"><b data-score>0</b>/5</span><div class="q-txt"><p data-rec>Tick the statements that apply.</p><a class="btn btn-k q-btn" data-qsend href="{r}book-a-call.html" hidden>Discuss my result on WhatsApp</a></div></div>
</div>
</div></section>

<section class="band dark"><div class="wrap">
<div class="sec-head row"><div><h2>What clients say</h2><p>Hear it from the business owners and managers I have worked with.</p></div><a class="link" href="{r}testimonials.html">All testimonials {ARROW}</a></div>
{t_slider(r, sorted(TESTIMONIALS, key=lambda t: not t["audio"]))}
</div></section>

<section class="band"><div class="wrap split">
<div><img class="photo" src="{r}assets/vishal-speaking.jpg" width="1200" height="900" alt="Vishal Sudhan speaking at a WebCastle event" loading="lazy"><h2 class="mt">About Vishal</h2><p>I am Director for Qatar and the GCC at WebCastle, and have consulted for more than 250 brands globally. Originally from Kerala and now based in Doha, I work with owners and managing directors who want change they can measure.</p>
<a class="link" href="{r}about.html">More about me {ARROW}</a></div>
<div class="faqs"><h3 class="faq-t">Common questions</h3>{faq_html(FAQ)}<p class="faq-more">Still have a question? <a href="https://wa.me/{SITE['phone_wa']}">Ask me on WhatsApp</a></p></div>
</div></section>

<section class="band dark"><div class="wrap">
<div class="sec-head row"><div><h2>Latest insights</h2><p>Practical guides on AI, automation, data and search for business leaders in Qatar and the GCC.</p></div><a class="link" href="{r}insights.html">All insights {ARROW}</a></div>
<div class="agrid">{"".join(art_card(r, a) for a in sorted(ARTS, key=lambda a: a["date"], reverse=True)[:3])}</div>
</div></section>

{cta(r, light=True)}'''

# ---------- Expertise hub, L1, L3 ----------
def inds_for(r, slug):
    ds = [d for d in INDUSTRY_PAGES if any(s == slug for s, _ in d["solutions"])]
    if not ds: return ""
    return '<div class="reading"><h3>Popular with</h3><div class="ind-links">' + "".join(f'<a href="{r}industries/{d["slug"]}.html">{E(d["name"])}</a>' for d in ds) + "</div></div>"

def svc_faq(it):
    # Service-specific FAQs only. Shared questions (delivery partner, working outside Qatar,
    # getting started) live once on the Expertise page so service pages stay distinct.
    return it["faq"]

def detail_page(it):
    pl = PILLAR[it["pillar"]]
    def body(r):
        rel = [PAGE[s] for s in it["related"] if s in PAGE]
        lk = lambda x: f'<a href="{r}{sp(x["slug"])}">{E(x["title"])}</a>'
        ctx = f'<p class="ctx">{E(it["title"])} often goes hand in hand with {lk(rel[0])} and {lk(rel[1])}, and can lead naturally into {lk(rel[2])}.</p>' if len(rel) >= 3 else ""
        reads = [a for a in ARTS if it["slug"] in a["services"]][:3]
        reading = ('<div class="reading"><h3>Further reading</h3><ul>' + "".join(f'<li><a href="{r}insights/{a["slug"]}.html"><span class="tag">{E(a["topic"])}</span>{E(a["title"])}</a></li>' for a in reads) + "</ul></div>") if reads else ""
        steps = "".join(f'<li><span><strong>{E(t)}.</strong> {E(d)}</span></li>' for i, (t, d) in enumerate(it["steps"]))
        deliver = "".join(f'<div class="card plain"><span class="node sm"></span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in it["deliver"])
        rel_cards = "".join(f'<a class="card" href="{r}{sp(x["slug"])}"><span class="tag">{E(PILLAR[x["pillar"]]["title"])}</span><h3>{E(x["title"])}</h3><p>{E(x["desc"])}</p><span class="more">Learn more {ARROW}</span></a>' for x in rel)
        others = "".join(f'<a href="{r}{sp(x["slug"])}">{E(x["title"])}</a>' for x in PAGES if x is not it)
        bk = f'{r}book-a-call.html?topic={it["slug"]}'
        return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Expertise","expertise.html"),(pl["title"],f'expertise/{pl["slug"]}.html'),(it["title"],None)])}
<p class="kicker">{E(pl["title"])} · {E(pl["sub"])}</p><h1>{E(it["h1"])}</h1><p class="lead">{E(it["lead"])}</p>
<div class="btns"><a class="btn btn-w" href="{bk}">Discuss your project</a><a class="btn btn-o" href="https://wa.me/{SITE['phone_wa']}">WhatsApp me</a></div></div></section>
<section class="band"><div class="wrap split">
<div><h2>{"What are" if it["title"].endswith(("Agents","Audits","Dashboards")) else "What is"} {E(it["title"])}?</h2>{"".join(f'<p class="{"big" if i == 0 else ""}">{E(p)}</p>' for i, p in enumerate(it["intro"]))}{ctx}{reading}</div>
<div class="panel"><h3>Signs you need this</h3><ul class="ticks dark-t">{"".join(f"<li>{E(s)}</li>" for s in it["signs"])}</ul><p class="strong">Sound familiar?</p><a class="btn btn-k" href="{bk}">Book a free 30-minute call</a></div>
</div></section>
<section class="band dark"><div class="wrap"><div class="sec-head"><h2>What you get</h2><p>Practical deliverables you can act on, not a slide deck.</p></div>
<div class="cards4 c3 dlv">{deliver}</div>
{hook(r, f"Get a scoped plan for {it['title']}", "After a short call you receive a fixed-scope proposal with timeline and cost. No surprises.", "Request a proposal", bk, light=False)}</div></section>
<section class="band"><div class="wrap"><div class="sec-head"><h2>How it works</h2></div><ol class="steps">{steps}</ol>
<div class="split mt"><div><h2>Results you can expect</h2><ul class="ticks dark-t big-t">{"".join(f"<li>{E(o)}</li>" for o in it["outcomes"])}</ul></div>
<div><h2>Who it is for</h2><p class="big">{E(it["for_whom"])}</p><a class="link" href="{bk}">Talk about your situation {ARROW}</a></div></div>
<div class="split svc-faq"><div><h2>{E(it["title"])}: common questions</h2><p class="faq-more">Have another question? <a href="https://wa.me/{SITE['phone_wa']}">Ask on WhatsApp</a></p></div><div class="faqs">{faq_html(svc_faq(it))}</div></div>{case_links(r, it["slug"])}</div></section>
<section class="band dark"><div class="wrap"><div class="sec-head row"><div><h2>Related expertise</h2><p>Services that are often combined with {E(it["title"])}.</p></div><a class="link" href="{r}expertise.html">All expertise {ARROW}</a></div><div class="cards4 c3">{rel_cards}</div>
<div class="others"><p class="hook-t">Explore other expertise</p><div class="ind-links">{others}</div></div></div></section>
{cta(r, f"Talk about {it['title']}")}'''
    return body

# ---------- Other pages ----------

def fill(t):
    return f'<span class="fill">{E(t)}</span>' if t.startswith("[") else E(t)

def pillar_page(pl):
    pp = PILLAR_PAGES[pl["slug"]]
    nxt = PILLAR[pp["next"][0]]
    others = [x for x in PILLARS if x is not pl]
    def body(r):
        cards = "".join(f'<a class="card" href="{r}{sp(x["slug"])}"><h3>{E(x["title"])}</h3><p class="c-desc">{E(x["desc"])}</p><p>{E(x["lead"])}</p><span class="more">Learn more {ARROW}</span></a>' for x in pl["items"])
        intro = "".join(f'<p class="{"big" if i == 0 else ""}">{E(t)}</p>' for i, t in enumerate(pp["intro"]))
        oth = "".join(f'<a class="card" href="{grp_url(r, o)}"><span class="tag">{E(o["sub"])}</span><h3>{E(o["title"])}</h3><p>{E(o["tagline"])}</p><span class="more">Explore {E(o["title"])} {ARROW}</span></a>' for o in others)
        return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Expertise","expertise.html"),(pl["title"],None)])}<p class="kicker">Expertise · {E(pl["title"])}</p><h1>{E(pp["h1"])}</h1><p class="lead">{E(pl["headline"])}. {E(pl["tagline"])}</p>
<div class="btns"><a class="btn btn-w" href="{r}book-a-call.html?topic={pl["items"][0]["slug"]}">Discuss your project</a><a class="btn btn-o" href="https://wa.me/{SITE["phone_wa"]}">WhatsApp me</a></div></div></section>
<section class="band"><div class="wrap split">
<div><h2>What {E(pl["title"])} covers</h2>{intro}</div>
<div class="panel"><h3>When to start here</h3><ul class="ticks">{"".join(f"<li>{E(x)}</li>" for x in pp["when"])}</ul><a class="btn btn-k" href="{r}book-a-call.html#calendar">Book a free 30-minute call</a></div>
</div></section>
<section class="band light"><div class="wrap"><div class="sec-head"><h2>{E(pl["title"])} services</h2><p>{E(pl["sub"])}. Choose a service to see what is included, how it works and what it delivers.</p></div>
<div class="cards4{" c3" if len(pl["items"]) == 3 else " c5" if len(pl["items"]) == 5 else ""} pl-svc">{cards}</div></div></section>
<section class="band dark"><div class="wrap split">
<div><h2>What you get from this stage</h2><ul class="ticks dark-t big-t">{"".join(f"<li>{E(x)}</li>" for x in pp["outcomes"])}</ul></div>
<div><h3>Where it leads next</h3><p>{E(pp["next"][1])}</p><a class="link" href="{grp_url(r, nxt)}">Explore {E(nxt["title"])} {ARROW}</a></div>
</div></section>
<section class="band"><div class="wrap"><div class="split svc-faq nob"><div><h2>{E(pl["title"])}: common questions</h2><p class="faq-more">Have another question? <a href="https://wa.me/{SITE['phone_wa']}">Ask on WhatsApp</a></p></div><div class="faqs">{faq_html(pp["faq"])}</div></div>{where_i_work(r)}</div></section>
<section class="band light"><div class="wrap"><div class="sec-head row"><div><h2>Other areas of expertise</h2></div><a class="link" href="{r}expertise.html">All expertise {ARROW}</a></div><div class="cards4 c2">{oth}</div></div></section>
{cta(r, {"analyze": "Plan your next project with confidence", "automate": "Find out what to automate first", "grow": "Find your fastest route to growth"}[pl["slug"]], light=False)}'''
    return body

def hub(r):
    dt = DT_OVERVIEW
    rows = ""
    for pl in PILLARS:
        lis = "".join(f'<li><a href="{r}{sp(x["slug"])}"><b>{E(x["title"])}</b><span>{E(x["desc"])}</span>{ARROW}</a></li>' for x in pl["items"])
        rows += f'''<article class="pl-row" id="{pl["slug"]}"><a class="pl-box" href="{grp_url(r, pl)}"><p class="pl-sub">{E(pl["sub"])}</p><h3>{E(pl["title"])}</h3><p class="pl-hl">{E(pl["headline"])}</p><p>{E(pl["tagline"])}</p><span class="more">Explore {E(pl["title"])} {ARROW}</span></a><ul class="pl-list">{lis}</ul></article>'''
    needs = "".join(f'<tr><td>{E(n)}</td><td><a href="{r}{sp(s)}">{E(PAGE[s]["title"])} {ARROW}</a></td></tr>' for n, s in NEEDS)
    steps = "".join(f'<li><span><strong>{E(t)}.</strong> {E(d)}</span></li>' for i, (t, d) in enumerate(dt["approach"]))
    why = [("Independent advice", "Recommendations based on your goals, not on a product I need to sell."), ("AI-first delivery", "I build with AI tools every day, so projects move faster and cost less."), ("GCC focus, global reach", "Built around how Gulf businesses work, with clients worldwide: WhatsApp first, Arabic and English, local payments and rules."), ("Accountable for results", "Every engagement has measures agreed up front: hours saved, response times, revenue.")]
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Expertise",None)])}<p class="kicker">Expertise</p><h1>Digital Transformation Consulting</h1><p class="lead">{E(dt["tagline"])}</p>
<div class="btns"><a class="btn btn-w" href="{r}book-a-call.html">Book a free 30-minute call</a><a class="btn btn-o" href="{r}ai-readiness-check.html">Take the AI readiness check</a></div></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><h2>Three areas of expertise</h2><p>Analyze the plan before you build, automate what slows you down, then grow with search, conversion and a clear go-to-market. Choose an area to see how it works, or go straight to a service.</p></div>
<div class="pl-rows">{rows}</div></div></section>
<section class="band dark"><div class="wrap split">
<div><h2>What digital transformation means for your business</h2>{"".join(f'<p class="{"big" if i == 0 else ""}">{E(p)}</p>' for i, p in enumerate(dt["intro"]))}</div>
<div><h3>Signs it is time</h3><ul class="ticks">{"".join(f"<li>{E(s)}</li>" for s in dt["signs"])}</ul></div></div>
<div class="wrap"><div class="sec-head mt"><h2>How I approach it</h2></div><ol class="steps">{steps}</ol></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><h2>Which service do I need?</h2><p>Start from the problem you recognise.</p></div>
<div class="scroll"><table class="need-t"><thead><tr><th>If this sounds familiar</th><th>Start with</th></tr></thead><tbody>{needs}</tbody></table></div>
{hook(r, "Still not sure?", "Describe the problem in a few lines and I will point you to the right starting point.", "Book a free call", f"{r}book-a-call.html", second=("WhatsApp me", f"https://wa.me/{SITE['phone_wa']}"))}</div></section>
<section class="band dark"><div class="wrap"><div class="sec-head"><h2>Why work with me</h2></div><div class="cards4">{"".join(f'<div class="card plain"><h3>{E(a)}</h3><p>{E(c)}</p></div>' for a, c in why)}</div></div></section>
<section class="band"><div class="wrap"><div class="split svc-faq nob"><div><h2>Digital transformation: common questions</h2><p class="faq-more">Have another question? <a href="https://wa.me/{SITE['phone_wa']}">Ask on WhatsApp</a></p></div><div class="faqs">{faq_html(EXPERTISE_FAQ + dt["faq"])}</div></div>{where_i_work(r)}</div></section>{cta(r, light=False)}'''

FAI_PHASES = [
    ("Days 1–30", "Audit & roadmap", ["Interviews with leadership and the teams doing the work", "Workflows, systems and data reviewed", "AI opportunities ranked by value, cost and speed", "A 90-day plan with targets, signed off by you"]),
    ("Days 31–60", "Build & automate", ["Two or three high-value automations built", "Connected to your ERP, CRM, email and WhatsApp", "Tested on real work with the people who use them", "Delivered with WebCastle's engineering team"]),
    ("Days 61–90", "Train & embed", ["Your team trained, with simple guides", "Internal AI champions named in each team", "Results measured against the day-one targets", "Handover and a plan for what comes next"]),
]

def cdo(r):
    comp = [("Commitment", "90 days, fixed scope", "Permanent full-time role", "Per project"),
            ("Cost model", "One agreed fee", "Executive salary and benefits", "Project fees, often with upsell"),
            ("Independence", "Works for you, vendor-neutral", "Works for you", "Sells its own services"),
            ("Speed to start", "Two weeks", "Months of hiring", "Weeks"),
            ("Plans, builds and trains", "Yes, end to end", "Plans, then needs a team", "Builds, rarely plans or trains")]
    rows = "".join(f'<tr><td>{E(a)}</td><td class="hl">{E(b_)}</td><td>{E(c)}</td><td>{E(d)}</td></tr>' for a, b_, c, d in comp)
    ph = "".join(f'<div class="card plain fai-ph"><p class="st-k">{E(d)}</p><h3>{E(t)}</h3><ul class="ticks">{"".join(f"<li>{E(x)}</li>" for x in L)}</ul></div>' for d, t, L in FAI_PHASES)
    gets = [("A ranked AI plan", "Every opportunity in your business scored, with the first projects chosen and costed."),
            ("Working automations", "Two or three automations live in your systems, not left as a pilot."),
            ("A trained team", "Staff who use the new tools every day, with named AI champions."),
            ("Clear results", "Hours saved, faster responses or extra revenue, measured against day-one targets."),
            ("Simple AI rules", "Guidance on data, privacy and approved tools for your whole team."),
            ("A next-step plan", "What to automate next, whether your team runs it or we continue together.")]
    gc = "".join(f'<div class="card plain"><span class="node sm"></span><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in gets)
    tm = TESTIMONIALS[0] if TESTIMONIALS else None
    quote = f'<section class="band dark"><div class="wrap"><div class="sec-head row"><div><h2>What clients say</h2></div><a class="link" href="{r}testimonials.html">All testimonials {ARROW}</a></div><div class="t-grid t-solo">{t_card(r, tm)}</div></div></section>' if tm else ""
    wa = SITE['phone_wa']
    return (f'<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Fractional AI Consultant",None)])}<p class="kicker">90-day AI programme</p><h1>Fractional AI Consultant</h1><p class="lead">Senior, C-suite-level AI leadership inside your business for 90 days: we find where AI pays back, build the automations and train your team to run them. Backed by WebCastle&#39;s engineering team, on-site in Doha and remote across the GCC and worldwide.</p>\n'
f'<div class="btns"><a class="btn btn-w" href="{r}book-a-call.html?topic=fractional-ai-consultant">Book a free intro call</a><a class="btn btn-o" href="https://wa.me/{wa}">WhatsApp me</a></div></div></section>\n'
f'<section class="band"><div class="wrap split">\n'
f'<div><h2>What is a Fractional AI Consultant?</h2><p class="big">A Fractional AI Consultant is a senior AI and digital lead who works inside your business part-time, for a fixed 90 days, to plan, build and roll out AI and automation.</p><p>Most businesses do not need a full-time Chief AI or Digital Officer, and many AI projects stall because nobody senior owns them from plan to daily use. This programme fills that gap. I lead the work from the first workshop to the day your team runs the new automations on its own, and every step is measured against targets we agree at the start.</p></div>\n'
f'<div class="panel"><h3>Signs this programme fits</h3><ul class="ticks dark-t"><li>You know AI matters but nobody owns it</li><li>Your team loses hours to manual, repetitive work</li><li>AI tools were tried but never reached daily use</li><li>Daily work runs on spreadsheets and WhatsApp groups</li><li>You want results in months, not a long transformation</li></ul><p class="strong">Sound familiar?</p><a class="btn btn-k" href="{r}book-a-call.html?topic=fractional-ai-consultant">Talk it through on a free call</a></div>\n'
f'</div></section>\n'
f'<section class="band dark"><div class="wrap"><div class="sec-head"><h2>How the 90 days work</h2><p>Three phases, each with a clear output, so you always know what is happening and what comes next.</p></div><div class="cards4 c3">{ph}</div></div></section>\n'
f'<section class="band"><div class="wrap"><div class="sec-head"><h2>What you have at the end</h2><p>Practical results your team keeps using, not a slide deck.</p></div><div class="cards4 c3">{gc}</div></div></section>\n'
f'<section class="band dark"><div class="wrap"><div class="sec-head"><h2>Fractional AI Consultant vs full-time hire vs agency</h2><p>How the options compare for a growing business.</p></div>\n'
f'<div class="scroll"><table class="cmp-t"><thead><tr><th></th><th class="hl">Fractional AI Consultant</th><th>Full-time hire</th><th>Agency</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>\n'
f'<section class="band"><div class="wrap split">\n'
f'<div><h2>After the 90 days</h2><p class="big">Your team runs the new automations on its own. If you want to keep going, I can stay on a light monthly arrangement.</p><p>That usually means adding new automations, reviewing results with leadership and guiding bigger decisions such as an ERP, CRM or app investment. It is optional, with no lock-in.</p></div>\n'
f'<div><h2>Who it is for</h2><p class="big">Owner-led and growing businesses in Qatar, across the GCC and worldwide.</p><p>Typically companies in services, trading, facilities, hospitality, education and similar sectors, with real day-to-day volume and teams that spend too much time on manual work. I work on-site in Doha and remotely everywhere else.</p></div>\n'
f'</div>\n'
f'<div class="wrap"><div class="sec-head mt"><h2>How it starts</h2></div><ol class="steps"><li><span>Free 30-minute call about your goals</span></li><li><span>Short proposal with scope, fee and targets</span></li><li><span>Day 1: kick-off workshop with your leadership</span></li><li><span>Day 90: results reviewed and handed over</span></li></ol>\n'
f'{where_i_work(r)}</div></section>\n'
f'{quote}\n'
f'<section class="band"><div class="wrap split svc-faq nob"><div><h2>Fractional AI Consultant: common questions</h2><p class="faq-more">Have another question? <a href="https://wa.me/{wa}">Ask on WhatsApp</a></p></div><div class="faqs">{faq_html(CDO_FAQ)}</div></div></section>\n'
f'{cta(r, "Ready to put AI to work in the next 90 days?", light=False)}')


# ---------- Location pages ----------
QATAR_FAQ = [
    ("Do you meet clients in person in Qatar?", "Yes. I am based in Doha, so discovery workshops, leadership meetings and vendor reviews can happen at your office in Doha, Lusail or elsewhere in Qatar. Day-to-day work often runs on calls and WhatsApp, which keeps things moving between visits."),
    ("Can the systems you deliver work in Arabic?", "Yes. Customer-facing systems such as AI agents, WhatsApp flows and websites can be delivered in Arabic and English. Engagements and reporting run in English."),
    ("How do you handle data protection in Qatar?", "Projects are planned with Qatar's personal data protection law in mind (Law No. 13 of 2016, often called the PDPPL): what data is collected, where it is stored and who can access it. For legal sign-off, I work alongside your legal adviser."),
    ("Who delivers the build work?", "My usual delivery partner is WebCastle, where I am Director for Qatar and the GCC. If you already have a vendor, or another team is a better fit, I am happy to work with them instead."),
    ("Do you also work outside Qatar?", "Yes. I work on-site or remotely across the GCC, including Saudi Arabia, Kuwait, Bahrain and Oman, and remotely with clients worldwide."),
]
QATAR_CDO_FAQ = [
    ("How much does a Fractional CDO cost in Qatar?", "It depends on the engagement level and the days involved each month. Pricing is shared after a short call. You pay a monthly fee, a fraction of a full-time C-level hire, with no recruitment, relocation or visa costs."),
    ("Do you work on-site in Doha?", "Yes. I am based in Doha, so workshops, steering meetings and vendor reviews happen at your office when they add value. Day-to-day leadership runs on calls, WhatsApp and a monthly leadership report."),
    ("Fractional CDO or a full-time CDO in Qatar?", "A Fractional CDO suits growing businesses that need senior digital leadership now but not five days a week. When you are ready for a full-time leader, I can help define the role, interview candidates and hand over."),
    ("Can a Fractional CDO help with data protection?", "Yes. Data governance is part of the roadmap, planned with Qatar's personal data protection law (PDPPL) in mind. For legal sign-off, I work alongside your legal adviser."),
    ("Do you work with family-owned and owner-led businesses?", "Yes. Owner-led and family businesses are a common fit: decisions are made quickly, and a part-time digital leader can give the owner one trusted point of contact for every digital project."),
    ("Is the engagement in English or Arabic?", "Engagements and reporting run in English. Customer-facing systems, such as AI agents, WhatsApp flows and websites, can be delivered in Arabic and English."),
]
QA_SECTORS = ["Exchange and remittance", "Healthcare and clinics", "Retail and e-commerce", "Real estate and property", "Hospitality", "Trading and distribution"]

def qatar(r):
    pil = {"analyze": "Before you sign for an ERP, CRM, app or website, I check the requirements, scope and vendor proposals so you pay only for what you need.",
           "automate": "AI agents that answer calls and WhatsApp in Arabic and English, workflows that end re-typing, and dashboards your managers can read on their phones.",
           "grow": "Get found on Google and in AI assistants when people in Qatar search for what you offer, and turn more visitors into enquiries."}
    cards = "".join(f'<a class="card" href="{grp_url(r, pl)}"><span class="tag">{E(pl["sub"])}</span><h3>{E(pl["title"])}</h3><p>{E(pil[pl["slug"]])}</p><span class="more">Explore {E(pl["title"])} {ARROW}</span></a>' for pl in PILLARS)
    svcs = "".join(f'<a href="{r}{sp(x["slug"])}">{E(x["title"])}</a>' for x in PAGES)
    tm = TESTIMONIALS[0] if TESTIMONIALS else None
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Qatar",None)])}<p class="kicker">Locations · Qatar</p><h1>Digital Transformation and AI Consultant in Qatar</h1>
<p class="lead">I am based in Doha and work on-site with businesses across Qatar: auditing systems, automating manual work with AI and building the platforms that help you grow. You deal with me directly, and WebCastle's team delivers the build.</p>
<div class="btns"><a class="btn btn-w" href="{r}book-a-call.html">Book a free 30-minute call</a><a class="btn btn-o" href="https://wa.me/{SITE['phone_wa']}">WhatsApp me</a></div></div></section>
<section class="band"><div class="wrap split">
<div><h2>Working with businesses in Qatar</h2><p class="big">If you run a business in Qatar and want technology to deliver measurable results, I help you decide what to fix first, automate what slows your team down and keep every digital project on track.</p>
<p>Qatar National Vision 2030 and the country's push to digitise services are raising what customers expect. Most of the businesses I meet are not short of software. They are short of a clear plan, one owner for digital decisions, and systems that talk to each other.</p></div>
<div class="panel"><h3>Why a Doha-based consultant</h3><ul class="ticks dark-t"><li>On-site workshops and meetings in Doha, Lusail and across Qatar</li><li>Built around how Qatar businesses work: WhatsApp first, Arabic and English customers</li><li>Projects planned with Qatar's data protection law (PDPPL) in mind</li><li>One senior contact, with WebCastle delivering the build</li></ul><a class="btn btn-k" href="{r}book-a-call.html#calendar">Book a free 30-minute call</a></div>
</div></section>
<section class="band dark"><div class="wrap"><div class="sec-head"><h2>What I help Qatar businesses with</h2><p>Three stages: understand first, automate what matters, then grow on solid platforms.</p></div>
<div class="cards4 c3">{cards}</div>
<div class="others"><p class="hook-t">All services</p><div class="ind-links">{svcs}</div></div>
{hook(r, "Fractional CDO in Qatar", "Senior digital leadership a few days a month, on-site in Doha, for a monthly fee instead of a full-time salary.", "Explore Fractional CDO in Qatar", f"{r}qatar/fractional-cdo.html", light=False)}</div></section>
<section class="band"><div class="wrap"><div class="sec-head"><h2>Sectors I work with in Qatar</h2><p>The same methods apply to most businesses. These are the sectors where they come up most.</p></div>
<div class="ind-links">{"".join(f"<span>{E(x)}</span>" for x in QA_SECTORS)}</div>
{"".join(f'<p class="ctx">Case study: <a href="{r}case-studies/{c["slug"]}.html">{E(c["result"])}</a> ({E(c["client"])})</p>' for c in CASE_STUDIES if "Qatar" in c.get("location", ""))}
{delivery(r)}</div></section>
{f'''<section class="band dark"><div class="wrap"><div class="sec-head row"><div><h2>What clients say</h2></div><a class="link" href="{r}testimonials.html">All testimonials {ARROW}</a></div><div class="t-grid t-solo">{t_card(r, tm)}</div></div></section>''' if tm else ""}
<section class="band"><div class="wrap"><div class="split svc-faq nob"><div><h2>Working in Qatar: common questions</h2><p class="faq-more">Have another question? <a href="https://wa.me/{SITE['phone_wa']}">Ask on WhatsApp</a></p></div><div class="faqs">{faq_html(QATAR_FAQ)}</div></div>
<p class="ctx">Outside Qatar? See how I <a href="{r}gcc.html">work across the GCC and worldwide</a>.</p></div></section>
{cta(r, "Let's find your first win in Qatar", light=False)}'''

GCC_FAQ = [
    ("Which GCC countries do you work in?", "I am based in Qatar and work with businesses in Saudi Arabia, Kuwait, Bahrain and Oman, on-site when it adds value and remotely day to day. I also work remotely with clients outside the GCC."),
    ("Do you travel for workshops and meetings?", "Yes, when being in the room matters, such as a discovery workshop, a leadership session or a vendor review. Most day-to-day work runs on calls, WhatsApp and shared workspaces, which keeps costs down and decisions quick."),
    ("How do you handle data protection in different GCC countries?", "Each GCC country has its own data protection rules, and Saudi Arabia, Bahrain and Oman each have a dedicated personal data protection law. Projects are planned around the rules that apply to your business, and I work alongside your legal adviser for sign-off."),
    ("Who delivers the build work?", "My usual delivery partner is WebCastle, where I am Director for Qatar and the GCC, and which serves clients in more than 20 countries. If you already have a vendor, I am happy to work with them instead."),
    ("Do you work with clients outside the GCC?", "Yes. Audits, roadmaps, AI and automation projects and Fractional CDO leadership all run remotely, with calls scheduled in your time zone. I am based in Doha (GMT+3), which overlaps with business hours in Europe, Africa and much of Asia."),
    ("Which language do you work in?", "Engagements and reporting run in English. Customer-facing systems, such as AI agents, WhatsApp flows and websites, can be delivered in Arabic and English."),
]
GCC_COUNTRIES = [("Saudi Arabia", "Vision 2030", "Large digital programmes, fast-growing e-commerce and strong demand for AI and automation."),
                 ("Kuwait", "New Kuwait 2035", "Businesses modernising core systems and moving customer service to digital channels."),
                 ("Bahrain", "Economic Vision 2030", "A compact, connected market where digital-first service is a real advantage."),
                 ("Oman", "Vision 2040", "Growing investment in technology as a driver of diversification across sectors.")]

def gcc(r):
    cards = (f'<a class="card" href="{r}qatar.html"><span class="tag">Home base · On-site</span><h3>Qatar</h3><p>Based in Doha. On-site with your team across Qatar.</p><span class="more">Working in Qatar {ARROW}</span></a>'
             + "".join(f'<div class="card plain"><span class="tag">{E(v)} · On-site or remote</span><h3>{E(c)}</h3><p>{E(d)}</p></div>' for c, v, d in GCC_COUNTRIES))
    world = ["Free 30-minute call, scheduled in your time zone", "Remote discovery: system walkthroughs, data review and team interviews", "A roadmap and fixed-scope proposal with timeline and cost", "Delivery with weekly check-ins and a monthly report to leadership"]
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("GCC and worldwide",None)])}<p class="kicker">Locations · GCC and worldwide</p><h1>Digital Transformation and AI Consultant for the GCC</h1>
<p class="lead">Based in Qatar, I work with businesses across Saudi Arabia, Kuwait, Bahrain and Oman, on-site when it matters and remotely day to day, and with clients worldwide. Audits, AI and automation, digital platforms and Fractional CDO leadership, delivered with WebCastle's team.</p>
<div class="btns"><a class="btn btn-w" href="{r}book-a-call.html#calendar">Book a call in your time zone</a><a class="btn btn-o" href="https://wa.me/{SITE['phone_wa']}">WhatsApp me</a></div></div></section>
<section class="band"><div class="wrap split">
<div><h2>One region, different priorities</h2><p class="big">Every GCC country has a national vision that puts digital transformation at its centre. What changes from country to country is the pace, the regulations and what customers expect.</p>
<p>I help businesses across the region make clear decisions about systems, data and AI: what to fix first, which vendors to trust, and how to turn technology spend into measurable results. The method stays the same. The local context shapes the plan.</p></div>
<div class="panel"><h3>How I work across the GCC</h3><ul class="ticks dark-t"><li>On-site workshops and leadership sessions when they add value</li><li>Remote day to day: calls, WhatsApp and shared workspaces</li><li>Projects planned around each country's data protection rules</li><li>One senior contact, with WebCastle delivering the build</li></ul><a class="btn btn-k" href="{r}book-a-call.html#calendar">Book a free 30-minute call</a></div>
</div></section>
<section class="band dark"><div class="wrap"><div class="sec-head"><h2>Where I work in the GCC</h2><p>Based in Qatar, working on-site or remotely across the region.</p></div>
<div class="cards4 c3">{cards}</div></div></section>
<section class="band"><div class="wrap split">
<div><h2>Working with clients worldwide</h2><p class="big">Outside the GCC, every service and the Fractional CDO engagement run remotely.</p><p>I am based in Doha (GMT+3), which overlaps with business hours in Europe, Africa and much of Asia. For other regions, calls are scheduled around your working day.</p></div>
<div class="panel"><h3>How a remote engagement works</h3><ul class="ticks dark-t">{"".join(f"<li>{E(x)}</li>" for x in world)}</ul><a class="btn btn-k" href="{r}book-a-call.html#calendar">Book a call in your time zone</a></div>
</div></section>
<section class="band dark"><div class="wrap"><div class="sec-head"><h2>What I can help with</h2><p>Three stages: understand first, automate what matters, then grow on solid platforms.</p></div>
<div class="cards4 c3">{"".join(f'<a class="card" href="{grp_url(r, pl)}"><span class="tag">{E(pl["sub"])}</span><h3>{E(pl["title"])}</h3><p>{E(pl["tagline"])}</p><span class="more">Explore {E(pl["title"])} {ARROW}</span></a>' for pl in PILLARS)}</div>
{hook(r, "Fractional CDO", "Senior digital leadership a few days a month, on-site in Qatar or remote across the GCC and worldwide.", "Explore Fractional CDO", f"{r}fractional-cdo.html", light=False)}</div></section>
<section class="band"><div class="wrap"><div class="split svc-faq nob"><div><h2>Working across the GCC: common questions</h2><p class="faq-more">Have another question? <a href="https://wa.me/{SITE['phone_wa']}">Ask on WhatsApp</a></p></div><div class="faqs">{faq_html(GCC_FAQ)}</div></div>
<p class="ctx">Based in Qatar? See how I <a href="{r}qatar.html">work with businesses in Qatar</a>.</p></div></section>
{cta(r, "Let's find your first win, wherever you are", light=False)}'''

def qatar_cdo(r):
    how = [("On-site when it matters", "Workshops, steering meetings and vendor reviews at your office in Doha, Lusail or West Bay."),
           ("Remote day to day", "Calls, WhatsApp for quick decisions and a monthly report to leadership."),
           ("Delivery through WebCastle", "Build work by WebCastle's team, or by your existing vendors. My advice stays vendor-neutral.")]
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Qatar","qatar.html"),("Fractional CDO in Qatar",None)])}<p class="kicker">Fractional CDO · Based in Doha · On-site across Qatar</p><h1>Fractional CDO in Qatar</h1>
<p class="lead">A Fractional CDO in Qatar is a senior digital leader who joins your company part-time, a few days a month, to own your digital roadmap, manage technology vendors and guide AI adoption. You pay a monthly fee instead of a full-time C-level salary. I am based in Doha and work with your team on-site.</p>
<div class="btns"><a class="btn btn-w" href="{r}book-a-call.html?topic=fractional-cdo">Book a CDO intro call</a><a class="btn btn-o" href="https://wa.me/{SITE['phone_wa']}">WhatsApp me</a></div></div></section>
<section class="band"><div class="wrap split">
<div><h2>Why Qatar companies are hiring a Fractional CDO</h2><p class="big">Businesses in Qatar are investing in ERP, CRM, apps, AI and e-commerce faster than they can hire senior digital leaders.</p>
<p>Qatar National Vision 2030 and the country's push to digitise services are raising customer expectations, and Qatar's personal data protection law (PDPPL) adds responsibility for how customer data is handled. Many companies end up with several vendors, several projects and no single owner. A Fractional CDO gives you that owner, without a full-time executive hire.</p></div>
<div class="panel"><h3>Common situations in Qatar</h3><ul class="ticks dark-t"><li>An ERP or CRM rollout led by the vendor, not by you</li><li>Several agencies and freelancers, with no one coordinating them</li><li>Owners making digital decisions between everything else</li><li>Interest in AI and WhatsApp automation, but no plan</li><li>A full-time digital leader is hard to justify yet</li></ul><p class="strong">Sound familiar?</p><a class="btn btn-k" href="{r}book-a-call.html?topic=fractional-cdo">Talk it through on a free call</a></div>
</div></section>
<section class="band dark"><div class="wrap"><div class="sec-head"><h2>How it works in Doha</h2></div>
<div class="cards4 c3">{"".join(f'<div class="card plain"><span class="node sm"></span><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in how)}</div></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><h2>Three ways to engage</h2><p>Start at the level that fits today and change as you grow. Pricing is shared after a short call.</p></div><div class="tiers">{cdo_tiers(r)}</div>
<p class="ctx">See the full <a href="{r}fractional-cdo.html">Fractional CDO service</a>, including how it compares with a full-time CDO or an agency.</p></div></section>
<section class="band dark"><div class="wrap"><div class="sec-head"><h2>Who it is for in Qatar</h2><p>Owner-led and growing businesses with several digital projects, systems or vendors to manage, in sectors such as:</p></div>
<div class="ind-links">{"".join(f"<span>{E(x)}</span>" for x in QA_SECTORS)}</div></div></section>
<section class="band"><div class="wrap"><div class="split svc-faq nob"><div><h2>Fractional CDO in Qatar: common questions</h2><p class="faq-more">Have another question? <a href="https://wa.me/{SITE['phone_wa']}">Ask on WhatsApp</a></p></div><div class="faqs">{faq_html(QATAR_CDO_FAQ)}</div></div>
<p class="ctx">Outside Qatar? See the <a href="{r}fractional-cdo.html">Fractional CDO service</a> and how I <a href="{r}gcc.html">work across the GCC and worldwide</a>. More about <a href="{r}qatar.html">working with businesses in Qatar</a>.</p></div></section>
{cta(r, "Is a Fractional CDO right for your business in Qatar?", light=False)}'''

def about(r):
    tl = "".join(f'<li><span class="tl-p">{fill(p)}</span><div><h3>{fill(ro)}</h3>{f'<p class="tl-o">{fill(o)}</p>' if o else ""}<p>{fill(n)}</p></div></li>' for p, ro, o, n in TIMELINE)
    tools = "".join(f"<li>{E(t)}</li>" for t in TOOLS)
    creds = ('<h3>Credentials</h3><ul class="ticks dark-t">' + "".join(f"<li>{E(c)}</li>" for c in CREDENTIALS) + "</ul>") if CREDENTIALS else ""
    media = "".join(f'<figure class="media"><img class="photo" src="{r}{m[2]}" width="1200" height="900" alt="{E(m[0])}" loading="lazy"><figcaption><b>{E(m[0])}</b><span>{E(m[1])}</span></figcaption></figure>' for m in MEDIA)
    pr = [("Audit before AI", "Every engagement starts with evidence, not a tool."), ("Built around your customers", "Phone and WhatsApp come first in the GCC, so they come first in my designs."), ("Measured in hours and riyals", "Each change has a number we agree on up front."), ("Your team stays in control", "Systems hand over to people, and you own your data.")]
    return f'''<section class="phero dark"><div class="wrap ab-hero"><div>{crumbs(r,[("Home","index.html"),("About",None)])}<h1>About Vishal Sudhan</h1><p class="lead">AI-first digital transformation consultant in Doha, Qatar, with experience consulting 250+ brands globally. I help owners and managing directors turn systems, data and AI into measurable growth.</p><div class="btns"><a class="btn btn-w" href="{r}book-a-call.html">Book a free call</a><a class="btn btn-o" href="{SITE["linkedin"]}" rel="me noopener" target="_blank">LinkedIn</a></div></div><img class="ab-portrait" src="{r}assets/vishal-hero-c.jpg" width="960" height="1200" alt="Vishal Sudhan, digital transformation consultant in Doha"></div></section>
<section class="band"><div class="wrap split">
<div><h2>In short</h2><p class="big">{E(BIO)}</p></div>
<div class="panel"><h3>At a glance</h3><ul class="facts"><li><span>Experience</span>250+ brands consulted globally</li><li><span>Based in</span>Doha, Qatar</li><li><span>Serving</span>Clients worldwide, from Doha</li><li><span>Role</span><div>Director, Qatar &amp; GCC, WebCastle</div></li><li><span>Focus</span>AI, automation, systems, platforms</li><li><span>Languages</span>English, Malayalam</li><li><span>Origin</span>Kerala, India</li></ul><a class="li-link dk-t" href="{SITE["linkedin"]}" rel="me noopener" target="_blank">{LI_ICON}View my LinkedIn profile</a></div>
</div></section>
<section class="band dark"><div class="wrap split">
<div><h2>My story</h2><p class="big">I grew up in Kerala and now work from Doha, helping businesses across Qatar and the GCC get real value from technology.</p><p>Over the years I have seen the same pattern: businesses buy software and tools, but the manual work, missed calls and scattered data remain. So I start with an honest audit, fix the process, and recommend AI only where it earns its place. I also build my own products with an AI-first workflow, which keeps my advice practical.</p></div>
<div>{media}</div></div></section>
<section class="band"><div class="wrap split">
<div><h2>Experience</h2><ol class="timeline">{tl}</ol></div>
<div><h2>Tools I build with</h2><ul class="chips-l">{tools}</ul>{creds}</div></div></section>
<section class="band dark"><div class="wrap"><div class="sec-head"><h2>How I work</h2></div><div class="cards4">{"".join(f'<div class="card plain"><h3>{E(a)}</h3><p>{E(c)}</p></div>' for a, c in pr)}</div></div></section>
{wiw_band(r, dark=True)}
{cta(r)}'''

def rich(text, r):
    """Escape text, then turn [label](target) into links. target: svc:<slug>, or a site path like qatar.html."""
    import re as _re
    def link(m):
        label, t = m.group(1), m.group(2)
        href = r + (sp(t[4:]) if t.startswith("svc:") else t)
        return f'<a href="{href}">{label}</a>'
    return _re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, E(text))

def case_links(r, slug=None):
    """'See it in practice' links to case studies that used a service (or all, if slug is None)."""
    cs = [c for c in CASE_STUDIES if slug is None or slug in c["services"]]
    if not cs: return ""
    items = "".join(f'<a class="card" href="{r}case-studies/{c["slug"]}.html"><span class="tag">Case study · {E(c["industry"])}</span><h3>{E(c["result"])}</h3><p>{E(c["client"])}</p><span class="more">Read case study {ARROW}</span></a>' for c in cs)
    return f'<div class="cs-rel"><div class="sec-head mt"><h2>See it in practice</h2></div><div class="cards3">{items}</div></div>'

def case_page(c):
    def body(r):
        info = PAGE
        svcs = "".join(f'<a href="{r}{sp(s)}">{E(info[s]["title"])} {ARROW}</a>' for s in c["services"] if s in info)
        q = f'<blockquote class="cs-q">“{E(c["quote"])}”<cite>{E(c["quote_by"])}</cite></blockquote>' if c.get("quote") else ""
        summ = f'<p class="big cs-lead">{rich(c["summary"], r)}</p>' if c.get("summary") else ""
        pts = f'<ul class="ticks">{"".join(f"<li>{rich(x, r)}</li>" for x in c["solution_points"])}</ul>' if c.get("solution_points") else ""
        faq = f'<h2 id="faq">Frequently asked questions</h2><div class="faqs">{faq_html(c["faq"])}</div>' if c.get("faq") else ""
        toc = [("overview", "Overview"), ("challenge", "The challenge"), ("approach", "The approach"), ("solution", "The solution"), ("results", "Results")] + ([("faq", "FAQs")] if c.get("faq") else [])
        more = f'<p class="ctx">{rich(c["related"], r)}</p>' if c.get("related") else ""
        return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Case Studies","case-studies.html"),(c["client"],None)])}<p class="kicker">{E(c["industry"])}</p><h1>{E(c["result"])}</h1><p class="lead">{E(c["client"])}</p></div></section>
<section class="band"><div class="wrap art-grid"><aside class="toc" aria-label="On this page"><details open><summary><span class="lbl">On this page</span><span class="cur" data-cur></span></summary><ol data-toc>{"".join(f'<li><a href="#{i}">{E(n)}</a></li>' for i, n in toc)}</ol></details>
<div class="toc-cta"><p>Want results like these?</p><a class="btn btn-k" href="{r}book-a-call.html">Book a Call</a></div></aside>
<article class="prose art" data-article><div class="cs-facts" id="overview"><ul class="facts"><li><span>Client</span>{E(c["client"])}</li><li><span>Industry</span>{E(c["industry"])}</li>{f'<li><span>Location</span>{E(c["location"])}</li>' if c.get("location") else ""}<li><span>Timeline</span>{E(c["timeline"])}</li>{f'<li><span>Delivery</span>{E(c["delivery"])}</li>' if c.get("delivery") else ""}</ul></div>
{summ}<h2 id="challenge">The challenge</h2><p>{rich(c["challenge"], r)}</p><h2 id="approach">The approach</h2><p>{rich(c["approach"], r)}</p><h2 id="solution">The solution</h2><p>{rich(c["solution"], r)}</p>{pts}<h2 id="results">Results</h2><ul>{"".join(f"<li>{rich(x, r)}</li>" for x in c["results"])}</ul>{q}{faq}{more}<div class="cs-used"><h2 class="h3">Services used in this project</h2><div class="svc-links">{svcs}</div></div></article></div></section>
{wiw_band(r, dark=True)}
{cta(r, "Want results like these?")}'''
    return body

def cases(r):
    cards = "".join(f'''<a class="card" href="{r}case-studies/{c["slug"]}.html"><span class="tag">{E(c["industry"])}</span><h3>{E(c["result"])}</h3><p>{E(c["client"])}</p><span class="more">Read case study {ARROW}</span></a>''' for c in CASE_STUDIES)
    body = f'<div class="cards3">{cards}</div>' if CASE_STUDIES else '<div class="notice"><h2>Case studies are being prepared</h2><p>Detailed write-ups covering challenge, approach and results are published with each client’s approval. Ask me on a call for examples from your industry.</p></div>'
    tm = TESTIMONIALS[0] if TESTIMONIALS else None
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Case Studies",None)])}<h1>Case Studies</h1><p class="lead">Real projects for businesses in Qatar, the GCC and beyond: the challenge, what was done and the results.</p></div></section>
<section class="band"><div class="wrap">{body}
{hook(r, "Want an example from your industry?", "On a short call I can walk you through relevant projects and results.", "Book a free call", f"{r}book-a-call.html", second=("Read testimonials", f"{r}testimonials.html"))}</div></section>

{f'''<section class="band dark"><div class="wrap"><div class="sec-head row"><div><h2>What clients say</h2></div><a class="link" href="{r}testimonials.html">All testimonials {ARROW}</a></div><div class="t-grid t-solo">{t_card(r, tm)}</div></div></section>''' if tm else ""}
{wiw_band(r, dark=True)}
{cta(r, "Want results like these?")}'''

TOPICS = ["AI & Automation", "Data & BI", "SEO & AI Search", "Marketing", "Systems & Audits", "Strategy"]
INDUSTRIES = ["Exchange & Remittance", "Healthcare", "Retail & E-commerce", "Real Estate", "Hospitality", "Trading & Distribution"]

def load_articles():
    import markdown, glob, datetime
    arts = []
    for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "insights", "*.md"))):
        raw = open(f).read()
        _, fm, body = raw.split("---", 2)
        meta = {}
        for line in fm.strip().splitlines():
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
        md = markdown.Markdown(extensions=["tables", "toc", "sane_lists"], extension_configs={"toc": {"toc_depth": "2-3"}})
        html_body = md.convert(body)
        def _label(m):
            heads = [__import__("html").unescape(re.sub(r"<[^>]+>", "", h)).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", m.group(0), re.S)]
            def row(rm):
                i = iter(heads)
                return re.sub(r"<td([^>]*)>", lambda c: f'<td{c.group(1)} data-label="{E(next(i, ""))}">', rm.group(0))
            return '<div class="tbl-wrap">' + re.sub(r"<tr>.*?</tr>", row, m.group(0), flags=re.S) + "</div>"
        html_body = re.sub(r"<table>.*?</table>", _label, html_body, flags=re.S)
        toc = [(t["id"], t["name"], [(c["id"], c["name"]) for c in t.get("children", [])]) for t in md.toc_tokens]
        words = len(re.sub(r"<[^>]+>", " ", html_body).split())
        d = datetime.date.fromisoformat(meta["date"])
        inds = [x.strip() for x in meta.get("industries", "").split(",") if x.strip()]
        svcs = [x.strip() for x in meta.get("services", "").split(",") if x.strip()]
        arts.append(dict(image=meta.get("image", ""), cover=meta.get("cover", ""), cover_alt=meta.get("cover_alt", ""), services=svcs, slug=os.path.basename(f)[:-3], title=meta["title"], seo_title=meta.get("seo_title", ""), summary=meta["summary"], topic=meta["topic"],
                         industries=inds, date=d, date_txt=f"{d.day} {d.strftime('%B %Y')}", mins=max(3, round(words / 200)),
                         featured=meta.get("featured") == "true", body=html_body, toc=toc,
                         faq=[(re.sub(r"<[^>]+>", "", q), re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", ans)).strip()) for q, ans in re.findall(r'<h2[^>]*>([^<]*\?)</h2>\s*<p>(.*?)</p>', html_body, re.S)] if meta.get("faq") == "true" else []))
    # Only publish articles whose date has arrived (Qatar time); a daily rebuild publishes the rest on schedule.
    today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date()
    live = {a["slug"] for a in arts if a["date"] <= today}
    arts = [a for a in arts if a["slug"] in live]
    # Links to not-yet-published articles become plain text until they go live.
    for a in arts:
        a["body"] = re.sub(r'<a href="(?:\.\./insights/)?([a-z0-9-]+)\.html">(.*?)</a>',
                           lambda m: m.group(0) if m.group(1) in live or not os.path.exists(os.path.join(os.path.dirname(__file__), "insights", m.group(1) + ".md")) else m.group(2), a["body"])
    arts.sort(key=lambda a: a["date"], reverse=True)
    return arts

ARTS = []

def art_card(r, a, big=False):
    inds = "".join(f'<span class="itag">{E(i)}</span>' for i in a["industries"])
    return f'''<a class="acard{" big" if big else ""}" href="{r}insights/{a["slug"]}.html" data-topic="{E(a["topic"])}" data-text="{E((a["title"]+" "+a["summary"]).lower())}">
<span class="tag">{E(a["topic"])}</span><h3>{E(a["title"])}</h3><p>{E(a["summary"])}</p>
<span class="ameta">{a["date_txt"]} · {a["mins"]} min read</span></a>'''

def insights(r):
    sel = lambda name, items: f'<label class="fsel"><span>{name}</span><select data-filter="{name.lower()}"><option value="">All {name.lower() if name=="Topic" else "industries"}{"s" if name=="Topic" else ""}</option>' + "".join(f'<option value="{E(i)}">{E(i)}</option>' for i in items) + "</select></label>"
    feat = next((a for a in ARTS if a["featured"]), ARTS[0])
    cards = "".join(art_card(r, a) for a in ARTS)
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Insights",None)])}<h1>Insights</h1><p class="lead">Practical guides on AI, data, search, marketing and systems for business leaders in Qatar and the GCC.</p></div></section>
<section class="band"><div class="wrap">
<div class="feat-wrap"><p class="kicker dk">Featured</p>{art_card(r, feat, True)}</div>
<div class="filters">
<div class="fsels">{sel("Topic", TOPICS)}<button class="btn btn-line freset" data-reset hidden>Clear</button></div>
<p class="count" data-count aria-live="polite">{len(ARTS)} articles</p>
</div>
<div class="agrid" data-agrid>{cards}</div>
{hook(r, "Get new insights on WhatsApp", "One practical article a month, straight to your phone. No spam.", "Send me new articles", f"https://wa.me/{SITE['phone_wa']}?text=" + __import__("urllib.parse").parse.quote("Hello Vishal, please send me new Insights articles on WhatsApp."))}
<div class="empty" data-empty hidden><h3>No articles match these filters yet</h3><p>Try another topic.</p><button class="btn btn-line" data-reset>Clear filters</button></div>
</div></section>{wiw_band(r)}{cta(r, "Have a question about your business?", light=False)}'''

def inline_cta(r, a):
    parts = a["body"].split("<h2")
    box = f'''<aside class="art-cta"><p class="hook-t">Want this applied to your business?</p><p>Book a free 30-minute call and get practical next steps for your situation.</p><div class="btns"><a class="btn btn-w" href="{r}book-a-call.html">Book a free call</a><a class="btn btn-o" href="https://wa.me/{SITE['phone_wa']}">WhatsApp me</a></div></aside>'''
    if len(parts) > 3:
        return "<h2".join(parts[:3]) + box + "<h2" + "<h2".join(parts[3:])
    return a["body"] + box

SVC = {}

def article_page(a):
    def body(r):
        toc = "".join(f'<li><a href="#{i}">{E(n)}</a>' + ("<ul>" + "".join(f'<li><a href="#{ci}">{E(cn)}</a></li>' for ci, cn in ch) + "</ul>" if ch else "") + "</li>" for i, n, ch in a["toc"])
        rel = sorted([x for x in ARTS if x is not a], key=lambda x: (x["topic"] != a["topic"], -len(set(x["industries"]) & set(a["industries"]))))[:3]
        return f'''<div class="progress" aria-hidden="true"><span data-progress></span></div>
<section class="phero dark ahero{" has-cover" if a["cover"] else ""}"><div class="wrap">{crumbs(r,[("Home","index.html"),("Insights","insights.html"),(a["title"],None)])}
<div class="ahero-g"><div class="ahero-t"><span class="tag tag-d">{E(a["topic"])}</span><h1>{E(a["title"])}</h1><p class="lead">{E(a["summary"])}</p>
<div class="byline"><img src="{r}assets/vishal-avatar.jpg" width="96" height="96" alt=""><div><b>Vishal Sudhan</b><span>{a["date_txt"]} · {a["mins"]} min read</span></div></div></div>
{f'<figure class="ahero-c"><img src="{r}{a["cover"]}" width="800" height="1000" alt="{E(a["cover_alt"])}" fetchpriority="high"></figure>' if a["cover"] else ""}</div>
</div></section>
<section class="band"><div class="wrap art-grid">
<aside class="toc" aria-label="On this page"><details open><summary><span class="lbl">On this page</span><span class="cur" data-cur></span></summary><ol data-toc>{toc}</ol></details>
<div class="toc-cta"><p>Need help with this?</p><a class="btn btn-k" href="{r}book-a-call.html">Book a Call</a></div></aside>
<article class="prose art" data-article>{inline_cta(r, a)}
<div class="art-svcs"><h3>Services related to this article</h3><div class="svc-links">{"".join(f'<a href="{r}{sp(s)}">{E(SVC[s]["title"])} {ARROW}</a>' for s in a["services"] if s in SVC)}</div></div>
<div class="author"><img src="{r}assets/vishal-avatar.jpg" width="96" height="96" alt="Vishal Sudhan"><div><b>Vishal Sudhan</b><p>AI-first digital transformation consultant, based in Doha. Director for Qatar and the GCC at WebCastle.</p><div class="au-links"><a class="link" href="{r}about.html">About Vishal {ARROW}</a><a class="link" href="{SITE["linkedin"]}" rel="me noopener" target="_blank">LinkedIn {ARROW}</a></div></div></div>
</article>
</div></section>
<section class="band dark"><div class="wrap"><div class="sec-head row"><div><h2>Related insights</h2></div><a class="link" href="{r}insights.html">All insights {ARROW}</a></div><div class="agrid">{"".join(art_card(r, x) for x in rel)}</div></div></section>
{wiw_band(r, dark=True)}
{cta(r, "Talk this through for your business")}'''
    return body

def book(r):
    opts = "".join(f'<optgroup label="{E(pl["title"])}">' + "".join(f'<option value="{x["slug"]}">{E(x["title"])}</option>' for x in pl["items"]) + "</optgroup>" for pl in PILLARS)
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Book a Call",None)])}<h1>Book a Call</h1><p class="lead">Pick a time for a free 30-minute call, or send a short message and I will get back to you.</p><div class="btns"><a class="btn btn-w" href="#calendar">Pick a time</a><a class="btn btn-o" href="#message">Send a message</a><a class="btn btn-o" href="https://wa.me/{SITE["phone_wa"]}">WhatsApp me</a></div></div></section>
<section class="band" id="calendar"><div class="wrap"><div class="sec-head"><h2>Pick a time for a free 30-minute call</h2><p>Choose a slot that suits you. You get a calendar invite and a video link straight away.</p></div>
<div class="cal-embed" data-calendly="{SITE["calendly"]}?hide_gdpr_banner=1&amp;hide_landing_page_details=1"><noscript><a class="btn btn-k" href="{SITE["calendly"]}">Open my calendar</a></noscript><p class="cal-fallback">Calendar not showing? <a href="{SITE["calendly"]}" target="_blank" rel="noopener">Open it in a new tab</a>.</p></div>
</div></section>
<section class="band light" id="message"><div class="wrap"><div class="sec-head"><h2>Or send a message</h2><p>Prefer to write first? Tell me a little about your business and I will reply personally.</p></div><div class="split">
<form class="form" data-book novalidate action="/api/contact" method="post">
<div class="f2"><label>Your name<input name="name" required autocomplete="name" maxlength="120"></label><label>Company<input name="company" autocomplete="organization" maxlength="160"></label></div>
<div class="f2"><label>Email<input name="email" type="email" autocomplete="email" maxlength="200"></label><label>Phone or WhatsApp<input name="phone" type="tel" autocomplete="tel" maxlength="60"></label></div>
<label>What would you like to discuss?<select name="topic"><option value="">Not sure yet</option><option value="fractional-ai-consultant">Fractional AI Consultant (90 days)</option>{opts}</select></label>
<label>Message<textarea name="msg" rows="4" maxlength="4000" placeholder="A few lines about your goals or challenge"></textarea></label>
<label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
<p class="err" data-err hidden></p>
<div class="btns"><button class="btn btn-k" type="submit" data-send>Send message</button><a class="btn btn-line" data-wa href="https://wa.me/{SITE["phone_wa"]}">Or WhatsApp me</a></div>
<p class="small">Your message comes straight to my inbox. Add an email or phone number so I can reply.</p>
</form>
<div class="panel sent" data-sent hidden tabindex="-1"><h2>Thank you, your message is on its way</h2><p>I will get back to you personally. If it is urgent, message me on <a href="https://wa.me/{SITE["phone_wa"]}">WhatsApp</a>.</p><a class="btn btn-k" href="#calendar">Or pick a call time now</a></div>
<div class="panel"><h3>Prefer to reach out directly?</h3><ul class="reach">
<li><a href="https://wa.me/{SITE["phone_wa"]}"><span class="ri wa">{WA_ICON}</span><span><small>WhatsApp</small>{E(SITE["phone"])}</span></a></li>
<li><a href="mailto:{SITE["email"]}"><span class="ri">{MAIL_ICON}</span><span><small>Email</small>{E(SITE["email"])}</span></a></li>
<li><a href="{SITE["linkedin"]}" rel="noopener" target="_blank"><span class="ri li">{LI_ICON}</span><span><small>LinkedIn</small>vishalsudhan</span></a></li>
<li><div><span class="ri">{PIN_ICON}</span><span><small>Based in</small>{E(SITE["city"])}</span></div></li></ul>
<h3>What happens next</h3><ol class="mini"><li>I review your message and get back to you</li><li>A 30-minute call at a time that suits you</li><li>You get clear next steps, whether we work together or not</li></ol></div>
</div></div></section>'''

QUIZ = [("Customer enquiries arrive on phone, WhatsApp, email and web, and are hard to track", "a"),
        ("Staff answer the same customer questions many times a day", "a"),
        ("Calls or messages go unanswered after hours or on weekends", "a"),
        ("Your team re-types data between systems or spreadsheets", "s"),
        ("Approvals and hand-offs regularly delay work", "s"),
        ("Managers cannot see live sales or operations numbers", "d"),
        ("Your website or app rarely produces qualified leads", "g"),
        ("You do not appear in Google or AI assistant answers for your services", "g")]

def check(r):
    qs = "".join(f'<label><input type="checkbox" data-k="{k}"> {E(q)}</label>' for q, k in QUIZ)
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("AI Readiness Check",None)])}<h1>AI Readiness Check</h1><p class="lead">Eight statements, two minutes. See where AI and automation would pay off first in your business.</p></div></section>
<section class="band"><div class="wrap split">
<div class="quiz big-quiz" data-check>{qs}</div>
<div class="panel result" data-result><p class="kicker dk">Your opportunity score</p><p class="score"><b data-score>0</b>/8</p><div class="meter"><span data-bar></span></div><h3 data-title>Tick the statements that apply</h3><p data-text>Your recommendation appears here.</p><a class="btn btn-k" data-cta href="{r}book-a-call.html#calendar">Book a call about my result</a>
<form class="form rc-form" data-rc hidden novalidate><h3>Get your result and next steps by email</h3><p class="small">I will send a short note on where to start, based on your answers. No mailing list.</p>
<div class="f2"><label>Your name<input name="name" required autocomplete="name" maxlength="120"></label><label>Company<input name="company" autocomplete="organization" maxlength="160"></label></div>
<div class="f2"><label>Email<input name="email" type="email" autocomplete="email" maxlength="200"></label><label>Phone or WhatsApp<input name="phone" type="tel" autocomplete="tel" maxlength="60"></label></div>
<label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
<p class="err" data-rc-err hidden></p><button class="btn btn-line" type="submit">Send me my result</button></form>
<p class="rc-done" data-rc-done hidden tabindex="-1"><b>Thank you.</b> Your result is with me and I will be in touch personally.</p></div>
</div></section>'''

def sitemap_page(r):
    L = lambda items: "<ul>" + "".join(f'<li><a href="{r}{u}">{E(t)}</a></li>' for t, u in items) + "</ul>"
    col = lambda title, items, href=None: f'<div class="sm-col"><h2>{f"<a href={chr(34)}{r}{href}{chr(34)}>{E(title)}</a>" if href else E(title)}</h2>{L(items)}</div>'
    main = [("Home", "index.html"), ("Expertise", "expertise.html"), ("Fractional AI Consultant", "fractional-ai-consultant.html"), ("Case Studies", "case-studies.html"), ("Testimonials", "testimonials.html"), ("Insights", "insights.html"), ("About", "about.html"), ("AI Readiness Check", "ai-readiness-check.html"), ("Book a Call", "book-a-call.html"), ("Privacy", "privacy.html"), ("Terms of Use", "terms.html")]
    cols = col("Main pages", main)
    for pl in PILLARS:
        cols += col(f'{pl["title"]} · {pl["sub"]}', [(x["title"], sp(x["slug"])) for x in pl["items"]], f'expertise/{pl["slug"]}.html')
    cols += col("Insights", [(a["title"], f'insights/{a["slug"]}.html') for a in ARTS], "insights.html")
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Sitemap",None)])}<h1>Sitemap</h1><p class="lead">Every page on this website, in one place.</p></div></section>
<section class="band"><div class="wrap sm-grid">{cols}</div></section>
{cta(r, light=False)}'''

def privacy(r):
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Privacy",None)])}<h1>Privacy</h1><p class="lead">How this website handles your information.</p></div></section>
<section class="band"><div class="wrap prose">
<h2>What this site collects</h2><p>This is a static website. It does not store the information you type into its forms.</p>
<h2>Analytics and cookies</h2><p>With your permission, this site uses Google Analytics to understand how visitors use it: which pages are read, how people arrive, and which contact options they use (such as booking a call or opening WhatsApp). Google Analytics sets cookies and processes this data under Google's own privacy policy. IP addresses are anonymised.</p><p>You can turn analytics off at any time with the <button type="button" class="linkbtn" data-cookie-settings>Cookie settings</button> link at the bottom of every page. Your choice is saved in your browser, and no analytics cookies are set once it is off.</p>
<h2>Forms and messages</h2><p>The Book a Call form and AI readiness check run in your browser. When you choose to send, your own WhatsApp or email app opens with the message ready; nothing is sent until you send it there.</p>
<h2>Booking a call</h2><p>Call bookings are handled by Calendly, a third-party scheduling service. When you book, Calendly collects the details you enter under its own privacy policy, and shares them with me so I can prepare for the call.</p>
<h2>Your messages</h2><p>Messages you send are used only to reply to you and discuss your enquiry. They are not sold or shared for marketing.</p>
<h2>Contact</h2><p>For any privacy question, email <a href="mailto:{SITE["email"]}">{E(SITE["email"])}</a>.</p>
<p class="small">Last updated November 2026.</p></div></section>'''

def terms(r):
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Terms",None)])}<h1>Terms of Use</h1><p class="lead">The terms that apply when you use this website.</p></div></section>
<section class="band"><div class="wrap prose">
<h2>About this website</h2><p>This website is operated by Vishal Sudhan, a digital transformation consultant based in Doha, Qatar. By using it, you agree to these terms.</p>
<h2>Information, not advice</h2><p>The articles, guides, checklists and tools on this site, including the AI readiness check, are general information. They are not professional, legal, financial or technical advice for your specific situation. Please get advice suited to your business before acting on them.</p>
<h2>Engagements</h2><p>Any consulting, audit, advisory or delivery work is agreed separately in a written proposal or contract. That agreement, not this website, sets out the scope, fees, timelines and responsibilities for the work.</p>
<h2>Third-party services and links</h2><p>This site links to services run by others, such as Calendly for bookings, WhatsApp for messages, LinkedIn and WebCastle. Those services have their own terms and privacy policies, and I am not responsible for their content or how they operate.</p>
<h2>Intellectual property</h2><p>The text, design, logo and images on this site belong to Vishal Sudhan unless stated otherwise. You are welcome to share links to any page. Please do not copy or republish content without permission. Testimonials are published with the permission of the people who gave them.</p>
<h2>Accuracy</h2><p>I keep the content on this site accurate and up to date, but I cannot guarantee it is always complete or current. Content may change at any time without notice.</p>
<h2>Limitation of liability</h2><p>To the extent permitted by law, I am not liable for any loss or damage arising from the use of this website or reliance on its content.</p>
<h2>Governing law</h2><p>These terms are governed by the laws of the State of Qatar.</p>
<h2>Changes and contact</h2><p>These terms may be updated from time to time; the date below shows the latest version. For any question, email <a href="mailto:{SITE["email"]}">{E(SITE["email"])}</a>.</p>
<p class="small">Last updated November 2026. See also the <a href="{r}privacy.html">Privacy</a> page.</p></div></section>'''

def svc_name(it):
    return it["title"]

def build():
    global ARTS
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets"))
    for f in os.listdir(os.path.join(os.path.dirname(__file__), "assets")):
        if f in ("logo-white.svg", "vishal-portrait.jpg"): continue
        src = os.path.join(os.path.dirname(__file__), "assets", f)
        (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, os.path.join(OUT, "assets", f))
    U = SITE["url"]
    P = {"@id": U + "/#vishal"}
    ARTS = load_articles()
    SVC.update(PAGE)
    biz = {"@type": "ProfessionalService", "@id": U + "/#business", "name": "Vishal Sudhan | Digital Transformation Consulting",
           "description": "AI and digital transformation consulting in Doha, Qatar, by a consultant with experience across 250+ brands globally: AI consulting, requirement analysis, UI/UX audits, AI automation, process digitization, AI agents, data analytics and BI, AI search and SEO, and a 90-day Fractional AI Consultant programme.",
           "url": U + "/", "image": U + "/assets/og-image.jpg", "logo": U + "/assets/icon-512.png", "telephone": SITE["phone"], "email": SITE["email"],
           "address": {"@type": "PostalAddress", "addressLocality": "Doha", "addressCountry": "QA"},
           "areaServed": AREA_SERVED, "founder": P, "priceRange": "$$",
           "knowsLanguage": ["en", "ml"]}
    web = {"@type": "WebSite", "@id": U + "/#website", "url": U + "/", "name": SITE["name"], "publisher": P, "inLanguage": "en"}
    home_t = "AI & Digital Transformation Consultant in Qatar & GCC | Vishal Sudhan"
    page("index.html", home_t, "AI and digital transformation consultant based in Qatar, working across the GCC and worldwide: AI consulting, AI automation, AI agents, process digitization and a 90-day Fractional AI Consultant programme.",
         home, seo=("AI & Digital Transformation Consultant in Qatar and GCC", "I help businesses in Qatar and the GCC put AI to work, with AI consulting, AI automation, AI agents, process digitization, data analytics and AI search and SEO, plus a 90-day Fractional AI Consultant programme. " + AREAS_TXT), ld=[web, person_ld(), biz, faq_ld(FAQ)], prio="1.0", preload="assets/vishal-hero-blend.jpg", social_title="Vishal Sudhan | AI & Digital Transformation Consultant in Qatar & GCC", social_desc="Based in Qatar, consulting across the GCC and worldwide. I help businesses put AI to work: AI consulting, AI automation, AI agents, process digitization and a 90-day Fractional AI Consultant programme.")
    page("expertise.html", "Digital Transformation Consulting in Qatar | Vishal Sudhan", "Analyze, automate and grow: AI consulting, requirement analysis, UI/UX audits, AI automation, process digitization, AI agents, data analytics and BI, AI search and SEO, CRO and go-to-market.",
         hub, "expertise", seo=("Digital transformation consulting in Qatar", "Analyze, automate and grow: AI consulting, requirement analysis, UI/UX audits, AI automation, process digitization, AI agents, data analytics and BI, AI search and SEO, conversion rate optimization and go-to-market strategy. " + AREAS_TXT),
         ld=[faq_ld(EXPERTISE_FAQ + DT_OVERVIEW["faq"]), {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": x["title"], "url": abs_url(sp(x["slug"]))} for i, x in enumerate(PAGES)]}, crumbs_ld([("Home", "index.html"), ("Expertise", "expertise.html")])], prio="0.9")
    for pl in PILLARS:
        pp = PILLAR_PAGES[pl["slug"]]
        page(f'expertise/{pl["slug"]}.html', pp["seo_title"], pp["meta"], pillar_page(pl), "expertise", prio="0.9",
             seo=(f'{pl["title"]} services in Qatar and the GCC', f'{pl["title"]} ({pl["sub"]}) for businesses in Qatar, the GCC and worldwide: ' + ", ".join(x["title"] for x in pl["items"]) + ". " + AREAS_TXT),
             ld=[{"@type": "CollectionPage", "name": pp["h1"], "description": pp["meta"], "url": abs_url(f'expertise/{pl["slug"]}.html'),
                  "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": x["title"], "url": abs_url(sp(x["slug"]))} for i, x in enumerate(pl["items"])]}},
                 faq_ld(pp["faq"]), crumbs_ld([("Home", "index.html"), ("Expertise", "expertise.html"), (pl["title"], f'expertise/{pl["slug"]}.html')])])
    for it in PAGES:
        pl = PILLAR[it["pillar"]]
        svc = {"@type": "Service", "name": it["h1"], "serviceType": it["title"], "description": it["lead"], "provider": P,
               "areaServed": AREA_SERVED, "url": abs_url(sp(it["slug"])), "category": f'{pl["title"]}: {pl["sub"]}'}
        page(sp(it["slug"]), it["seo_title"], it["meta"], detail_page(it), "expertise", prio="0.9",
             seo=(f'{it["title"]} in Qatar and the GCC', f'{it["title"]} for businesses in Qatar, the GCC and worldwide. {it["lead"]} ' + AREAS_TXT),
             ld=[svc, faq_ld(svc_faq(it)), crumbs_ld([("Home", "index.html"), ("Expertise", "expertise.html"), (pl["title"], f'expertise/{pl["slug"]}.html'), (it["title"], sp(it["slug"]))])])
    page("fractional-ai-consultant.html", "Fractional AI Consultant: 90-Day AI Programme | Vishal Sudhan", "A Fractional AI Consultant for growing businesses: 90 days to find where AI pays back, build the automations and train your team. On-site in Doha, remote worldwide.",
         cdo, "fractional-ai-consultant.html", prio="0.9", seo=("Fractional AI Consultant: 90-day AI programme", "A Fractional AI Consultant gives growing businesses senior AI leadership for 90 days: an AI audit and roadmap, two or three working automations, team training and measured results. " + AREAS_TXT), ld=[{"@type": "Service", "name": "Fractional AI Consultant (90-day AI programme)", "alternateName": ["Fractional Chief AI Officer"], "provider": P, "areaServed": AREA_SERVED}, faq_ld(CDO_FAQ), crumbs_ld([("Home", "index.html"), ("Fractional AI Consultant", "fractional-ai-consultant.html")])])
    for c in CASE_STUDIES:
        page(f'case-studies/{c["slug"]}.html', c.get("seo_title") or f'{c["result"]} | Case Study', c.get("meta") or c["challenge"][:155].rsplit(" ", 1)[0] + "…", case_page(c), "case-studies.html", prio="0.7",
             ld=[{"@type": "Article", "headline": c["result"], "description": c.get("meta", ""), "articleSection": "Case study", "about": c["industry"], "author": P, "publisher": P, "image": U + "/assets/og-image.jpg", "mainEntityOfPage": abs_url(f'case-studies/{c["slug"]}.html'), "inLanguage": "en"},
                 crumbs_ld([("Home", "index.html"), ("Case Studies", "case-studies.html"), (c["client"], f'case-studies/{c["slug"]}.html')])] + ([faq_ld(c["faq"])] if c.get("faq") else []))
    page("case-studies.html", "Digital Transformation Case Studies in Qatar | Vishal Sudhan", "Digital transformation, AI and automation projects for businesses in Qatar and the GCC by Vishal Sudhan.", cases, seo=("Digital transformation case studies from Qatar", "Real projects in AI agents, automation, systems and digital platforms for businesses in Qatar and the GCC. " + AREAS_TXT), active="case-studies.html", ld=[crumbs_ld([("Home", "index.html"), ("Case Studies", "case-studies.html")])], prio="0.6")
    page("insights.html", "Insights on AI, Data, SEO and Digital Transformation | Vishal Sudhan", "Practical guides on AI agents, automation, data, SEO, GEO, marketing and systems for business leaders in Qatar and the GCC.",
         insights, "insights.html", seo=("Digital transformation insights for Qatar and GCC businesses", "Practical guides on AI agents, automation, data, ERP, SEO and generative engine optimisation, written for business leaders in Qatar and the GCC. " + AREAS_TXT), ld=[crumbs_ld([("Home", "index.html"), ("Insights", "insights.html")])], prio="0.8")
    for a in ARTS:
        art = {"@type": "BlogPosting", "headline": a["title"], "description": a["summary"], "datePublished": a["date"].isoformat(), "dateModified": a["date"].isoformat(),
               "author": P, "publisher": P, "image": U + "/" + (a["image"] or "assets/og-image.jpg"), "mainEntityOfPage": abs_url(f'insights/{a["slug"]}.html'),
               "articleSection": a["topic"], "keywords": a["topic"], "inLanguage": "en"}
        page(f'insights/{a["slug"]}.html', a["seo_title"] or (a["title"] + ("" if len(a["title"]) > 52 else " | Vishal Sudhan")), a["summary"] if len(a["summary"]) <= 160 else a["summary"][:157].rsplit(" ", 1)[0] + "…", article_page(a), "insights.html", ogtype="article", img=a["image"] or "assets/og-image.jpg", prio="0.7", lastmod=a["date"].isoformat(),
             ld=[art, crumbs_ld([("Home", "index.html"), ("Insights", "insights.html"), (a["title"], f'insights/{a["slug"]}.html')])] + ([faq_ld(a["faq"])] if a["faq"] else []))
    page("testimonials.html", "Client Testimonials | Vishal Sudhan, Doha", "What clients in Qatar and the GCC say about working with Vishal Sudhan on AI, automation, systems and digital growth.",
         testimonials, "testimonials.html", seo=("Client testimonials for digital transformation in Qatar", "What business owners and managers say about working with Vishal Sudhan on software, AI, automation and digital growth. " + AREAS_TXT), ld=[crumbs_ld([("Home", "index.html"), ("Testimonials", "testimonials.html")])], prio="0.7")
    page("about.html", "About Vishal Sudhan | Digital Transformation Consultant, Doha", "Vishal Sudhan is Director for Qatar and the GCC at WebCastle and an AI-first digital transformation consultant based in Doha.",
         about, "about.html", seo=("Vishal Sudhan, digital transformation consultant in Doha", "Vishal Sudhan is an AI-first digital transformation consultant based in Doha and Director for Qatar and the GCC at WebCastle, with experience consulting 250+ brands globally. He works with clients in Qatar, across the GCC and worldwide, mostly remotely. " + AREAS_TXT), ld=[{"@type": "ProfilePage", "mainEntity": P}, person_ld(), crumbs_ld([("Home", "index.html"), ("About", "about.html")])], prio="0.8")
    page("book-a-call.html", "Book a Free Consultation | Vishal Sudhan, Doha", "Book a free 30-minute call about AI, automation, systems or digital growth for your business in Qatar or the GCC.", book, sticky=False, prio="0.9",
         ld=[crumbs_ld([("Home", "index.html"), ("Book a Call", "book-a-call.html")])])
    page("ai-readiness-check.html", "Free AI Readiness Check for Businesses | Vishal Sudhan", "Answer eight questions to see where AI and automation would pay off first in your business. Free, two minutes.", check, prio="0.8", seo=("Free AI readiness check for businesses in Qatar", "Find out where AI agents, automation and better data would pay off first in your business. " + AREAS_TXT),
         ld=[crumbs_ld([("Home", "index.html"), ("AI Readiness Check", "ai-readiness-check.html")])])
    page("sitemap.html", "Sitemap | Vishal Sudhan", "A list of every page on vishalsudhan.com: core expertise, services, insights and more.", sitemap_page, prio="0.3")
    page("terms.html", "Terms of Use | Vishal Sudhan", "The terms that apply when you use vishalsudhan.com.", terms, prio="0.2")
    page("privacy.html", "Privacy | Vishal Sudhan", "How this website handles your information.", privacy, prio="0.2")
    page("404.html", "Page not found | Vishal Sudhan", "The page you are looking for does not exist.", notfound, index=False)
    _root404()
    def _newt(t):
        m = re.match(r"^/expertise/([\w-]+)\.html(#.*)?$", t)
        if m and m.group(1) in PAGE: return "/" + sp(m.group(1))
        m = re.match(r"^/expertise\.html#(analyze|automate|grow)$", t)
        if m: return f"/expertise/{m.group(1)}.html"
        return t
    _rd = [("/virtual-cdo.html", "/fractional-ai-consultant.html"), ("/qatar/fractional-cdo.html", "/fractional-ai-consultant.html"), ("/fractional-cdo.html", "/fractional-ai-consultant.html"), ("/qatar.html", "/"), ("/gcc.html", "/"), ("/insights/back-office-automation-what-to-automate-first.html", "/insights/business-automation-where-to-start.html")] + [(a, _newt(t)) for a, t in REDIRECTS] + [(f"/expertise/{x['slug']}.html", "/" + sp(x["slug"])) for x in PAGES] + [(f"/expertise/{old}.html", "/" + sp(new)) for old, new in RENAMED.items()] + [(f"/expertise/{PAGE[new]['pillar']}/{old}.html", "/" + sp(new)) for old, new in RENAMED.items()]
    _seen, _lines = set(), []
    for a, t in _rd:
        for src in ([a, a[:-5]] if a.endswith(".html") else [a]):
            if src not in _seen and src.rstrip("/") != t.replace(".html", "").rstrip("/"):
                _seen.add(src); _lines.append(f"{src} {t} 301\n")
    open(os.path.join(OUT, "_redirects"), "w").write("".join(_lines))
    # robots, sitemap, llms
    open(os.path.join(OUT, "robots.txt"), "w").write(
        "User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {a}\nAllow: /\n\n" for a in ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Applebot-Extended"]) +
        f"Sitemap: {U}/sitemap.xml\n")
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{E(u)}</loc><lastmod>{m}</lastmod><priority>{p}</priority></url>\n" for u, m, p in SITEMAP) + "</urlset>\n")
    llms = [f"# {SITE['name']}", "", f"> {SITE['name']} is an AI-first digital transformation consultant based in Doha, Qatar, and Director for Qatar and the GCC at WebCastle, with experience consulting 250+ brands globally. He helps businesses in Qatar, across the GCC and worldwide with AI consulting, requirement analysis, UI/UX audits, AI automation, process digitization, AI agents, data analytics and BI, AI search and SEO (including AEO and GEO), conversion rate optimization and go-to-market strategy. He also runs a 90-day Fractional AI Consultant programme to plan, build and roll out AI and automation inside a business.", "",
            f"Contact: WhatsApp {SITE['phone']}, email {SITE['email']}. Languages: English and Malayalam. Area served: Qatar (on-site, based in Doha), Saudi Arabia, Kuwait, Bahrain and Oman (on-site or remote), and clients worldwide (remote).", "", "## Services", ""]
    llms += [f"Overview: [Digital Transformation Consulting]({abs_url('expertise.html')}), in three stages: Analyze, Automate, Grow.", ""]
    for pl in PILLARS:
        llms += [f"### [{pl['title']}]({abs_url('expertise/' + pl['slug'] + '.html')}) ({pl['sub']})", ""]
        llms += [f"- [{x['title']}]({abs_url(sp(x['slug']))}): {x['lead']}" for x in pl["items"]]
        llms.append("")
    llms += ["## Other pages", "", f"- [Fractional AI Consultant]({abs_url('fractional-ai-consultant.html')}): 90-day programme of senior AI leadership to plan, build and roll out automation", f"- [AI Readiness Check]({abs_url('ai-readiness-check.html')}): free two-minute assessment", f"- [About]({abs_url('about.html')})", f"- [Book a Call]({abs_url('book-a-call.html')})", "", "## Insights", ""]
    llms += [f"- [{a['title']}]({abs_url('insights/' + a['slug'] + '.html')}): {a['summary']}" for a in ARTS]
    open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(llms) + "\n")
    clean_urls()
    n = sum(len(fs) for _, _, fs in os.walk(OUT))
    print("built", n, "files")

def _root404():
    f = os.path.join(OUT, "404.html"); h = open(f).read()
    h = re.sub(r'((?:href|src)=")(?!https?:|mailto:|tel:|//|#|/|data:)', r'\1/', h)
    open(f, "w").write(h)

def clean_urls():
    """Rewrite internal links, canonicals, sitemap, schema and redirects to extensionless URLs."""
    dom = re.escape(SITE["url"])
    for root, _, files in os.walk(OUT):
        for fn in files:
            if not (fn.endswith((".html", ".xml", ".txt")) or fn == "_redirects"): continue
            f = os.path.join(root, fn); t = open(f).read()
            t = re.sub(dom + r'((?:/[\w\-]+)*)/index\.html', lambda m: SITE["url"] + (m.group(1) or "") + "/", t)
            t = re.sub("(" + dom + r'/[\w\-/]+)\.html\b', r'\1', t)
            if fn == "_redirects":
                t = "\n".join((lambda p: p[0] + " " + re.sub(r'\.html(?=$|#)', '', p[1]) + " " + p[2] if len(p) == 3 else " ".join(p))(l.split()) for l in t.strip().splitlines()) + "\n"
            if fn.endswith(".html"):
                t = re.sub(r'((?:href|action)=")((?:\.\./)*|/)index\.html', r'\1/', t)
                t = re.sub(r'((?:href|action)="(?!https?:|mailto:|tel:|//|#|data:)[^"#?]*?)\.html(?=["#?])', r'\1', t)
            open(f, "w").write(t)

PLAY = '<svg class="i-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg><svg class="i-pause" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z" fill="currentColor"/></svg>'

def t_avatar(r, t, size):
    if t["photo"]:
        return f'<img class="t-ph" src="{r}assets/testimonials/{E(t["photo"])}" width="{size}" height="{size}" alt="{E(t["name"])}" loading="lazy">'
    ini = "".join(w[0] for w in t["name"].split()[:2]).upper()
    return f'<span class="t-ph t-ini" aria-hidden="true">{E(ini)}</span>'

def t_card(r, t):
    src = f'<span class="t-src">{E(t["source"])}</span>' if t.get("source") else ""
    who = f'<div class="t-who">{t_avatar(r, t, 112)}<div><b>{E(t["name"])}</b><span>{E(t["role"])}, {E(t["company"])}</span>{src}</div></div>'
    badge = '<span class="t-sample">Sample, replace before launch</span>' if t.get("sample") else ""
    if t["audio"]:
        return f'''<article class="t-card t-audio">{badge}{who}
<div class="player" data-player><audio preload="metadata" src="{r}assets/testimonials/{E(t["audio"])}"></audio>
<button class="p-btn" aria-label="Play testimonial from {E(t["name"])}">{PLAY}</button>
<div class="p-bar" role="slider" tabindex="0" aria-label="Seek" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><span></span></div>
<span class="p-time" data-time>0:00</span></div>
<blockquote>“{E(t["quote"])}”</blockquote></article>'''
    return f'<article class="t-card">{badge}<blockquote>“{E(t["quote"])}”</blockquote>{who}</article>'

def t_slider(r, items):
    """One testimonial at a time with previous/next controls (homepage)."""
    if len(items) < 2:
        return f'<div class="t-grid t-solo">{"".join(t_card(r, t) for t in items)}</div>'
    slides = "".join(f'<div class="ts-slide{"" if i == 0 else " off"}" role="group" aria-roledescription="slide" aria-label="{i+1} of {len(items)}"{"" if i == 0 else ' aria-hidden="true" inert'}>{t_card(r, t)}</div>' for i, t in enumerate(items))
    dots = "".join(f'<button type="button" class="ts-dot{" on" if i == 0 else ""}" aria-label="Show testimonial {i+1}"{" aria-current=\"true\"" if i == 0 else ""} data-ts-go="{i}"></button>' for i in range(len(items)))
    return f'''<div class="ts" data-ts aria-roledescription="carousel" aria-label="Client testimonials">
<div class="ts-track" aria-live="polite">{slides}</div>
<div class="ts-nav"><button type="button" class="ts-btn" data-ts-prev aria-label="Previous testimonial"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2"/></svg></button><span class="ts-count" data-ts-count>1 / {len(items)}</span><button type="button" class="ts-btn" data-ts-next aria-label="Next testimonial"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2"/></svg></button><div class="ts-dots">{dots}</div></div>
</div>'''

def testimonials(r):
    aud = [t for t in TESTIMONIALS if t["audio"]]
    txt = [t for t in TESTIMONIALS if not t["audio"]]
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Testimonials",None)])}<h1>Testimonials</h1><p class="lead">What clients say about working together, in their own words.</p></div></section>
<section class="band"><div class="wrap">
{('<div class="sec-head"><h2>Listen to clients</h2></div><div class="t-grid t-grid-a">' + "".join(t_card(r, t) for t in aud) + "</div>") if aud else ""}
{('<div class="sec-head' + (' mt' if aud else '') + '"><h2>In their words</h2></div><div class="t-grid' + (' t-solo' if len(txt) == 1 else '') + '">' + "".join(t_card(r, t) for t in txt) + "</div>") if txt else ""}
{hook(r, "Could your business be the next success story?", "Start with a free 30-minute call. You get clear next steps either way.", "Book a free call", f"{r}book-a-call.html", second=("WhatsApp me", f"https://wa.me/{SITE['phone_wa']}"))}
</div></section>{wiw_band(r)}{cta(r, light=False)}'''

def industries_hub(r):
    cards = "".join(f'''<a class="card ind-card" href="{r}industries/{d["slug"]}.html"><h3>{E(d["name"])}</h3><p>{E(d["intro"])}</p><span class="more">Explore {E(d["name"])} {ARROW}</span></a>''' for d in INDUSTRY_PAGES)
    return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Industries",None)])}<h1>Industries</h1><p class="lead">Digital transformation, AI and automation shaped around how your industry works in Qatar and the GCC.</p></div></section>
<section class="band"><div class="wrap"><div class="cards3">{cards}</div>
{hook(r, "Industry not listed?", "The same methods apply to most businesses. Tell me about yours and I will tell you where to start.", "Book a free call", f"{r}book-a-call.html", second=("WhatsApp me", f"https://wa.me/{SITE['phone_wa']}"))}</div></section>{cta(r, light=False)}'''

def industry_page(d):
    def body(r):
        info = PAGE
        sol = "".join(f'''<a class="card" href="{r}{sp(s)}"><h3>{E(info[s]["title"])}</h3><p>{E(t)}</p><span class="more">Learn more {ARROW}</span></a>''' for s, t in d["solutions"] if s in info)
        arts = [a for a in ARTS if d["tag"] in a["industries"]]
        art_sec = f'''<section class="band dark"><div class="wrap"><div class="sec-head row"><div><h2>Insights for {E(d["name"])}</h2></div><a class="link" href="{r}insights.html#{re.sub(r'[^a-z]+','-',d["tag"].lower()).strip('-')}">All {E(d["name"])} insights {ARROW}</a></div><div class="agrid">{"".join(art_card(r, a) for a in arts[:3])}</div></div></section>''' if arts else ""
        others = "".join(f'<a href="{r}industries/{o["slug"]}.html">{E(o["name"])}</a>' for o in INDUSTRY_PAGES if o is not d)
        steps = ["Free 30-minute call about your goals", "Short audit or system study", "Clear roadmap with costs and priorities", "Delivery, measurement and scaling"]
        return f'''<section class="phero dark"><div class="wrap">{crumbs(r,[("Home","index.html"),("Industries","industries.html"),(d["name"],None)])}
<p class="kicker">Industries · {E(d["name"])}</p><h1>{E(d["h1"])}</h1><p class="lead">{E(d["intro"])}</p>
<div class="btns"><a class="btn btn-w" href="{r}book-a-call.html">Book a free 30-minute call</a><a class="btn btn-o" href="https://wa.me/{SITE['phone_wa']}">WhatsApp me</a></div>
<p class="trust">Serving {E(d["name"].lower())} businesses in Doha, across Qatar and the GCC</p></div></section>
<section class="band"><div class="wrap split">
<div><h2>Common challenges in {E(d["name"].lower())}</h2><p class="big">Most {E(d["name"].lower())} businesses I speak with recognise at least two of these.</p></div>
<div class="panel"><ul class="ticks">{"".join(f"<li>{E(c)}</li>" for c in d["challenges"])}</ul><p class="strong">Sound familiar?</p><a class="btn btn-k" href="{r}book-a-call.html">Talk it through on a free call</a></div>
</div></section>
<section class="band dark"><div class="wrap"><div class="sec-head"><h2>How I help {E(d["name"].lower())} businesses</h2><p>The services that make the biggest difference in your industry.</p></div>
<div class="cards3">{sol}</div>
{hook(r, f"Get a roadmap for your {d['name'].lower()} business", "After a short call you receive clear priorities, timelines and costs.", "Request a roadmap", f"{r}book-a-call.html", light=False)}</div></section>
<section class="band"><div class="wrap"><div class="sec-head"><h2>How we start</h2></div><ol class="steps">{"".join(f"<li><span>{E(s)}</span></li>" for i, s in enumerate(steps))}</ol>
<div class="split svc-faq"><div><h2>{E(d["name"])}: common questions</h2><p class="faq-more">Have another question? <a href="https://wa.me/{SITE['phone_wa']}">Ask on WhatsApp</a></p></div><div class="faqs">{faq_html(d["faq"])}</div></div>
<div class="others"><p class="hook-t">Other industries</p><div class="ind-links">{others}</div></div></div></section>
{art_sec}
{cta(r, f"Let's talk about your {d['name'].lower()} business")}'''
    return body

def notfound(r):
    return f'''<section class="phero dark"><div class="wrap"><h1>Page not found</h1><p class="lead">The page you are looking for has moved or does not exist.</p><div class="btns"><a class="btn btn-w" href="{r}index.html">Go to the homepage</a><a class="btn btn-o" href="{r}book-a-call.html">Book a free call</a></div></div></section>'''

if __name__ == "__main__":
    build()
