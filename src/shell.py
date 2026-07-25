# -*- coding: utf-8 -*-
"""Shared page shell: SVG marks, <head>, navigation, footer, structured data."""

import json

# ---------------------------------------------------------------- brand facts
BIZ = {
    "name": "Art of Liminality",
    "person": "Aleecia Mata",
    "credential": "RYT-200",
    "role": "Certified Trauma-Informed Yoga Instructor &amp; Peer Support Coach",
    "phone_display": "719.751.6684",
    "phone_e164": "+17197516684",
    "fax_display": "877.653.0852",
    "email": "hello@artofliminality.com",
    "street": "525 N. Cascade Avenue",
    "city": "Colorado Springs",
    "region": "CO",
    "postal": "80903",
    "country": "US",
    "lat": 38.8449,
    "lon": -104.8259,
    "origin": "https://www.artofliminality.com",
    "tagline": "Honoring the Space Between",
    "mission": "The Practice of Becoming",
    "services_line": "Trauma-Informed Yoga &bull; Somatic Wellness &bull; Integrative Coaching",
    "mantra": "In the space between, we honor. We heal. We become.",
    "updated": "July 25, 2026",
}

NAV = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("services.html", "Services"),
    ("approach.html", "Approach"),
    ("faq.html", "FAQ"),
    ("contact.html", "Contact"),
]

# ------------------------------------------------------------------- SVG art
DRAGONFLY = """<svg viewBox="0 0 100 78" fill="none" stroke="currentColor" stroke-width="1.6" \
stroke-linecap="round" aria-hidden="true" focusable="false">
<circle cx="50" cy="9" r="3.6"/>
<path d="M50 13.2V70"/>
<path d="M45.6 20.5h8.8M45.2 25.5h9.6M46 55h8M46.8 61h6.4M47.6 66.5h4.8"/>
<path d="M48.4 28.6C38 21.4 22 18.6 9.5 22.8 3.6 24.8 1.5 29 6 31.9c9.4 6 28.6 5.6 42.4 1.4Z"/>
<path d="M51.6 28.6C62 21.4 78 18.6 90.5 22.8c5.9 2 8 6.2 3.5 9.1-9.4 6-28.6 5.6-42.4 1.4Z"/>
<path d="M48.4 36.4C39.6 32.6 25.4 33.6 16 39.2c-4.6 2.7-5.2 6.8-.6 8.2 8.4 2.6 24.6-3 33-7.6Z"/>
<path d="M51.6 36.4c8.8-3.8 23-2.8 32.4 2.8 4.6 2.7 5.2 6.8.6 8.2-8.4 2.6-24.6-3-33-7.6Z"/>
</svg>"""

MONOGRAM = """<svg viewBox="0 0 120 156" role="img" aria-label="Art of Liminality monogram: \
letter A, dragonfly, letter L" focusable="false">
<text x="60" y="52" text-anchor="middle" font-family="'Cormorant Garamond',Georgia,serif" \
font-size="66" font-weight="500" fill="currentColor">A</text>
<g fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" opacity=".95">
<circle cx="60" cy="58" r="2.2"/>
<circle cx="60" cy="64.5" r="1.6"/>
<path d="M59.0 63.5 C48.4 54.7 33.3 52.6 21.0 52.0 C31.7 57.7 45.6 63.8 59.0 63.5Z"/>
<path d="M61.0 63.5 C74.7 65.0 88.5 58.3 99.0 52.0 C86.9 53.2 71.9 55.8 61.0 63.5Z"/>
<path d="M59.0 66.0 C46.5 66.6 34.9 74.2 26.0 81.0 C36.7 78.2 49.8 73.9 59.0 66.0Z"/>
<path d="M61.0 66.0 C69.7 75.0 83.1 78.8 94.0 81.0 C84.9 74.8 73.0 67.7 61.0 66.0Z"/>
<path d="M60 66V96"/>
</g>
<text x="60" y="150" text-anchor="middle" font-family="'Cormorant Garamond',Georgia,serif" \
font-size="66" font-weight="500" fill="currentColor">L</text>
</svg>"""

# The brand board's four line icons, redrawn as fine gold strokes:
#   Grounded Presence (lotus) - Trauma Informed (seated figure)
#   Somatic Healing (rising sun) - Compassionate Care (heart held in hands)
_IC = ('<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.15" '
       'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">')

