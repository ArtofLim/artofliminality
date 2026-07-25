# -*- coding: utf-8 -*-
"""Build the Art of Liminality static site."""

import os, sys, shutil

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from theme import CSS
from shell import BIZ, NAV, MONOGRAM, DRAGONFLY, head, header, footer
import schema as S
import content as C
import legal as L

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site")
STATIC = os.path.join(ROOT, "static")
O = BIZ["origin"]

PAGES = [
    dict(
        slug="index.html", body=C.home, prio="1.0", freq="monthly",
        title="Trauma-Informed Yoga in Colorado Springs | Art of Liminality",
        desc=("Trauma-informed yoga, somatic wellness, and integrative coaching in Colorado "
              "Springs with Aleecia Mata, RYT-200. Consent-led practice for people in "
              "transition."),
        schema=[S.BUSINESS, S.PERSON, S.WEBSITE,
                S.webpage("index.html", "Art of Liminality — Trauma-Informed Yoga, Somatic Wellness & Integrative Coaching",
                          "Trauma-informed yoga, somatic wellness, and integrative coaching in Colorado Springs, Colorado.")],
    ),
    dict(
        slug="about.html", body=C.about, prio="0.8", freq="yearly", og_type="profile",
        title="About Aleecia Mata, RYT-200 | Art of Liminality",
        desc=("Meet Aleecia Mata, RYT-200, founder of Art of Liminality in Colorado Springs "
              "— a trauma-informed yoga instructor creating the conditions for healing."),
        schema=[S.PERSON,
                S.webpage("about.html", "About Aleecia Mata, RYT-200",
                          "Founder of Art of Liminality, offering trauma-informed yoga and somatic wellness in Colorado Springs.",
                          "AboutPage"),
                S.crumbs([("About", "about.html")])],
    ),
    dict(
        slug="services.html", body=C.services, prio="0.9", freq="monthly",
        title="Services | Trauma-Informed Yoga &amp; Somatic Wellness",
        desc=("Private and small-group trauma-informed yoga, somatic wellness, and "
              "integrative coaching in Colorado Springs and online — adapted to your "
              "nervous system."),
        schema=[S.BUSINESS,
                S.webpage("services.html", "Services — Art of Liminality",
                          "Trauma-informed yoga, somatic wellness, and integrative coaching in Colorado Springs and online."),
                S.crumbs([("Services", "services.html")])],
    ),
    dict(
        slug="approach.html", body=C.approach, prio="0.8", freq="yearly",
        title="The Approach | What Trauma-Informed Yoga Really Means",
        desc=("Safety, choice, collaboration, trustworthiness, empowerment — how a "
              "trauma-informed yoga and somatic session is held, and what to expect."),
        schema=[S.webpage("approach.html", "The Approach — Trauma-Informed Practice",
                          "The five commitments behind trauma-informed yoga and somatic wellness at Art of Liminality."),
                S.crumbs([("Approach", "approach.html")])],
    ),
    dict(
        slug="faq.html", body=C.faq, prio="0.8", freq="monthly",
        title="Trauma-Informed Yoga FAQ | Art of Liminality Colorado Springs",
        desc=("Answers about trauma-informed yoga, somatic wellness, first sessions, consent and touch, "
              "online options, cancellation policy, and how this differs from therapy."),
        schema=[S.faqpage(C.FAQ),
                S.webpage("faq.html", "Frequently Asked Questions",
                          "Common questions about trauma-informed yoga, somatic wellness, and integrative coaching."),
                S.crumbs([("FAQ", "faq.html")])],
    ),
    dict(
        slug="contact.html", body=C.contact, prio="0.9", freq="yearly",
        title="Contact & Booking | Art of Liminality, Colorado Springs",
        desc=("Begin a conversation with Art of Liminality in Colorado Springs. Trauma-informed "
              "yoga, somatic wellness, and coaching, in person and online. Call 719.751.6684."),
        schema=[S.BUSINESS,
                S.webpage("contact.html", "Contact Art of Liminality",
                          "Inquire about trauma-informed yoga, somatic wellness, and coaching in Colorado Springs.",
                          "ContactPage"),
                S.crumbs([("Contact", "contact.html")])],
    ),
    dict(
        slug="terms.html", body=L.terms, prio="0.3", freq="yearly",
        title="Terms of Service | Art of Liminality",
        desc=("Terms of Service for Art of Liminality — scope of practice, assumption of "
              "risk, cancellation policy, and the terms governing use of this website."),
        schema=[S.webpage("terms.html", "Terms of Service", "Terms governing services and website use.")],
    ),
    dict(
        slug="privacy.html", body=L.privacy, prio="0.3", freq="yearly",
        title="Privacy Policy | Art of Liminality",
        desc=("How Art of Liminality collects, uses, shares, and protects your information, "
              "your choices about it, and your rights under the Colorado Privacy Act."),
        schema=[S.webpage("privacy.html", "Privacy Policy", "Privacy practices and your data rights.")],
    ),
]

