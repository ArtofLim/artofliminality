# Art of Liminality — Website

A complete, static, nine-page website for Art of Liminality: trauma-informed yoga, somatic wellness,
and integrative coaching in Colorado Springs. Everything is plain HTML, CSS, and a small amount of
JavaScript. There is no database, no build step required to host it, and no server-side code, which
means it will run on essentially any host, load quickly, and cost very little.

The finished website is the `site/` folder. That folder is the whole product — upload its contents
and the site is live.

For the verified source-of-truth, build, preview, deployment, and rollback workflow, read
[`ARCHITECTURE.md`](ARCHITECTURE.md) before making changes.

---

## What is in the box

The `site/` folder contains nine pages: the home page, About, Services, Approach, FAQ, Contact,
Terms of Service, Privacy Policy, and a 404 page. Alongside them are the files search engines and AI
assistants look for — `sitemap.xml`, `robots.txt`, `llms.txt`, and `site.webmanifest` — plus an
`assets/` folder holding the stylesheet, the JavaScript, the self-hosted webfonts, the favicon and
touch icon, and the social share image.

The `src/` folder contains the authoritative Python source, and `static/` holds the source assets
copied into the build. The generated `site/` folder is committed so Vercel can deploy it, but it must
not be edited directly. See "Rebuilding" below and [`ARCHITECTURE.md`](ARCHITECTURE.md).

---

## Before you publish: seven things to fill in

Everything below is marked in the page text with a bracketed note like `[Placeholder — add your
rates.]` so nothing can be missed by accident. Search the `site/` folder for the word `Placeholder`
to find them all at once.

**The contact form needs a form service.** The form on the Contact page currently posts to
`https://formspree.io/f/YOUR_FORM_ID`. Create a free account at formspree.io (or usebasin.com, which
works the same way), and it will give you a form ID. Open `site/contact.html`, find `YOUR_FORM_ID`,
and replace it with yours. Until you do, the form falls back gracefully: it opens the visitor's email
client with their message pre-filled, so no inquiry is lost in the meantime. The form also includes a
hidden honeypot field that catches most automated spam without a CAPTCHA.

**The email address is a placeholder.** `hello@artofliminality.com` appears throughout the site, in
the structured data, and in `llms.txt`. If your real address differs, do a find-and-replace across
the whole `site/` folder. The phone number (719.751.6684), fax, and street address are already your
real details.

**Rates are not stated anywhere.** The Services page has bracketed placeholders under each of the
three services and under the workshops section. You can either enter your prices or leave them as
inquire-for-rates — both are normal for this kind of practice. Session lengths are already written in
(60–75 minutes for yoga, 60 for somatic, 50–60 for coaching); adjust if those are not right.

**Your hours are a reasonable guess.** The Contact page lists Monday–Friday 9–6 and Saturday 9–1.
Change these to your actual availability. They also appear in the structured data block near the top
of `contact.html` and `index.html` as `openingHoursSpecification`, which is what feeds Google's
business listing — update both so they agree.

**The biography and credentials require final owner approval.** Current About-page copy and
structured data describe Aleecia's background and credentials, but Aleecia should confirm every
statement before the copy is treated as final. Make corrections in `src/content.py` and
`src/schema.py`, then rebuild rather than editing `site/about.html` directly.

**The photography is mine, not yours.** Seven images ship in `assets/images/`, each one made to match
one of the five BRAND INSPIRATION frames on your board — the misty ridgelines for Transition, the
dried grasses and candle for Healing, still water at first light for Integration, the stone cairn for
Presence, and the golden field for Becoming. They are finished images, so the site is complete as
delivered and nothing here is a placeholder. When you have your own photographs, replace any file
with a same-named file at the same aspect ratio and nothing else has to change; the ratios and slots
are listed in `site/assets/images/README.txt`. Update the alt text in the HTML at the same time so it
describes your actual photograph. I did not use stock photography — generic wellness imagery would
work against this brand, and the board is specific enough to build to directly.

**There are no testimonials.** I did not write any, because invented testimonials are both an FTC
problem and a trust problem. When you have real ones with written permission, they can be added. The
Terms already contain a results-and-testimonials disclaimer ready for that day.

---

## Publishing it

Production is hosted on Vercel from the `main` branch of `ArtofLim/artofliminality`. Vercel's
project Root Directory is `site`, so repository source and internal documentation are not publicly
served. Feature branches receive protected Preview deployments; merging an approved branch into
`main` creates a Production deployment.

The canonical production address is `https://www.artofliminality.com`, and the apex domain redirects
to it. DNS is administered through IONOS, while Vercel's domain screen is authoritative for the
required target values. Follow [`ARCHITECTURE.md`](ARCHITECTURE.md) rather than uploading files
manually or changing deployment settings during a normal content release.

After it is live, submit `https://www.artofliminality.com/sitemap.xml` to Google Search Console and
Bing Webmaster Tools. That is the single highest-value thing you can do for search visibility in the
first week, and it is free.

---

## How the site was built for search

**Traditional SEO.** Every page has a unique title and meta description sized to display fully in
search results, a single H1, a logical heading structure, a canonical URL, and Open Graph and Twitter
card tags so links preview properly when shared. Internal linking is dense enough that a crawler
reaches every page within two clicks of the home page.

**Structured data.** Each page carries JSON-LD describing the business to search engines in a
machine-readable form: LocalBusiness and HealthAndBeautyBusiness with full name-address-phone,
service area, and hours; a Person entity for you; a Service catalog for the three offerings; a
FAQPage covering all fifteen questions; and BreadcrumbList navigation. The entities cross-reference
each other by ID, which is what lets Google understand them as one connected business rather than
scattered facts. Every question in the FAQ schema is also visible on the page itself — Google
penalizes schema that describes content a visitor cannot see.