ICONS = {
    # Lotus: a centre petal with two inner and two outer petals, on water.
    "grounded": _IC + '<path d="M24 32.5c-3.4-4-5.1-8.3-5.1-12 0-2.7.9-4.9 2.5-6.7L24 10.5l2.6 3.3c1.6 1.8 2.5 4 2.5 6.7 0 3.7-1.7 8-5.1 12Z"/>'
    '<path d="M24 32.5c-5.2-1.3-9-4-11.1-7.4-1.5-2.4-2-4.9-1.5-7.3l.7-3.5 3.4 1.3c2.3.9 4.1 2.4 5.5 4.5 2 3.1 2.9 7.2 3 12.4Z"/>'
    '<path d="M24 32.5c5.2-1.3 9-4 11.1-7.4 1.5-2.4 2-4.9 1.5-7.3l-.7-3.5-3.4 1.3c-2.3.9-4.1 2.4-5.5 4.5-2 3.1-2.9 7.2-3 12.4Z"/>'
    '<path d="M24 32.5c-5.6 1.1-10.5.3-13.9-1.9-2.5-1.6-3.9-3.5-4.4-5.7l-.8-3.5 3.6-.5c2.4-.3 4.6.2 6.7 1.5 3.1 1.9 6.1 5.3 8.8 10.1Z"/>'
    '<path d="M24 32.5c5.6 1.1 10.5.3 13.9-1.9 2.5-1.6 3.9-3.5 4.4-5.7l.8-3.5-3.6-.5c-2.4-.3-4.6.2-6.7 1.5-3.1 1.9-6.1 5.3-8.8 10.1Z"/>'
    '<path d="M7 36.5h34"/><path d="M13 40.5h22"/></svg>',
    # Seated figure: head, folded torso, arms resting on crossed legs.
    "trauma": _IC + '<circle cx="24" cy="11.5" r="4"/>'
    '<path d="M24 16.2c-4 0-6.6 2.9-7.3 6.6l-1.3 7"/>'
    '<path d="M24 16.2c4 0 6.6 2.9 7.3 6.6l1.3 7"/>'
    '<path d="M15.4 29.8c-2.4 1.1-3.6 2.6-3.6 4 0 2 2.4 3.2 5.6 3.2h13.2c3.2 0 5.6-1.2 5.6-3.2 0-1.4-1.2-2.9-3.6-4"/>'
    '<path d="M17.4 37c2-2.4 4-3.6 6.6-3.6s4.6 1.2 6.6 3.6"/>'
    '<path d="M11 40.5h26"/></svg>',
    # Rising sun over a still horizon.
    "somatic": _IC + '<path d="M14.5 32a9.5 9.5 0 0 1 19 0"/>'
    '<path d="M8 32h32"/><path d="M11 37h26"/><path d="M16 42h16"/>'
    '<path d="M24 6.5v4.5M9.6 12.1l3.2 3.2M38.4 12.1l-3.2 3.2M4.5 26H9M39 26h4.5"/></svg>',
    # A heart held in two open hands.
    "compassion": _IC + '<path d="M24 27.5s-8.6-5.3-8.6-11c0-3.2 2.4-5.8 5.4-5.8 1.9 0 3 1 3.2 2 .2-1 1.3-2 3.2-2 3 0 5.4 2.6 5.4 5.8 0 5.7-8.6 11-8.6 11Z"/>'
    '<path d="M14 24.5c-2.6 1.6-4.2 4.3-4.2 7.4v6"/>'
    '<path d="M34 24.5c2.6 1.6 4.2 4.3 4.2 7.4v6"/>'
    '<path d="M9.8 34.5c4.5 3.4 9.2 5.1 14.2 5.1s9.7-1.7 14.2-5.1"/></svg>',
}


