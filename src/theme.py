# -*- coding: utf-8 -*-
"""Art of Liminality — brand design system.
Colors, type, and components derived directly from the brand board.
"""

CSS = r"""
/* ==========================================================================
   SELF-HOSTED WEBFONTS
   Montserrat (body + headings) and Pinyon Script (the "Liminality" wordmark,
   standing in for licensed Bickham Script Pro) are served from this site.
   No third-party font request, no external tracking, faster first paint.
   Cormorant Garamond is used only for the A / L monogram letterforms.
   ========================================================================== */
@font-face{font-family:'Montserrat';font-style:normal;font-weight:300;font-display:swap;src:url('fonts/montserrat-300-normal.woff2') format('woff2')}
@font-face{font-family:'Montserrat';font-style:normal;font-weight:400;font-display:swap;src:url('fonts/montserrat-400-normal.woff2') format('woff2')}
@font-face{font-family:'Montserrat';font-style:normal;font-weight:500;font-display:swap;src:url('fonts/montserrat-500-normal.woff2') format('woff2')}
@font-face{font-family:'Montserrat';font-style:normal;font-weight:600;font-display:swap;src:url('fonts/montserrat-600-normal.woff2') format('woff2')}
@font-face{font-family:'Montserrat';font-style:italic;font-weight:300;font-display:swap;src:url('fonts/montserrat-300-italic.woff2') format('woff2')}
@font-face{font-family:'Montserrat';font-style:italic;font-weight:400;font-display:swap;src:url('fonts/montserrat-400-italic.woff2') format('woff2')}
@font-face{font-family:'Montserrat';font-style:italic;font-weight:500;font-display:swap;src:url('fonts/montserrat-500-italic.woff2') format('woff2')}
@font-face{font-family:'Montserrat';font-style:italic;font-weight:600;font-display:swap;src:url('fonts/montserrat-600-italic.woff2') format('woff2')}
@font-face{font-family:'Pinyon Script';font-style:normal;font-weight:400;font-display:swap;src:url('fonts/pinyon-script-400.woff2') format('woff2')}
@font-face{font-family:'Cormorant Garamond';font-style:normal;font-weight:500;font-display:swap;src:url('fonts/cormorant-garamond-500.woff2') format('woff2')}

/* ==========================================================================
   ART OF LIMINALITY — Design System
   Derived from the official brand board.
   Deep Navy #2F455C | Warm Gold #C8A66A | Soft Cream #F7F6F4
   Warm Gray #A8ADB3 | Ink Navy #1A2433
   ========================================================================== */

:root{
  /* ---- Brand palette (exact brand board values) ---- */
  --navy:#2F455C;
  --gold:#C8A66A;
  --cream:#F7F6F4;
  --gray:#A8ADB3;
  --ink:#1A2433;

  /* ---- Derived tints & shades (brand-consistent) ----
     Text tokens are tuned so every one clears WCAG 2.1 AA (4.5:1) against the
     three light backgrounds below. --navy-45 and the gold-* alphas are for
     rules, icons, borders and fills only — never for type. */
  --navy-90:rgba(47,69,92,.90);
  --navy-70:rgba(47,69,92,.80);  /* muted body text  — 5.3:1 on cream */
  --navy-soft:rgba(47,69,92,.76);/* smallest type    — 4.8:1 on cream */
  --navy-45:rgba(47,69,92,.45);  /* decorative only */
  --navy-18:rgba(47,69,92,.18);
  --navy-08:rgba(47,69,92,.08);
  --gold-60:rgba(200,166,106,.60);
  --gold-30:rgba(200,166,106,.30);
  --gold-14:rgba(200,166,106,.14);
  --cream-warm:#FBFAF8;
  --cream-deep:#F1EEE9;
  --gold-deep:#B8955A;   /* gold darkened for hover/active states */

  /* ---- Where gold type lives ----
     The brand gold is a LIGHT colour, so it can only carry type on a dark
     ground. Dark sections therefore sit on --navy-deep: the brand navy nudged
     11% toward the brand ink navy, which is visually indistinguishable from
     #2F455C but lets the EXACT brand gold #C8A66A clear WCAG AA at 4.55:1.
     On cream, gold stays on rules, icons, borders, dots, dividers and focus
     rings — never on type — and headings are navy, exactly as the board sets
     type on its own light panels. */
  --navy-deep:#2D4157;
  --rule:rgba(47,69,92,.14);

  /* ---- Type ---- */
  --font-body:'Montserrat',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;
  --font-script:'Bickham Script Pro','Pinyon Script','Apple Chancery',cursive;
  --font-mark:'Cormorant Garamond','Trajan Pro',Georgia,'Times New Roman',serif;

  /* Brand board specifies Montserrat tracking 200-300 for headings/taglines */
  --track-wide:.22em;
  --track-wider:.30em;

  /* ---- Space & motion ---- */
  --shell:1180px;
  --shell-narrow:760px;
  --pad:clamp(1.25rem,5vw,3rem);
  --section:clamp(4.5rem,10vw,8.5rem);
  --ease:cubic-bezier(.22,.61,.36,1);
}

/* ---------- Reset ---------- */
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{animation-duration:.001ms!important;animation-iteration-count:1!important;transition-duration:.001ms!important}
}
body{
  margin:0;
  background:var(--cream);
  color:var(--navy);
  font-family:var(--font-body);
  font-weight:400;
  font-size:clamp(1rem,.96rem + .18vw,1.0625rem);
  line-height:1.85;
  -webkit-font-smoothing:antialiased;
  text-rendering:optimizeLegibility;
}
img,svg{max-width:100%;height:auto;display:block}
a{color:var(--navy);text-decoration-color:var(--gold-60);text-underline-offset:.28em;text-decoration-thickness:1px}
a:hover{color:var(--ink);text-decoration-color:var(--gold)}
:focus-visible{outline:2px solid var(--gold);outline-offset:3px;border-radius:2px}
::selection{background:var(--gold-30);color:var(--ink)}

/* ---------- Typography ---------- */
h1,h2,h3,h4,h5{margin:0 0 .6em;font-weight:400;line-height:1.22;color:var(--navy)}
.eyebrow{
  font-size:.6875rem;letter-spacing:var(--track-wider);text-transform:uppercase;
  font-weight:500;color:var(--navy-70);margin:0 0 1.35rem;
}
.eyebrow--navy{color:var(--navy-70)}
.display{
  font-size:clamp(1.75rem,1.1rem + 3vw,3rem);
  letter-spacing:var(--track-wide);text-transform:uppercase;font-weight:300;
}
.h2{
  font-size:clamp(1.3rem,1.05rem + 1.1vw,1.9rem);
  letter-spacing:var(--track-wide);text-transform:uppercase;font-weight:300;
}
.h3{
  font-size:clamp(1.02rem,.97rem + .3vw,1.18rem);
  letter-spacing:.14em;text-transform:uppercase;font-weight:500;
}
.h4{font-size:.9375rem;letter-spacing:.12em;text-transform:uppercase;font-weight:600}
.script{font-family:var(--font-script);text-transform:none;letter-spacing:normal;line-height:1}
.lede{
  font-size:clamp(1.06rem,1rem + .45vw,1.3rem);
  font-weight:300;line-height:1.8;color:var(--navy-90);
}
.muted{color:var(--navy-70)}
.small{font-size:.875rem;line-height:1.75}
.center{text-align:center}
.measure{max-width:66ch;margin-inline:auto}
.measure-tight{max-width:52ch;margin-inline:auto}
p{margin:0 0 1.25em}
p:last-child{margin-bottom:0}

/* ---------- Layout ---------- */
.shell{width:min(100% - (var(--pad) * 2),var(--shell));margin-inline:auto}
.shell-narrow{width:min(100% - (var(--pad) * 2),var(--shell-narrow));margin-inline:auto}
.section{padding-block:var(--section)}
.section--tight{padding-block:clamp(3rem,6vw,5rem)}
.section--cream{background:var(--cream-warm)}
.section--deep{background:var(--cream-deep)}
.section--navy{background:var(--navy-deep);color:var(--cream)}
.section--navy h1,.section--navy h2,.section--navy h3,.section--navy h4{color:var(--cream)}
.section--navy .muted{color:rgba(247,246,244,.76)}
.section--navy .lede{color:rgba(247,246,244,.90)}
.section--navy .small{color:rgba(247,246,244,.76)}
.section--navy a:not(.btn){color:var(--cream)}
/* Buttons carry their own foreground; never let the navy-section link
   colour override .btn--gold's dark ink (that pairing fails AA). */
.section--navy .btn--gold,.section--navy .btn--gold:hover{color:var(--ink)}
/* Gold type flips to the lighter gold when the ground turns navy. */
.section--navy .eyebrow,.section--navy .mantra,.section--navy .services-line,
.section--navy .quote em,.section--navy .accent{color:var(--gold)}
.grid{display:grid;gap:clamp(1.5rem,3vw,2.5rem)}
@media (min-width:720px){
  .grid-2{grid-template-columns:repeat(2,1fr)}
  .grid-3{grid-template-columns:repeat(3,1fr)}
}
@media (min-width:900px){
  .split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(2.5rem,5vw,5rem);align-items:center}
  .split--reverse > *:first-child{order:2}
}
.stack-lg > * + *{margin-top:clamp(2rem,4vw,3.25rem)}

/* ---------- Skip link ---------- */
.skip{
  position:absolute;left:-9999px;top:0;z-index:200;background:var(--navy);color:var(--cream);
  padding:.85rem 1.4rem;font-size:.75rem;letter-spacing:var(--track-wide);text-transform:uppercase;
}
.skip:focus{left:1rem;top:1rem}

/* ---------- Ornament: dragonfly divider ---------- */
.ornament{display:flex;align-items:center;justify-content:center;gap:1.1rem;margin-block:clamp(1.75rem,4vw,2.75rem)}
.ornament::before,.ornament::after{content:"";height:1px;width:min(20vw,120px);background:linear-gradient(90deg,transparent,var(--gold-60))}
.ornament::after{background:linear-gradient(270deg,transparent,var(--gold-60))}
.ornament svg{width:26px;height:26px;flex:none;opacity:.9}
.rule{height:1px;background:var(--rule);border:0;margin:0}
.rule--gold{background:linear-gradient(90deg,transparent,var(--gold-60),transparent);width:88px;margin:1.5rem auto;height:1px;border:0}

/* ---------- Header / nav ---------- */
.site-header{
  position:sticky;top:0;z-index:100;
  background:rgba(247,246,244,.90);
  backdrop-filter:saturate(140%) blur(12px);
  -webkit-backdrop-filter:saturate(140%) blur(12px);
  border-bottom:1px solid var(--rule);
}
.nav{display:flex;align-items:center;justify-content:space-between;gap:1rem;padding-block:.85rem}
.brand-lockup{display:flex;align-items:center;gap:.8rem;text-decoration:none;color:var(--navy)}
.brand-lockup:hover{color:var(--navy)}
.brand-lockup svg{width:34px;height:44px;flex:none}
.brand-lockup .l1{
  display:block;font-size:.63rem;letter-spacing:var(--track-wider);text-transform:uppercase;
  color:var(--navy-70);line-height:1.4;
}
.brand-lockup .l2{display:block;font-family:var(--font-script);font-size:1.5rem;line-height:.95;color:var(--navy)}
.nav-links{display:none;align-items:center;gap:clamp(1.1rem,2.2vw,2rem);list-style:none;margin:0;padding:0}
.nav-links a{
  font-size:.7rem;letter-spacing:var(--track-wide);text-transform:uppercase;font-weight:500;
  text-decoration:none;color:var(--navy-70);padding-block:.4rem;position:relative;transition:color .3s var(--ease);
}
.nav-links a::after{
  content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--gold);
  transform:scaleX(0);transform-origin:left;transition:transform .35s var(--ease);
}
.nav-links a:hover,.nav-links a[aria-current="page"]{color:var(--navy)}
.nav-links a:hover::after,.nav-links a[aria-current="page"]::after{transform:scaleX(1)}
.nav-toggle{
  display:inline-flex;flex-direction:column;justify-content:center;gap:5px;
  width:44px;height:44px;padding:0 10px;background:none;border:1px solid var(--rule);cursor:pointer;
}
.nav-toggle span{display:block;height:1px;background:var(--navy);transition:transform .3s var(--ease),opacity .3s var(--ease)}
.nav-toggle[aria-expanded="true"] span:nth-child(1){transform:translateY(6px) rotate(45deg)}
.nav-toggle[aria-expanded="true"] span:nth-child(2){opacity:0}
.nav-toggle[aria-expanded="true"] span:nth-child(3){transform:translateY(-6px) rotate(-45deg)}
.nav-drawer{display:none;border-top:1px solid var(--rule);background:var(--cream-warm)}
.nav-drawer.is-open{display:block}
/* Desktop breakpoint: inline links appear, hamburger and drawer are removed.
   Declared AFTER the base rules above so it wins on source order. */
@media (min-width:1000px){
  .nav-links{display:flex}
  .nav-toggle{display:none}
  .nav-drawer,.nav-drawer.is-open{display:none!important}
}
.nav-drawer ul{list-style:none;margin:0;padding:.5rem 0 1.5rem}
.nav-drawer a{
  display:block;padding:.9rem var(--pad);font-size:.75rem;letter-spacing:var(--track-wide);
  text-transform:uppercase;text-decoration:none;color:var(--navy-70);border-bottom:1px solid var(--rule);
}
.nav-drawer a[aria-current="page"]{color:var(--navy);background:var(--gold-14)}

/* ---------- Buttons ---------- */
.btn{
  display:inline-flex;align-items:center;justify-content:center;gap:.6rem;
  padding:1.05rem 2.1rem;border:1px solid var(--navy);background:var(--navy);color:var(--cream);
  font-family:var(--font-body);font-size:.7rem;font-weight:500;letter-spacing:var(--track-wide);
  text-transform:uppercase;text-decoration:none;cursor:pointer;
  transition:background .35s var(--ease),color .35s var(--ease),border-color .35s var(--ease),transform .35s var(--ease);
}
.btn:hover{background:var(--ink);border-color:var(--ink);color:var(--cream);transform:translateY(-1px)}
.btn--ghost{background:transparent;color:var(--navy);border-color:var(--navy-45)}
.btn--ghost:hover{background:var(--navy);color:var(--cream);border-color:var(--navy)}
.btn--gold{background:var(--gold);border-color:var(--gold);color:var(--ink)}
.btn--gold:hover{background:var(--gold-deep);border-color:var(--gold-deep);color:var(--ink)}
.btn--light{background:transparent;color:var(--cream);border-color:rgba(247,246,244,.45)}
.btn--light:hover{background:var(--cream);color:var(--navy);border-color:var(--cream)}
.btn-row{display:flex;flex-wrap:wrap;gap:.9rem}
.btn-row--center{justify-content:center}

/* ---------- Hero ---------- */
.hero{position:relative;overflow:hidden;background:var(--cream);isolation:isolate}
.hero-art{position:absolute;inset:0;z-index:-1;pointer-events:none}
.hero-art img{width:100%;height:100%;object-fit:cover;object-position:center 62%}
/* Cream scrim: the photograph is atmosphere, the wordmark is the subject. Strong
   at the top where the type sits, clearing toward the ridgeline at the bottom. */
.hero-art::after{
  content:"";position:absolute;inset:0;
  background:linear-gradient(180deg,
    rgba(247,246,244,.93) 0%,
    rgba(247,246,244,.82) 36%,
    rgba(247,246,244,.50) 66%,
    rgba(247,246,244,.12) 100%);
}
.hero-inner{padding-block:clamp(5.5rem,14vw,10.5rem);text-align:center;position:relative}
.wordmark{margin:0 0 1.6rem}
.wordmark .top{
  display:block;font-size:clamp(.95rem,.8rem + .7vw,1.45rem);letter-spacing:var(--track-wider);
  text-transform:uppercase;font-weight:300;color:var(--navy);
}
.wordmark .script{
  display:block;font-size:clamp(3.4rem,2rem + 9vw,7.5rem);color:var(--navy);margin-top:-.06em;
}
.tagline{
  font-size:clamp(.72rem,.68rem + .25vw,.86rem);letter-spacing:var(--track-wider);
  text-transform:uppercase;color:var(--navy-70);margin:0;
}
.tagline + .tagline{margin-top:.7rem}
.services-line{
  font-size:clamp(.66rem,.63rem + .2vw,.78rem);letter-spacing:.2em;text-transform:uppercase;
  color:var(--navy-70);font-weight:500;
}
.mantra{
  font-family:var(--font-script);color:var(--navy);
  font-size:clamp(1.6rem,1.1rem + 2.2vw,2.9rem);line-height:1.35;
}
/* The board's stacked A / dragonfly / L, shown at display scale and given the
   deboss the brand board calls for: a dark bevel below, a faint cream catch
   above, on the navy ground of the business-card back. */
.mark-lg{display:flex;justify-content:center;margin-bottom:clamp(1.75rem,3.5vw,2.75rem)}
.mark-lg svg{
  width:clamp(96px,11vw,138px);height:auto;color:var(--gold);
  filter:drop-shadow(0 1.5px 0 rgba(26,36,51,.9)) drop-shadow(0 -1px 0 rgba(247,246,244,.12));
}
/* Brand essence, set as the board sets it: navy ground, generous measure,
   light weight, the gold script mantra beneath a foil rule. */
.essence{
  font-size:clamp(1.02rem,.95rem + .5vw,1.32rem);font-weight:300;line-height:1.85;
  color:var(--cream);max-width:60ch;margin-inline:auto;
}

/* ---------- Page header (interior pages) ---------- */
.page-head{background:var(--cream-warm);border-bottom:1px solid var(--rule);text-align:center;padding-block:clamp(3.25rem,8vw,5.5rem)}
.breadcrumb{font-size:.65rem;letter-spacing:.16em;text-transform:uppercase;color:var(--navy-soft);margin:0 0 1.5rem}
.breadcrumb a{text-decoration:none;color:var(--navy-soft)}
.breadcrumb a:hover{color:var(--gold)}
.breadcrumb span{margin-inline:.5rem}

/* ---------- Cards ---------- */
.card{
  background:var(--cream-warm);border:1px solid var(--rule);padding:clamp(1.75rem,3.2vw,2.6rem);
  display:flex;flex-direction:column;gap:.9rem;position:relative;
  transition:border-color .4s var(--ease),transform .4s var(--ease),box-shadow .4s var(--ease);
}
.card:hover{border-color:var(--gold-60);transform:translateY(-3px);box-shadow:0 18px 40px -28px rgba(26,36,51,.45)}
.card .icon{width:52px;height:52px;color:var(--gold)}
.ticks strong,.pillars strong{font-weight:500;color:var(--navy)}
.section--navy .ticks li{color:rgba(247,246,244,.80)}
.section--navy .ticks strong{color:var(--cream)}
.section--navy .quote{color:rgba(247,246,244,.88)}
.section--navy .ticks li::before,.section--navy .ticks svg{color:var(--gold)}
.card .h3{margin:0}
.card p{margin:0;font-size:.94rem;line-height:1.8;color:var(--navy-70)}
.card .card-link{
  margin-top:auto;padding-top:.6rem;font-size:.68rem;letter-spacing:var(--track-wide);text-transform:uppercase;
  font-weight:500;text-decoration:none;color:var(--navy);
}
.card .card-link:hover{color:var(--gold)}
.card--plain{background:transparent;border:0;padding:0}
.card--plain:hover{transform:none;box-shadow:none}

/* Numbered steps */
.steps{counter-reset:step;display:grid;gap:clamp(1.5rem,3vw,2.25rem)}
@media (min-width:760px){.steps{grid-template-columns:repeat(2,1fr)}}
.step{position:relative;padding-left:4rem}
.step::before{
  counter-increment:step;content:"0" counter(step);
  position:absolute;left:0;top:.1rem;font-size:.8rem;letter-spacing:.12em;color:var(--navy-70);
  border:1px solid var(--gold-30);width:2.85rem;height:2.85rem;display:grid;place-items:center;border-radius:50%;
}
.step h3{margin-bottom:.4rem}
.step p{margin:0;font-size:.94rem;color:var(--navy-70)}

/* Pillars (Transition • Healing • Integration • Presence • Becoming) */
.pillars{display:flex;flex-wrap:wrap;justify-content:center;gap:.75rem 0;list-style:none;margin:0;padding:0}
.pillars li{
  font-size:clamp(.62rem,.6rem + .18vw,.74rem);letter-spacing:var(--track-wider);text-transform:uppercase;
  color:var(--navy-70);padding-inline:clamp(.8rem,2.2vw,1.6rem);position:relative;
}
.pillars li + li::before{content:"";position:absolute;left:0;top:50%;width:4px;height:4px;background:var(--gold);border-radius:50%;transform:translateY(-50%)}

/* Feature list with gold ticks */
.ticks{list-style:none;margin:0;padding:0;display:grid;gap:.85rem}
.ticks li{position:relative;padding-left:1.9rem;font-size:.95rem;color:var(--navy-70);line-height:1.75}
.ticks li::before{
  content:"";position:absolute;left:0;top:.62em;width:9px;height:9px;border-left:1px solid var(--gold);
  border-bottom:1px solid var(--gold);transform:rotate(-45deg);
}

/* Specialty tag chips (credentials, populations served) */
.tags{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:.6rem}
.tags li{
  font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;font-weight:500;
  color:var(--navy-70);border:1px solid var(--gold-30);border-radius:999px;
  padding:.45rem 1rem;line-height:1;
}
.section--navy .tags li{color:rgba(247,246,244,.85);border-color:rgba(200,166,106,.45)}

/* Pull quote */
.quote{
  border-left:1px solid var(--gold);padding:.4rem 0 .4rem clamp(1.4rem,3vw,2.4rem);
  font-weight:300;font-size:clamp(1.05rem,1rem + .5vw,1.32rem);line-height:1.75;color:var(--navy);
}
.quote em{font-style:italic;color:var(--navy)}

/* Philosophy emphasis block */
.philosophy p{font-weight:300;font-size:clamp(1.08rem,1rem + .55vw,1.38rem);line-height:1.75;margin-bottom:1rem}
.philosophy .accent{color:var(--navy);font-family:var(--font-script);font-size:clamp(1.8rem,1.2rem + 2vw,2.6rem);line-height:1.2;display:block;margin:1.5rem 0}

/* Image placeholder — replace with real photography */
/* ---------- Photography ----------
   A hairline gold frame offset from the image echoes the gold foil rules on the
   brand board. Swap the <img> src for real photography; nothing else changes. */
.figure{position:relative;margin:0}
.figure img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}
.figure--wide img{aspect-ratio:16/10}
.figure--square img{aspect-ratio:1/1}
.figure::after{
  content:"";position:absolute;inset:0;pointer-events:none;
  box-shadow:inset 0 0 0 1px rgba(247,246,244,.30);
}
.figure--framed::before{
  content:"";position:absolute;inset:14px -14px -14px 14px;border:1px solid var(--gold-60);
  z-index:-1;
}
.figure figcaption{
  margin-top:.9rem;font-size:.62rem;letter-spacing:var(--track-wider);
  text-transform:uppercase;color:var(--navy-70);
}
.section--navy .figure figcaption{color:var(--gold)}

/* ---------- FAQ / accordion ---------- */
.faq{border-top:1px solid var(--rule)}
.faq details{border-bottom:1px solid var(--rule)}
.faq summary{
  cursor:pointer;list-style:none;padding:1.6rem 3rem 1.6rem 0;position:relative;
  font-size:clamp(.95rem,.92rem + .2vw,1.06rem);font-weight:500;color:var(--navy);line-height:1.6;
}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{
  content:"";position:absolute;right:.5rem;top:2.1rem;width:11px;height:11px;
  border-right:1px solid var(--gold);border-bottom:1px solid var(--gold);
  transform:rotate(45deg);transition:transform .35s var(--ease);
}
.faq details[open] summary::after{transform:rotate(-135deg)}
.faq summary:hover{color:var(--gold)}
.faq .answer{padding:0 3rem 1.9rem 0;color:var(--navy-70);font-size:.96rem}
.faq .answer p:last-child{margin-bottom:0}

/* ---------- Forms ---------- */
.form{display:grid;gap:1.4rem}
.field{display:grid;gap:.55rem}
.field label{
  font-size:.66rem;letter-spacing:var(--track-wide);text-transform:uppercase;font-weight:500;color:var(--navy-70);
}
.field .req{color:var(--navy-70)}
.field input,.field select,.field textarea{
  font-family:var(--font-body);font-size:.95rem;color:var(--navy);background:var(--cream-warm);
  border:1px solid var(--rule);padding:.95rem 1.05rem;width:100%;border-radius:0;
  transition:border-color .3s var(--ease),background .3s var(--ease);
}
.field input:focus,.field select:focus,.field textarea:focus{border-color:var(--gold);background:#fff;outline:none}
.field textarea{min-height:170px;resize:vertical}
.field .hint{font-size:.78rem;color:var(--navy-soft);line-height:1.6}
.checkline{display:flex;gap:.8rem;align-items:flex-start;font-size:.85rem;color:var(--navy-70);line-height:1.7}
.checkline input{width:1.05rem;height:1.05rem;margin-top:.35rem;flex:none;accent-color:var(--navy)}
@media (min-width:680px){.form-2{display:grid;grid-template-columns:1fr 1fr;gap:1.4rem}}
.form-note{font-size:.78rem;color:var(--navy-soft);line-height:1.7}

/* ---------- Contact details ---------- */
.contact-list{list-style:none;margin:0;padding:0;display:grid;gap:1.6rem}
.contact-list .h4{margin:0 0 .35rem}
.contact-list a{text-decoration:none;font-size:1.02rem}
.contact-list a:hover{color:var(--gold)}
.contact-list address{font-style:normal;font-size:1.02rem;line-height:1.7}

/* ---------- Legal documents ---------- */
.legal{font-size:.97rem;line-height:1.9}
.legal h2{
  font-size:clamp(1.02rem,.98rem + .3vw,1.16rem);letter-spacing:.14em;text-transform:uppercase;font-weight:500;
  margin-top:3rem;padding-top:1.6rem;border-top:1px solid var(--rule);
}
.legal h2:first-of-type{margin-top:2rem}
.legal h3{font-size:.9rem;letter-spacing:.08em;font-weight:600;text-transform:none;margin-top:1.9rem}
.legal ul,.legal ol{padding-left:1.3rem;margin:0 0 1.25em}
.legal li{margin-bottom:.6rem;color:var(--navy-90)}
.legal p{color:var(--navy-90)}
.legal .toc{background:var(--cream-warm);border:1px solid var(--rule);padding:1.75rem 2rem;margin-bottom:2.5rem}
.legal .toc ol{columns:2;column-gap:2.5rem;margin:0;padding-left:1.2rem}
@media (max-width:640px){.legal .toc ol{columns:1}}
.legal .toc li{font-size:.86rem;margin-bottom:.5rem}
.legal .toc a{text-decoration:none}
.legal .toc a:hover{color:var(--gold)}
.callout{
  background:var(--gold-14);border-left:2px solid var(--gold);padding:1.4rem 1.6rem;margin:1.75rem 0;
  font-size:.93rem;line-height:1.8;
}
.callout strong{color:var(--ink)}
.meta-dates{font-size:.78rem;letter-spacing:.1em;text-transform:uppercase;color:var(--navy-soft)}

/* ---------- Footer ---------- */
.site-footer{background:var(--navy-deep);color:rgba(247,246,244,.78);padding-block:clamp(3.5rem,7vw,5rem) 2rem}
.site-footer a{color:rgba(247,246,244,.78);text-decoration:none}
.site-footer a:hover{color:var(--gold)}
.footer-grid{display:grid;gap:2.75rem}
@media (min-width:820px){.footer-grid{grid-template-columns:1.4fr 1fr 1fr;gap:3.5rem}}
.footer-mark{display:flex;align-items:flex-start;gap:1rem;margin-bottom:1.4rem}
.footer-mark svg{width:42px;height:54px;flex:none;color:var(--cream)}
.footer-mark .l1{display:block;font-size:.62rem;letter-spacing:var(--track-wider);text-transform:uppercase;color:rgba(247,246,244,.7)}
.footer-mark .l2{display:block;font-family:var(--font-script);font-size:1.85rem;line-height:1;color:var(--cream)}
.footer-h{font-size:.66rem;letter-spacing:var(--track-wider);text-transform:uppercase;color:var(--gold);margin:0 0 1.2rem}
.footer-list{list-style:none;margin:0;padding:0;display:grid;gap:.75rem;font-size:.88rem}
.footer-bottom{
  margin-top:3.25rem;padding-top:1.75rem;border-top:1px solid rgba(247,246,244,.16);
  display:flex;flex-wrap:wrap;gap:1rem 1.75rem;justify-content:space-between;align-items:center;
  font-size:.74rem;color:rgba(247,246,244,.72);
}
.footer-bottom nav{display:flex;flex-wrap:wrap;gap:1.5rem}
.footer-disclaimer{font-size:.76rem;line-height:1.8;color:rgba(247,246,244,.72);margin-top:1.5rem;max-width:62ch}

/* ---------- Reveal on scroll ---------- */
.reveal{opacity:0;transform:translateY(18px);transition:opacity .9s var(--ease),transform .9s var(--ease)}
.reveal.is-in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.reveal{opacity:1;transform:none}}

/* ---------- Print ---------- */
@media print{
  .site-header,.site-footer,.btn-row,.nav-toggle,.hero-art{display:none!important}
  body{background:#fff;color:#000;font-size:11pt}
  .section{padding-block:1rem}
}
"""
