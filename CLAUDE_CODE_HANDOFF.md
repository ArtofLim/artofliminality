# Handoff: Art of Liminality website → Claude Code

This document is written to bring Claude Code up to speed on a project that was built in a
different Claude session (Cowork/Claude in the browser). Nothing here is a legal or technical
requirement — it's the context a new collaborator would need before touching the code.

Paste the "Onboarding prompt" near the bottom of this file as your first message to Claude Code
in this repo. It tells Claude Code to read this document and the source before doing anything.

---

## 1. What this project is

A complete, static nine-page marketing website for **Art of Liminality** — a trauma-informed
yoga, somatic wellness, and integrative coaching practice run by Aleecia Mata in Colorado
Springs, Colorado. Plain HTML/CSS/JS, no framework, no server, no database. It is generated from
Python source rather than hand-written HTML.

**Live repo:** `github.com/ArtofLim/artofliminality` (pushed via a dedicated SSH deploy key,
kept intentionally separate from the owner's personal GitHub account — see §6).
**Hosting:** Vercel, framework preset "Other," no build command, static output.

---

## 2. Important: this repo currently holds the *built output only*

When this project was pushed to GitHub, only the compiled `site/` folder's contents were pushed
(flattened to the repo root) — **not** the Python source that generates it. That was a
deliberate simplification to get something live on Vercel fast, not a permanent decision.

**This matters a lot for Claude Code.** If the repo Claude Code is opening only contains the
compiled HTML files, any edit made by hand-editing `about.html` etc. will:
- work fine for that one file, but
- drift out of sync with the Python source (which still exists in the original build environment
  and is the actual source of truth for shared chrome — header, footer, nav, color tokens, fonts,
  the dragonfly monogram, structured data, and all boilerplate repeated across all nine pages),
- be silently overwritten if anyone later reruns `python3 src/build.py` from the original source.

**Before doing any real work, check which situation you're in:**

- If `src/` (a folder with `build.py`, `content.py`, `theme.py`, `shell.py`, `schema.py`,
  `legal.py`, `make_art.py`, `make_images.py`) exists in this repo alongside `site/`, you have
  the full source. Edit the Python, then run `python3 src/build.py` to regenerate `site/`. Do
  **not** hand-edit files inside `site/` directly — they get overwritten on every rebuild.

- If only the flat HTML/CSS/JS files exist (no `src/` folder), you only have the compiled
  output. In that case, either:
  1. Ask the user for the `src/` and `static/` folders (they should exist in whatever workspace
     originally built this site — the Cowork session, or wherever they were saved locally), and
     add them to this repo before making structural changes; or
  2. If it's a genuinely small, page-specific copy fix, it's reasonable to hand-edit the HTML
     directly — just flag to the user that this creates drift from the Python source if one
     still exists elsewhere, so they know to reconcile it later.

---

## 3. Site map

| File | Page |
|---|---|
| `index.html` | Home |
| `about.html` | About — Aleecia's bio, credentials, brand values |
| `services.html` | Services — the three offerings + workshops, with rate placeholders |
| `approach.html` | Approach — trauma-informed philosophy, the process |
| `faq.html` | FAQ — fifteen Q&As, also present as FAQPage JSON-LD |
| `contact.html` | Contact — form (Formspree) + phone/email, hours |
| `terms.html` | Terms of Service |
| `privacy.html` | Privacy Policy |
| `404.html` | Not found |

Supporting files: `sitemap.xml`, `robots.txt`, `llms.txt` (AI-assistant-facing summary),
`site.webmanifest`, and `assets/` (self-hosted webfonts, generated images, styles.css, main.js).

---

## 4. Brand system (do not deviate without asking)

This site went through a hard rejection-and-rebuild cycle earlier in its life because an
earlier draft ignored the brand board. Whoever touches this project next should treat the brand
system as close to non-negotiable:

**Colors** — from the brand board, used at exact values:
- Deep navy `#2F455C` (a nudged variant `#2D4157` is used specifically as the background for
  dark sections/gold-lettering, because gold-on-cream fails WCAG AA contrast — see the
  "Brand fidelity" section of `README.md` for the exact rationale and math)
- Warm gold `#C8A66A` — always at exact value, never darkened/muddied for contrast reasons
- Soft cream `#F7F6F4`
- Warm gray `#A8ADB3`
- Ink navy `#1A2433`

**Fonts** — self-hosted, no Google Fonts, no third-party font requests:
- Montserrat (headings/tracked caps/body)
- Cormorant Garamond
- Pinyon Script standing in for Bickham Script Pro on the wordmark (Bickham is licensed; if the
  client buys a web license, the CSS already prefers it first and falls back to Pinyon)

**Logo / monogram** — a stacked "A / dragonfly / L" mark (matches the client's actual embossed
business-card back). This went through two rejected iterations before landing:
1. First version was an abstract two-lobe shape — rejected as "not dragonfly enough."
2. Second version used crossing vein-lined ellipse wings — rejected as looking like a "Día de
   los Muertos" ornamental bug, too busy.
3. **Current version** (in `src/shell.py`, the `MONOGRAM` constant): a clean bowtie of four
   simple pointed-petal wings (no internal vein lines), a small head bead, a plain straight tail,
   no segment ticks. This is the one that matched the real card. **If asked to touch the logo
   again, look at the actual business card reference before changing anything** — the client is
   visually particular about this and has rejected two prior attempts.

**Imagery** — no stock photography (network in the original build sandbox couldn't reach image
CDNs anyway, but the deliberate choice was made independent of that constraint: generic wellness
stock photography would undercut this specific, detailed brand board). All images are
procedurally generated to match the five "brand inspiration" photo frames on the board
(Transition / Healing / Integration / Presence / Becoming), via `src/make_art.py`. One real
photo exists: `assets/images/aleecia-portrait.jpg`, an actual headshot of the practitioner used
on the About page.

**Accessibility** — zero axe-core violations across all nine pages at four viewport widths was
achieved and should be maintained. If you change colors or type sizes, recheck contrast.

---

## 5. What's done vs. what's still a placeholder

Fully built: all nine pages, SEO (unique titles/descriptions/canonicals/OG/Twitter cards),
structured data (LocalBusiness, Person, Service, FAQPage, BreadcrumbList, cross-referenced by
`@id`), AI-crawler-facing `robots.txt` and `llms.txt`, self-hosted fonts, procedurally generated
brand imagery, the real bio/photo/credentials for Aleecia Mata, Terms of Service and Privacy
Policy written for a Colorado wellness practice, and the corrected dragonfly monogram.

**Still marked `[Placeholder]` in the HTML** (search for the literal word "Placeholder" to find
all of them):
- `contact.html` — business hours (currently a reasonable guess: Mon–Fri 9–6, Sat 9–1)
- `privacy.html` — third-party services list (needs to name the actual scheduling/payment tools
  once chosen)
- `services.html` — rates for all three services and the workshop series (currently
  inquire-for-rates placeholders)
- `contact.html` — the Formspree form ID: `action="https://formspree.io/f/YOUR_FORM_ID"` needs a
  real form ID from formspree.io or usebasin.com. Until replaced, the form falls back gracefully
  to opening the visitor's email client.

**Also worth flagging to the user, not yet done:**
- The email address `hello@artofliminality.com` is used throughout (structured data, `llms.txt`,
  visible contact info) — confirm this is the real address before launch.
- The site is written assuming it will live at `https://www.artofliminality.com` — canonical
  tags, sitemap, JSON-LD, and `llms.txt` all reference that domain. **Once the real Vercel/custom
  domain is confirmed, this needs a global find-and-replace across the whole site** — ask the
  user for the final domain if it isn't already set.
- No testimonials exist anywhere (deliberate — invented testimonials are an FTC problem; the
  Terms already have a testimonials disclaimer ready for when real ones exist).

---

## 6. Deployment notes

- GitHub: `github.com/ArtofLim/artofliminality`, pushed from a local clone at
  `~/Desktop/art-of-liminality-deploy` on the owner's Mac, authenticated via a **dedicated SSH
  deploy key** (`~/.ssh/artofliminality_deploy`) configured under the SSH host alias
  `github-artoflim` in `~/.ssh/config`. This was set up specifically to keep this project's
  GitHub identity (`ArtofLim`) fully separate from the owner's personal GitHub account
  (`MalsburyStreet`) — no collaborator access was granted between the two, by the owner's
  explicit preference. If Claude Code needs to push from this same machine, it should use the
  same `git@github-artoflim:ArtofLim/artofliminality.git` remote, not a plain `github.com` URL.
- Vercel: connected to that GitHub repo, framework preset "Other," no build command needed since
  this ships as static files with no compilation step, once the repo actually contains the site
  root at either the repo root or wherever `site/` is set as the output directory.

---

## 7. How to rebuild (only relevant if `src/` is present)

```
python3 src/build.py
```

Rewrites `site/` from scratch from the Python source. Page copy lives in `src/content.py`,
shared chrome (nav/header/footer/monogram/icons) in `src/shell.py`, all CSS in `src/theme.py`,
legal text in `src/legal.py`, structured data in `src/schema.py`, and image generation in
`src/make_art.py` / `src/make_images.py`. Never hand-edit files inside `site/` if `src/` exists
— they will be silently overwritten on the next rebuild.

---

## 8. Prompts for Claude Code

### Onboarding prompt (paste this first, in a fresh Claude Code session in this repo)

```
Read CLAUDE_CODE_HANDOFF.md in the repo root before doing anything else. This project was built
in a different Claude session and handed off to you. Pay particular attention to:
1. Whether this repo has a src/ folder (Python source) or only the compiled site/ HTML — that
   changes how you should make any edit.
2. The brand system section — this client has rejected off-brand work twice before (a generic
   stock-photo redesign, and two rejected logo redraws), so don't change colors, fonts, or the
   monogram without checking the reference described there first.
3. The placeholder list — don't accidentally treat a bracketed [Placeholder] as real copy.

Once you've read it, give me a one-paragraph summary of the current state of the project and
ask me what you should work on next.
```

### Fill in the remaining placeholders

```
Search the site (or src/content.py and src/legal.py if source is present) for the literal word
"Placeholder" and list every one you find with its file and surrounding context. For each one,
ask me for the real value rather than inventing one — these are business facts (hours, rates,
third-party tool names, a Formspree form ID), not copy you should guess at.
```

### Set the final domain

```
The site currently assumes it will be published at https://www.artofliminality.com — that
string appears in canonical tags, the sitemap, JSON-LD structured data, and llms.txt. Ask me for
the actual production domain, then find every occurrence of the placeholder domain across the
project and replace it. If src/ is present, do the replacement in the Python source and rebuild
rather than editing the generated HTML directly.
```

### Rebuild and verify after any change

```
After making any change, if src/build.py exists, run it to regenerate site/. Then check: does
every page's JSON-LD still parse as valid JSON? Do all internal links and anchors still resolve?
Does the sitemap still match what's actually in site/? If you have a way to run an accessibility
check (axe-core via Playwright, or similar), confirm no new color-contrast violations were
introduced, especially if you touched anything in theme.py.
```

### Add real testimonials (future, once available)

```
The user has real client testimonials with written permission to publish them. Do not write or
paraphrase testimonial content yourself — insert their words verbatim, attributed as they
approved. Add them in a way consistent with the existing card/quote components in theme.py
rather than introducing a new visual pattern. The Terms of Service already has a
results-and-testimonials disclaimer that should stay in place.
```