# --------------------------------------------------------------- head + shell
def head(page):
    """page: dict with title, desc, slug, schema (list of dicts), og_type"""
    url = BIZ["origin"] + "/" + ("" if page["slug"] == "index.html" else page["slug"])
    schema_blocks = "\n".join(
        '<script type="application/ld+json">%s</script>'
        % json.dumps(s, ensure_ascii=False, separators=(",", ":"))
        for s in page.get("schema", [])
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{page['title']}</title>
<meta name="description" content="{page['desc']}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="author" content="{BIZ['person']}, {BIZ['credential']}">
<meta name="geo.region" content="US-CO">
<meta name="geo.placename" content="Colorado Springs">
<meta name="geo.position" content="{BIZ['lat']};{BIZ['lon']}">
<meta name="theme-color" content="#2F455C">
<!-- Open Graph -->
<meta property="og:type" content="{page.get('og_type','website')}">
<meta property="og:site_name" content="{BIZ['name']}">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{page['title']}">
<meta property="og:description" content="{page['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BIZ['origin']}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Art of Liminality — Honoring the Space Between. Trauma-informed yoga in Colorado Springs.">
<!-- Twitter/X -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{page['title']}">
<meta name="twitter:description" content="{page['desc']}">
<meta name="twitter:image" content="{BIZ['origin']}/assets/og-image.png">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/montserrat-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/montserrat-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/pinyon-script-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/styles.css">
{schema_blocks}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(slug):
    def links(cls=""):
        out = []
        for href, label in NAV:
            cur = ' aria-current="page"' if href == slug else ""
            out.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
        return "\n".join(out)

    return f"""<header class="site-header">
<div class="shell">
<nav class="nav" aria-label="Primary">
<a class="brand-lockup" href="index.html" aria-label="Art of Liminality — home">
{MONOGRAM}
<span><span class="l1">Art of</span><span class="l2">Liminality</span></span>
</a>
<ul class="nav-links">
{links()}
<li><a class="btn" style="color:var(--cream)" href="contact.html#inquire">Begin</a></li>
</ul>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="Menu">
<span></span><span></span><span></span>
</button>
</nav>
</div>
<div class="nav-drawer" id="mobile-nav">
<ul>
{links()}
<li><a href="contact.html#inquire">Begin &mdash; Book a Conversation</a></li>
</ul>
</div>
</header>
"""


def footer(year=2026):
    nav_items = "\n".join(
        f'<li><a href="{h}">{l}</a></li>' for h, l in NAV
    )
    return f"""<footer class="site-footer">
<div class="shell">
<div class="footer-grid">
<div>
<div class="footer-mark">
{MONOGRAM}
<span><span class="l1">Art of</span><span class="l2">Liminality</span></span>
</div>
<p class="small" style="color:rgba(247,246,244,.72);max-width:38ch">{BIZ['tagline']} &mdash; {BIZ['mission']}.
Trauma-informed yoga, somatic wellness, and integrative coaching in Colorado Springs, Colorado.</p>
<p class="footer-disclaimer">Art of Liminality offers movement, somatic, and coaching services.
These services are educational and supportive in nature and are not medical care, psychotherapy,
or a substitute for treatment by a licensed healthcare or mental health professional.</p>
</div>
<div>
<h2 class="footer-h">Explore</h2>
<ul class="footer-list">
{nav_items}
</ul>
</div>
<div>
<h2 class="footer-h">Connect</h2>
<ul class="footer-list">
<li><a href="tel:{BIZ['phone_e164']}">{BIZ['phone_display']}</a></li>
<li><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li>
<li>Fax {BIZ['fax_display']}</li>
<li><address style="font-style:normal;line-height:1.8">{BIZ['street']}<br>{BIZ['city']}, {BIZ['region']} {BIZ['postal']}</address></li>
</ul>
</div>
</div>
<div class="footer-bottom">
<span>&copy; {year} {BIZ['name']}. {BIZ['person']}, {BIZ['credential']}. All rights reserved.</span>
<nav aria-label="Legal">
<a href="terms.html">Terms of Service</a>
<a href="privacy.html">Privacy Policy</a>
<a href="contact.html">Contact</a>
</nav>
</div>
</div>
</footer>
<script src="assets/main.js" defer></script>
</body>
</html>
"""


def ornament():
    return f'<div class="ornament" aria-hidden="true" style="color:var(--gold)">{DRAGONFLY}</div>'


def breadcrumb(label):
    return (
        '<p class="breadcrumb"><a href="index.html">Home</a><span>&bull;</span>'
        f"{label}</p>"
    )