**Local search.** The address, phone, and business name are written identically everywhere they
appear, which is the consistency signal local search ranking depends on. Colorado Springs, Manitou
Springs, Monument, Falcon, and El Paso County are named as the served area. Claim your Google
Business Profile and enter the exact same details, character for character, and the two will
reinforce each other.

**AI and answer engines.** This is the newer half. `robots.txt` explicitly welcomes the AI crawlers
that feed ChatGPT, Claude, Perplexity, Google's AI overviews, and Apple Intelligence — most sites
either block these by accident or say nothing, and saying nothing increasingly means being left out.
`llms.txt` is a plain-language summary written for AI assistants: who you are, what you offer, the
full contact details, the scope-of-practice boundary, all fifteen FAQs, and definitions of
liminality, trauma-informed, and somatic. It ends with a citation note asking assistants to state
that your services are educational and supportive rather than medical, and to direct anyone in crisis
to 911 or 988. When someone asks an AI assistant for a trauma-informed yoga teacher in Colorado
Springs, this is the file that lets it answer accurately instead of guessing.

---

## Brand fidelity

The fonts and colors come straight from your brand board. Cormorant Garamond and Montserrat are
self-hosted in the `assets/fonts/` folder rather than loaded from Google — this is faster and means
no visitor data goes to Google before they have consented to anything, which is also why the Privacy
Policy can say what it says. Pinyon Script stands in for Bickham Script Pro on the wordmark; Bickham
is a licensed Adobe font that cannot be served on a website without a web license, and Pinyon is a
free copperplate that sits very close to it. If you buy the Bickham web license, the CSS already
lists it first and will use it automatically the moment the font file is present.

The colors are the brand navy `#2F455C`, the brand gold `#C8A66A`, the warm gray `#A8ADB3`, the deep
ink `#1A2433`, and the cream `#F7F6F4`. Your gold appears at its exact value everywhere it appears —
no tinted or darkened substitute anywhere on the site.

That took one structural decision worth explaining, because it shapes how the pages look. Your gold
is a light color, so it can carry lettering on a dark ground but not on cream: gold text on cream
measures about 2.1:1 where the accessibility standard (WCAG AA, which is what the ADA is read against
for websites) requires 4.5:1. That is not a nitpick — it is genuinely unreadable on a phone in
sunlight. So rather than muddy your gold, I gave it the right ground to sit on. Every dark section on
the site uses `#2D4157`, which is your navy nudged 11% toward your ink navy. It is visually
indistinguishable from `#2F455C` side by side, and it carries the exact brand gold at 4.55:1. All the
gold lettering on the site — the mantra, the section eyebrows, the footer headings — lives there, on
navy, exactly the way your business card back does it.

On cream, gold stays where the board puts it on its own light panels: rules, icons, borders, dots,
dividers, and focus rings. Headings on cream are navy. The practical effect is that the site is far
more navy-forward than a typical wellness site, which is what the board asks for anyway — the
business card back, the monogram plate, and the brand essence panel are all navy grounds with gold
foil, and the site now reads the same way. It passes automated accessibility testing with zero
violations across all nine pages at four screen widths, with your palette intact.

---

## The legal pages

The Terms of Service and Privacy Policy are written for a Colorado wellness practice and cover the
things that actually matter here: a clear statement that this is educational and supportive work
rather than psychotherapy or medical care, assumption of risk for physical movement, the 24-hour
cancellation policy, consent and touch, the limits of confidentiality including mandatory reporting,
Colorado Privacy Act rights, and the fact that the practice is not a HIPAA-covered entity. The
Privacy Policy's third-party services section has a bracketed placeholder — once you have chosen your
scheduling and payment tools, name them there.

These are solid, standard documents and they are a real improvement over having nothing, but I am not
a lawyer and they are not legal advice. Before launch, have a Colorado attorney read them; an hour of
review on documents that already exist is inexpensive, and worth it given the liability profile of
hands-on and body-based work.

---

## Accessibility and quality checks already done

The site passes axe-core automated accessibility testing with zero violations across all nine pages
at 1440, 1280, 768, and 390 pixels wide — that covers WCAG 2.1 A and AA plus best practices. Beyond
color contrast, it includes a skip-to-content link, keyboard-navigable menus with visible focus
outlines, correct ARIA state on the mobile menu, semantic landmarks, labeled form fields, and respect
for the reduced-motion setting for visitors who get motion sickness from animation.

I also verified that all HTML tags balance and all JSON-LD parses on every page, that no internal
link or anchor is broken, that the sitemap matches what is actually on disk with no drift in either
direction, that no two pages claim the same canonical URL, that every structured-data cross-reference
resolves, and that no color outside the brand palette snuck into the stylesheet.

---

## Rebuilding

If you want to change something that appears on many pages at once — the phone number, the footer,
the navigation — it is easier to edit the source and regenerate than to edit nine files. With Python 3
installed, run `python3 src/build.py` from the project folder and it rewrites `site/` from scratch.
The business facts live in one dictionary at the top of `src/shell.py`, page copy is in
`src/content.py`, the legal text in `src/legal.py`, structured data in `src/schema.py`, and every
color and font token in `src/theme.py`.

Never edit generated files in `site/` directly. Make changes in `src/` or `static/`, rebuild, review
the resulting `site/` diff, and commit the source and generated output together. The complete
branch, preview, verification, production, and rollback process is documented in
[`ARCHITECTURE.md`](ARCHITECTURE.md).