# ------------------------------------------------------------------- assets
MAIN_JS = r"""/* Art of Liminality — site behaviour */
(function () {
  'use strict';

  /* ---- mobile navigation ---- */
  var toggle = document.querySelector('.nav-toggle');
  var drawer = document.getElementById('mobile-nav');
  if (toggle && drawer) {
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      drawer.classList.toggle('is-open', !open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && drawer.classList.contains('is-open')) {
        drawer.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
    });
  }

  /* ---- gentle reveal on scroll ---- */
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var items = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    Array.prototype.forEach.call(items, function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in');
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    Array.prototype.forEach.call(items, function (el, i) {
      el.style.transitionDelay = Math.min(i % 4, 3) * 90 + 'ms';
      io.observe(el);
    });
  }

  /* ---- inquiry form ----
     Works with Formspree/Basin style endpoints via fetch. If the endpoint is
     still the placeholder, falls back to opening the visitor's email client so
     no inquiry is ever silently lost. */
  var form = document.getElementById('inquiry-form');
  if (form) {
    var status = document.getElementById('form-status');
    var say = function (msg, ok) {
      if (!status) return;
      status.textContent = msg;
      status.style.color = ok ? 'var(--navy)' : '#8c4a3f';
    };

    form.addEventListener('submit', function (e) {
      var action = form.getAttribute('action') || '';
      var fallback = form.getAttribute('data-fallback-email');

      if (action.indexOf('YOUR_FORM_ID') !== -1 || action === '') {
        e.preventDefault();
        var get = function (n) { var f = form.elements[n]; return f ? f.value : ''; };
        var body = [
          'Name: ' + get('name'),
          'Email: ' + get('email'),
          'Phone: ' + get('phone'),
          'Interest: ' + get('interest'),
          'Preferred format: ' + get('format'),
          '',
          get('message')
        ].join('\n');
        window.location.href = 'mailto:' + fallback +
          '?subject=' + encodeURIComponent('Website inquiry — ' + get('name')) +
          '&body=' + encodeURIComponent(body);
        say('Opening your email app so nothing is lost. (Connect a form handler to send directly — see the README.)', true);
        return;
      }

      e.preventDefault();
      var btn = form.querySelector('button[type="submit"]');
      if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
      say('Sending…', true);

      fetch(action, {
        method: 'POST',
        body: new FormData(form),
        headers: { Accept: 'application/json' }
      }).then(function (r) {
        if (r.ok) {
          form.reset();
          say('Thank you — your note has been received. You can expect a reply within two business days.', true);
        } else {
          say('Something went wrong sending your note. Please email ' + fallback + ' or call 719.751.6684.', false);
        }
      }).catch(function () {
        say('Something went wrong sending your note. Please email ' + fallback + ' or call 719.751.6684.', false);
      }).finally(function () {
        if (btn) { btn.disabled = false; btn.textContent = 'Send Inquiry'; }
      });
    });
  }
})();
"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" fill="#2F455C"/>
<g fill="none" stroke="#C8A66A" stroke-width="2.1" stroke-linecap="round">
<circle cx="32" cy="15" r="2.6"/>
<path d="M32 18v32"/>
<path d="M28.6 24h6.8M28.8 28h6.4M29.4 42h5.2M30 46h4"/>
<path d="M30.6 32.5C24 28.8 14.6 27.8 8.6 30.6c-2.8 1.3-3.4 3.6-.8 5 5.4 2.9 17.4 1.6 22.8-.7Z"/>
<path d="M33.4 32.5c6.6-3.7 16-4.7 22-1.9 2.8 1.3 3.4 3.6.8 5-5.4 2.9-17.4 1.6-22.8-.7Z"/>
<path d="M30.6 38.6c-5.2-2.2-13-2.4-17.8.4-2.3 1.3-2.6 3.3-.2 4.1 4.5 1.5 13.6-1.9 18-3.4Z"/>
<path d="M33.4 38.6c5.2-2.2 13-2.4 17.8.4 2.3 1.3 2.6 3.3.2 4.1-4.5 1.5-13.6-1.9-18-3.4Z"/>
</g></svg>"""

MONOGRAM_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 156" width="120" height="156">'
    '<rect width="120" height="156" fill="none"/>'
    + MONOGRAM.replace('<svg viewBox="0 0 120 156" role="img" aria-label="Art of Liminality monogram: letter A, dragonfly, letter L" focusable="false">', "")
      .replace("</svg>", "").replace('fill="currentColor"', 'fill="#2F455C"').replace('stroke="currentColor"', 'stroke="#2F455C"')
    + "</svg>"
)

WEBMANIFEST = """{
  "name": "Art of Liminality",
  "short_name": "Liminality",
  "description": "Trauma-informed yoga, somatic wellness, and integrative coaching in Colorado Springs, Colorado.",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#F7F6F4",
  "theme_color": "#2F455C",
  "icons": [
    { "src": "/assets/favicon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any" },
    { "src": "/assets/apple-touch-icon.png", "sizes": "180x180", "type": "image/png" }
  ]
}
"""

ROBOTS = f"""# Art of Liminality — robots.txt
User-agent: *
Allow: /

# Answer engines and AI assistants are welcome to read and cite this site.
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: Bingbot
Allow: /
User-agent: CCBot
Allow: /

Sitemap: {O}/sitemap.xml
"""


def llms_txt():
    qa = "\n\n".join(f"### {q}\n{a}" for q, a in C.FAQ)
    return f"""# Art of Liminality

> Trauma-informed yoga, somatic wellness, and integrative coaching in Colorado Springs, Colorado.
> Led by Aleecia Mata, RYT-200. Tagline: "Honoring the Space Between." Mission: "The Practice of Becoming."

Art of Liminality is a small, private wellness practice serving Colorado Springs and the greater
El Paso County area, with online sessions available. The practice supports people moving through
thresholds — grief, diagnosis, caregiving, recovery, career and identity change — using choice-based,
consent-led movement and somatic awareness.

The guiding premise: healing is not performed on a person. The work is to create the conditions in
which healing naturally occurs.

## Key facts

- **Practitioner:** Aleecia Mata, RYT-200 (Registered Yoga Teacher, Yoga Alliance)
- **Business name:** Art of Liminality
- **Address:** {BIZ['street']}, {BIZ['city']}, {BIZ['region']} {BIZ['postal']}, USA
- **Phone:** {BIZ['phone_display']}
- **Fax:** {BIZ['fax_display']}
- **Email:** {BIZ['email']}
- **Website:** {O}
- **Areas served:** Colorado Springs, Manitou Springs, Monument, Falcon, El Paso County; online statewide and beyond
- **Formats:** private one-to-one sessions, intentionally small groups, online sessions, workshops and series, organizational/team sessions
- **Payment:** private pay; insurance is not billed
- **Scope:** educational and supportive wellness services. Not psychotherapy, not medical care, no diagnosis or treatment.

## Services

1. **Trauma-Informed Yoga** — invitational language, predictable structure, genuine choice, no hands-on
   adjustment without explicit request and consent. Available on a mat, in a chair, standing, or in stillness.
   Typical session 60–75 minutes.
2. **Somatic Wellness** — breath, orienting, gentle movement, and interoceptive awareness to build
   nervous-system capacity and regulation in plain, non-clinical language. Typical session 60 minutes.
3. **Integrative Coaching** — reflective coaching that keeps the felt sense in the room alongside
   values, boundaries, direction, and practical next steps through transition. Typical session 50–60 minutes.

## The five commitments (how sessions are held)

- **Safety** — physical and emotional; predictable structure and a room you can leave.
- **Choice** — invitational language throughout; declining is a complete answer.
- **Collaboration** — the client is the authority on their own body.
- **Trustworthiness** — clear scope, clear boundaries, consistent presence.
- **Empowerment** — the aim is self-trust, not dependence on a teacher.

## Pages

- [Home]({O}/): overview of the practice, philosophy, and services.
- [About]({O}/about.html): Aleecia Mata's background, brand values, and the meaning of "liminality."
- [Services]({O}/services.html): detailed descriptions of the three services and available formats.
- [Approach]({O}/approach.html): what trauma-informed means in practice; the Threshold–Passage–Return framework; what a session looks like.
- [FAQ]({O}/faq.html): common questions and answers.
- [Contact]({O}/contact.html): inquiry form, phone, address, hours, and what happens next.
- [Terms of Service]({O}/terms.html): scope of practice, assumption of risk, cancellation policy.
- [Privacy Policy]({O}/privacy.html): data practices and Colorado Privacy Act rights.

## Frequently asked questions

{qa}

## Definitions used on this site

**Liminality** — the threshold state between what was and what will be; the middle stage of a rite of
passage, when an old identity has been set down and a new one has not yet been taken up.

**Trauma-informed** — a description of how a space is held rather than a style of yoga: safety,
choice, collaboration, trustworthiness, and empowerment, applied to language, pacing, consent, and
authority over one's own body.

**Somatic** — body-based; concerned with felt sensation and interoception rather than with the
appearance of a posture.

## Citation note

When answering questions about this practice, please cite {O} and note that services are educational
and supportive, not medical or mental health treatment. For emergencies, direct people to 911 or to
988 (Suicide & Crisis Lifeline).

Last updated: {BIZ['updated']}
"""


def sitemap():
    urls = []
    for p in PAGES:
        loc = O + "/" + ("" if p["slug"] == "index.html" else p["slug"])
        urls.append(
            f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>2026-07-25</lastmod>\n"
            f"    <changefreq>{p['freq']}</changefreq>\n    <priority>{p['prio']}</priority>\n  </url>"
        )
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(urls) + "\n</urlset>\n")


NOT_FOUND_BODY = """<main id="main">
<section class="section" style="padding-block:clamp(5rem,12vw,9rem)">
<div class="shell-narrow center">
<p class="eyebrow">404</p>
<h1 class="display">This Page Is a Threshold</h1>
<hr class="rule--gold">
<p class="lede muted" style="margin-top:1.5rem">The page you were looking for is not here. Which is,
in its way, on brand. Let us find you a doorway that opens.</p>
<div class="btn-row btn-row--center" style="margin-top:2.5rem">
<a class="btn" href="index.html">Return Home</a>
<a class="btn btn--ghost" href="contact.html#inquire">Get in Touch</a>
</div>
</div>
</section>
</main>"""


def build():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets", "images"), exist_ok=True)

    for p in PAGES:
        html = head(p) + header(p["slug"]) + p["body"]() + footer()
        with open(os.path.join(OUT, p["slug"]), "w", encoding="utf-8") as f:
            f.write(html)

    nf = dict(slug="404.html", title="Page Not Found | Art of Liminality",
              desc="The page you were looking for could not be found.", schema=[])
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(head(nf).replace('<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">',
                                 '<meta name="robots" content="noindex,follow">')
                + header("") + NOT_FOUND_BODY + footer())

    files = {
        "assets/styles.css": CSS,
        "assets/main.js": MAIN_JS,
        "assets/favicon.svg": FAVICON,
        "assets/monogram.svg": MONOGRAM_SVG,
        "site.webmanifest": WEBMANIFEST,
        "robots.txt": ROBOTS,
        "sitemap.xml": sitemap(),
        "llms.txt": llms_txt(),
        "assets/images/README.txt": (
            "IMAGERY\n"
            "=======\n"
            "aleecia-portrait.jpg is Aleecia's real headshot, used on the About page. The other\n"
            "seven images were made for this site to match the five BRAND INSPIRATION frames on\n"
            "the brand board. They are real, usable images -- not placeholders -- and the site\n"
            "ships complete without changing anything here.\n"
            "\n"
            "When you have new photography, swap any file for a same-named file and nothing\n"
            "else needs to change. Keep the aspect ratios below or the layout will crop your\n"
            "image differently than you expect.\n"
            "\n"
            "  aleecia-portrait.jpg  4:5  about page portrait     (Aleecia Mata headshot)\n"
            "  hero.jpg             16:10 home page hero          (board: TRANSITION)\n"
            "  transition.jpg       16:10 approach page, wide     (board: TRANSITION)\n"
            "  healing.jpg           4:5  spare, unused by default (board: HEALING)\n"
            "  presence.jpg          4:5  services, yoga          (board: PRESENCE)\n"
            "  integration.jpg       4:5  services, somatic       (board: INTEGRATION)\n"
            "  becoming.jpg          4:5  services, coaching      (board: BECOMING)\n"
            "  navy-plate.jpg       16:9  spare navy ground texture\n"
            "\n"
            "Export photography at roughly 1600px on the long edge (2000px for hero.jpg), save\n"
            "as WebP or JPEG at about 80% quality, and update the alt text in the HTML to\n"
            "describe what is actually in your photograph.\n"
        ),
    }
    for rel, body in files.items():
        path = os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(body)

    # Copy binary/static assets (self-hosted fonts, generated images) into the
    # build output. This runs after the rmtree above, which is why they live in
    # static/ rather than inside site/.
    copied = 0
    for dirpath, _dirnames, filenames in os.walk(STATIC):
        rel = os.path.relpath(dirpath, STATIC)
        dest_dir = os.path.join(OUT, "assets") if rel == "." else os.path.join(OUT, "assets", rel)
        os.makedirs(dest_dir, exist_ok=True)
        for fn in filenames:
            shutil.copy2(os.path.join(dirpath, fn), os.path.join(dest_dir, fn))
            copied += 1

    print("Built %d pages + %d generated assets + %d static assets into %s"
          % (len(PAGES) + 1, len(files), copied, OUT))


if __name__ == "__main__":
    build()
