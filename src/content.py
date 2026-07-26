# -*- coding: utf-8 -*-
"""Page bodies — brand-voice copy for Art of Liminality."""

from shell import BIZ, DRAGONFLY, ICONS, ornament, breadcrumb

# ---------------------------------------------------------------- FAQ source
# Single source of truth: rendered on faq.html, emitted as FAQPage JSON-LD,
# and summarised in llms.txt for AI answer engines.
FAQ = [
    (
        "What is trauma-informed yoga?",
        "Trauma-informed yoga is a way of teaching movement that assumes the nervous system, "
        "not just the muscles, is in the room. Practically, it means invitational language rather "
        "than commands, predictable structure so nothing arrives as a surprise, real choice at "
        "every step, verbal and visual guidance without physical touch, and "
        "an emphasis on noticing what you feel rather than achieving a shape. The goal is not a "
        "harder pose. The goal is an experience of safety in your own body.",
    ),
    (
        "Do I need to have experienced trauma to work with you?",
        "No. Trauma-informed simply describes how the practice is held, not who it is for. Many "
        "clients come because they are stressed, grieving, in transition, burned out, or "
        "disconnected from their body, without naming anything as trauma. The same principles of "
        "safety, choice, and pacing serve everyone.",
    ),
    (
        "Do I need yoga experience or to be flexible?",
        "Neither. Sessions are built around your body as it is today. Everything can be done from "
        "a chair, from the floor, standing, or in stillness. Flexibility is not a prerequisite and "
        "is not the point.",
    ),
    (
        "Is this therapy?",
        "No. Art of Liminality offers yoga instruction, somatic wellness education, and integrative "
        "coaching. These are educational and supportive services, not psychotherapy, mental health "
        "treatment, or medical care, and they do not diagnose or treat any condition. Many clients "
        "work with Art of Liminality alongside a licensed therapist or physician, and that "
        "collaboration is welcomed.",
    ),
    (
        "What is the difference between somatic wellness and yoga?",
        "Yoga sessions follow a movement arc with recognizable postures and breath. Somatic "
        "wellness sessions are slower and more exploratory, often built around a single sensation, "
        "a small movement, or the question of what your body is asking for right now. Yoga is often "
        "the doorway; somatic work is often what happens once you are through it.",
    ),
    (
        "What happens in a first session?",
        "The first meeting is a conversation before it is a practice. We talk about what brought "
        "you here, what you would like to feel more of, anything that helps or hinders your sense "
        "of safety, and any physical considerations. Then, if it feels right, we move gently and "
        "briefly. You are never required to share more than you want to share.",
    ),
    (
        "Is physical touch part of a session?",
        "No. Sessions are guided verbally and visually; physical touch is not part of the service.",
    ),
    (
        "Can I keep my eyes open?",
        "Always. Eyes open, soft gaze, or eyes closed are all equally welcome, and you can change "
        "your mind mid-practice. The same is true of lying down, sitting up, facing the door, or "
        "stepping out of the room.",
    ),
    (
        "Do you offer sessions online?",
        "Yes. Private sessions and coaching can be held online for clients located in Colorado and "
        "beyond. In-person sessions are offered in Colorado Springs.",
    ),
    (
        "How long is a session, and how often should I come?",
        "Private sessions typically run 60 to 75 minutes; coaching conversations typically run 50 "
        "to 60 minutes. Many clients begin weekly or every other week for the first several weeks, "
        "then revisit the rhythm. Frequency is decided together rather than prescribed.",
    ),
    (
        "What do I need to bring or wear?",
        "Comfortable clothing you can move and breathe in, and water. Mats, blankets, bolsters, and "
        "blocks are provided; you are welcome to bring your own if familiar objects help you settle.",
    ),
    (
        "What is your cancellation policy?",
        "Please provide at least 24 hours notice to reschedule or cancel a session. Sessions "
        "cancelled with less than 24 hours notice may be charged in full. Life happens, and "
        "genuine emergencies are handled with grace on a case-by-case basis.",
    ),
    (
        "Do you take insurance?",
        "Services are private pay. Art of Liminality is not a licensed medical or mental health "
        "provider and does not bill insurance. A receipt can be provided on request, though "
        "reimbursement is not typical for these services.",
    ),
    (
        "What does 'liminality' mean?",
        "Liminality is the threshold state, the in-between: no longer who you were, not yet who you "
        "are becoming. It is the space after a loss, a diagnosis, a departure, or a decision, before "
        "the next shape of your life has arrived. Most of us are taught to rush through it. This "
        "practice treats it as sacred ground and as the place where becoming actually happens.",
    ),
    (
        "Where are you located?",
        "Art of Liminality is based at 525 N. Cascade Avenue, Colorado Springs, Colorado 80903, "
        "serving Colorado Springs, Manitou Springs, Monument, Falcon, and the greater El Paso "
        "County area, with online sessions available.",
    ),
]


def _svc_card(icon, title, blurb, anchor):
    return f"""<article class="card reveal">
<span class="icon" aria-hidden="true">{ICONS[icon]}</span>
<h3 class="h3">{title}</h3>
<p>{blurb}</p>
<a class="card-link" href="services.html#{anchor}">Learn more &rarr;</a>
</article>"""


# ==================================================================== HOME
def home():
    return f"""<main id="main">

<section class="hero">
<div class="hero-art"><img src="assets/images/hero.jpg" alt="" width="2000" height="1250" fetchpriority="high" decoding="async"></div>
<div class="shell hero-inner">
<h1 class="wordmark">
<img src="assets/images/brand-wordmark-transparent.png" alt="Art of Liminality — Honoring the Space Between — Trauma Informed Yoga" width="499" height="280">
</h1>
<hr class="rule--gold">
<p class="tagline">{BIZ['tagline']}</p>
<p class="tagline services-line" style="margin-top:1.6rem">{BIZ['services_line']}</p>
<div class="btn-row btn-row--center" style="margin-top:2.75rem">
<a class="btn" href="contact.html#inquire">Begin a Conversation</a>
<a class="btn btn--ghost" href="approach.html">The Approach</a>
</div>
</div>
</section>

<section class="section section--navy section--essence">
<div class="shell-narrow center">
<div class="mark-lg"><img src="assets/images/essence-monogram.png" alt="Art of Liminality monogram" width="393" height="496"></div>
<p class="eyebrow">Brand Essence</p>
<p class="essence">A trauma-informed yoga practice that honors the in-between&mdash;where transition
becomes an invitation to heal, and healing becomes the practice of becoming. We hold space for
movement, stillness, and self-discovery with compassion, presence, and intention.</p>
<hr class="rule--gold" style="margin-top:2.5rem">
<p class="mantra" style="margin-top:2.25rem">{BIZ['mantra']}</p>
</div>
</section>

<section class="section">
<div class="shell-narrow center philosophy reveal">
<p class="eyebrow">The Philosophy</p>
<p>We believe each person carries an innate capacity for healing. Sometimes life, trauma, or
transition can leave us feeling disconnected from ourselves. Through mindful movement,
compassionate presence, and nervous system awareness, we create space to reconnect with what has
always been within you.</p>
<p>Healing doesn't come from someone else&mdash;it begins within you. Our role isn't to fix or
change you, but to walk alongside you as you rediscover the wisdom, resilience, and wholeness that
have always been yours. In honoring the space between where you've been and who you're becoming,
we believe transformation unfolds one breath, one moment, and one compassionate step at a time.</p>
</div>
{ornament()}
<div class="shell">
<ul class="pillars reveal">
<li>Transition</li><li>Healing</li><li>Integration</li><li>Presence</li><li>Becoming</li>
</ul>
</div>
</section>

<section class="section section--cream" id="services">
<div class="shell">
<div class="center measure" style="margin-bottom:clamp(2.5rem,5vw,3.5rem)">
<p class="eyebrow">How the Work Happens</p>
<h2 class="h2">Three Doorways, One Practice</h2>
<p class="lede muted" style="margin-top:1.25rem">Movement, sensation, and language are different
entrances to the same room. We begin wherever your body and your life are asking to begin.</p>
</div>
<div class="grid grid-3">
{_svc_card('trauma','Trauma-Informed Yoga','Movement held with choice, predictability, and invitational language &mdash; so the nervous system has room to settle rather than brace. Guidance is verbal and visual. No pose you did not choose.','trauma-informed-yoga')}
{_svc_card('somatic','Somatic Wellness','Breath, subtle movement, and interoceptive awareness that build genuine capacity for regulation &mdash; learning the language of your own body rather than overriding it.','somatic-wellness')}
{_svc_card('grounded','Integrative Coaching','Conversation that holds both the felt sense and the practical: values, direction, and the next honest step through a season of transition.','integrative-coaching')}
</div>
<div class="btn-row btn-row--center" style="margin-top:clamp(2.5rem,5vw,3.5rem)">
<a class="btn btn--ghost" href="services.html">Explore All Services</a>
</div>
</div>
</section>

<section class="section section--navy">
<div class="shell split">
<div class="reveal">
<p class="eyebrow">What It Means</p>
<h2 class="h2">Trauma-Informed Is Not a Style of Yoga</h2>
<p class="muted" style="margin-top:1.25rem">It is a mutual agreement about how a space is held.
The postures may look familiar. The space around the postures is unique &mdash; the language, the
pacing, the permission, and the focus of creating safety through agency.</p>
<p class="muted" style="margin-top:1.25rem">Some of our lived experiences have taken away our
ability to choose. Those adverse experiences not only affect our mind but can also be stored in
the body. Our work together is to increase awareness of the body in a safe way, reconnect with our
body and our surroundings, and use yoga to encourage self trust. <em>It is something your nervous
system decides.</em> My work is to make that decision possible.</p>
</div>
<div class="reveal">
<ul class="ticks">
<li><strong>Choice at every step.</strong> Invitations, not instructions. Space to explore and find what is right for you. You can take any posture, sit out, or just visualize. All choices are welcome and respected. Each practice is individually designed and can be modified in real time.</li>
<li><strong>Predictability.</strong> We collaborate to create each session. You know what is coming, how long we will stay, and what comes next.</li>
<li><strong>Interoception over performance.</strong> We are curious about what you notice, not about how the shape looks.</li>
<li><strong>Titration and pacing.</strong> Small doses, room to return. We work at the edge of capacity, never past it.</li>
<li><strong>Clear scope.</strong> This is not therapy, and I will always say so &mdash; and gladly work alongside your care team.</li>
</ul>
</div>
</div>
</section>

<section class="section section--deep">
<div class="shell">
<div class="center measure" style="margin-bottom:clamp(2.5rem,5vw,3.5rem)">
<p class="eyebrow">What to Expect</p>
<h2 class="h2">The Shape of Working Together</h2>
</div>
<div class="steps">
<div class="step reveal"><h3 class="h3">A Conversation First</h3>
<p>We begin with a no-pressure conversation about what brought you here and what you would like to
feel more of. You share only what you want to share.</p></div>
<div class="step reveal"><h3 class="h3">A Practice Built Around You</h3>
<p>Together we shape a first session &mdash; the format, the pace, the doorway. Chair, floor,
standing, or stillness. Nothing is assumed.</p></div>
<div class="step reveal"><h3 class="h3">Building Capacity</h3>
<p>Over subsequent sessions we widen the window: more choice, more sensation tolerated with ease,
more trust that your body is a place you can live.</p></div>
<div class="step reveal"><h3 class="h3">Integration</h3>
<p>The practice moves off the mat &mdash; into how you rest, decide, relate, and move through the
rest of your life. That is where becoming shows up.</p></div>
</div>
</div>
</section>

<section class="section">
<div class="shell-narrow center reveal">
<p class="eyebrow">Who This Is For</p>
<h2 class="h2">If You Are in the In-Between</h2>
<p class="lede muted" style="margin-top:1.5rem">You may be healing from complex trauma, sexual
assault, medical trauma, or the invisible weight of chronic stress. You may be a veteran,
active-duty service member, healthcare professional, first responder, caregiver, or someone
navigating a season of profound personal change.</p>
<p class="lede muted">Or perhaps you simply know that something no longer feels aligned&mdash;that
you've spent so much energy surviving, adapting, or caring for others that you've become
disconnected from yourself.</p>
<p class="lede muted">Whatever your story, you are welcome here.</p>
<p class="lede muted">Together, we'll create a space to slow down, reconnect with your body and
your inner wisdom, and move gently toward the person you are becoming.</p>
<p class="lede muted">While many of those we serve are healthcare professionals, first responders,
veterans, active-duty military members, and survivors of complex trauma, our work is open to
anyone seeking a trauma-informed, somatic approach to healing, growth, and self-discovery.</p>
{ornament()}
</div>
</section>

<section class="section section--navy">
<div class="shell-narrow center">
<p class="mantra">{BIZ['mantra']}</p>
<hr class="rule--gold" style="margin-top:2.25rem">
<p class="muted" style="margin-top:1.75rem;max-width:52ch;margin-inline:auto">Private sessions,
small groups, and integrative coaching in Colorado Springs and online.</p>
<div class="btn-row btn-row--center" style="margin-top:2.25rem">
<a class="btn btn--gold" href="contact.html#inquire">Begin a Conversation</a>
<a class="btn btn--light" href="faq.html">Read Common Questions</a>
</div>
</div>
</section>

</main>"""


# =================================================================== ABOUT
def about():
    return f"""<main id="main">

<section class="page-head">
<div class="shell">
{breadcrumb('About')}
<h1 class="display">About</h1>
<hr class="rule--gold">
<p class="lede muted measure-tight" style="margin-top:1.25rem">Aleecia Mata, {BIZ['credential']}
&mdash; {BIZ['role']} and founder of Art of Liminality.</p>
</div>
</section>

<section class="section">
<div class="shell split">
<div class="reveal">
<figure class="figure"><img src="assets/images/aleecia-portrait.jpg" alt="Portrait of Aleecia Mata, certified trauma-informed yoga instructor and peer support coach" loading="lazy" decoding="async"></figure>
</div>
<div class="reveal">
<p class="eyebrow">The Teacher</p>
<h2 class="h2">Aleecia Mata</h2>
<p class="eyebrow" style="margin-top:.5rem;margin-bottom:0">Certified Trauma-Informed Yoga Instructor &middot; Peer Support Coach</p>
<p style="margin-top:1.25rem">Aleecia Mata is a certified trauma-informed yoga instructor with over a
decade of experience in healthcare. Her teaching approach emphasizes personal agency, allowing clients
to feel empowered and make choices in their practice. Aleecia integrates trust, collaboration,
inclusivity, and empowerment to create a supportive space for healing.</p>
<p>Specializing in trauma recovery, she helps individuals address the physical, emotional, social, and
mental effects of trauma through mindful posture, breathwork, and self-regulation strategies. Her
classes align with the Four Pillars of Trauma Recovery: psychological strength, physical well-being,
connectedness, and a sense of purpose.</p>
<p>Aleecia holds a 200-hour Yoga Teacher Training certification, a specialized certification in
Trauma-Informed Yoga, and integrates somatic EMDR training into her practice. She is a certified Peer
Support Coach and is trained in Culturally Competent Practice with Military and Veteran Clients.</p>
<ul class="ticks" style="margin-top:1.75rem">
<li>200-Hour Yoga Teacher Training (RYT-200) &mdash; Yoga Alliance</li>
<li>Certified Trauma-Informed Yoga Instructor</li>
<li>Somatic EMDR-Informed Practice</li>
<li>Certified Peer Support Coach</li>
<li>Culturally Competent Practice with Military and Veteran Clients</li>
</ul>
<ul class="tags" style="margin-top:1.75rem">
<li>Trauma-Informed Yoga</li>
<li>Somatic EMDR</li>
<li>Peer Support Coaching</li>
<li>Breathwork &amp; Self-Regulation</li>
<li>Military &amp; Veteran Care</li>
</ul>
</div>
</div>
</section>

<section class="section section--navy">
<div class="shell-narrow center reveal">
<p class="eyebrow">The Name</p>
<h2 class="h2">Why Liminality</h2>
<p class="lede muted" style="margin-top:1.5rem">Liminality is the threshold &mdash; the doorway
between what was and what will be. Anthropologists use the word for the middle stage of a rite of
passage: the disorienting, unstructured, deeply alive interval when the old identity has been set
down and the new one has not yet been picked up.</p>
<p class="muted">Our culture treats that interval as a problem to be solved quickly. This practice
treats it as the place where everything real happens.</p>
{ornament()}
<p class="mantra">{BIZ['mantra']}</p>
</div>
</section>

<section class="section">
<div class="shell">
<div class="center measure" style="margin-bottom:clamp(2.5rem,5vw,3.5rem)">
<p class="eyebrow">What Guides the Work</p>
<h2 class="h2">Brand Values</h2>
</div>
<div class="grid grid-3">
<div class="card card--plain reveal"><h3 class="h3">Honoring the In-Between</h3>
<p>The threshold is not a delay before real life. It is real life, and it deserves to be witnessed
rather than rushed.</p></div>
<div class="card card--plain reveal"><h3 class="h3">Trauma-Informed Care</h3>
<p>Safety, choice, collaboration, trustworthiness, and empowerment are not add-ons. They are the
architecture of every session.</p></div>
<div class="card card--plain reveal"><h3 class="h3">Somatic Awareness</h3>
<p>The body keeps its own record and speaks its own language. Learning to listen changes what is
possible.</p></div>
<div class="card card--plain reveal"><h3 class="h3">Compassion &amp; Safety</h3>
<p>Nothing meaningful happens in a body that is bracing. Kindness is not softness &mdash; it is
the precondition.</p></div>
<div class="card card--plain reveal"><h3 class="h3">Growth Through Transition</h3>
<p>Change is not the interruption of the story. It is where the story turns.</p></div>
<div class="card card--plain reveal"><h3 class="h3">Integration &amp; Wholeness</h3>
<p>The work is not complete on the mat. It completes itself in how you live once you step off it.</p></div>
</div>
</div>
</section>

<section class="section section--navy">
<div class="shell-narrow center">
<h2 class="h2">Let's See If This Is a Fit</h2>
<p class="muted" style="margin-top:1.25rem;max-width:52ch;margin-inline:auto">The first conversation
costs nothing and commits you to nothing. It is simply a chance to be heard and to ask questions.</p>
<div class="btn-row btn-row--center" style="margin-top:2rem">
<a class="btn btn--gold" href="contact.html#inquire">Begin a Conversation</a>
</div>
</div>
</section>

</main>"""


# ================================================================ SERVICES
def services():
    return f"""<main id="main">

<section class="page-head">
<div class="shell">
{breadcrumb('Services')}
<h1 class="display">Services</h1>
<hr class="rule--gold">
<p class="lede muted measure-tight" style="margin-top:1.25rem">Trauma-informed yoga, somatic
wellness, and integrative coaching in Colorado Springs &mdash; offered privately, in small groups,
and online.</p>
</div>
</section>

<section class="section" id="trauma-informed-yoga">
<div class="shell split">
<div class="reveal">
<p class="eyebrow">Service One</p>
<h2 class="h2">Trauma-Informed Yoga</h2>
<p class="lede muted" style="margin-top:1.25rem">A movement practice designed around your nervous
system rather than around a sequence.</p>
<p>Sessions use invitational language, predictable structure, and genuine choice throughout.
Guidance is verbal and visual; physical touch is not part of the service. There is no expectation that you close your
eyes, lie down, or hold anything longer than feels right. We are not chasing a shape &mdash; we are
building the experience of being at home in your body.</p>
<p>Work can happen on a mat, in a chair, standing, or entirely in stillness. Props are provided and
encouraged. Modifications are the practice, not a lesser version of it.</p>
<ul class="ticks" style="margin-top:1.5rem">
<li>Private one-to-one sessions, in person or online</li>
<li>Small trauma-informed groups (capped intentionally small)</li>
<li>Gentle, restorative, and chair-based formats</li>
<li>Sessions coordinated with your therapist or care team, with your consent</li>
</ul>
<p class="small muted" style="margin-top:1.5rem"><em>Session length: 60&ndash;75 minutes.
[Placeholder &mdash; add your rates or leave as inquire-for-rates.]</em></p>
</div>
<div class="reveal"><figure class="figure"><img src="assets/images/presence.jpg" alt="Five smooth river stones balanced in a quiet stack" loading="lazy" decoding="async"></figure></div>
</div>
</section>

<section class="section section--cream" id="somatic-wellness">
<div class="shell split split--reverse">
<div class="reveal">
<p class="eyebrow">Service Two</p>
<h2 class="h2">Somatic Wellness</h2>
<p class="lede muted" style="margin-top:1.25rem">Learning the language your body has been speaking
all along.</p>
<p>Somatic sessions are slower and more exploratory than a yoga class. We may spend the whole hour
with one sensation, one small movement, or one question: what is happening in you right now, and
what does it want?</p>
<p>The work draws on breath, orienting, gentle movement, grounding, and interoceptive awareness to
build real capacity for regulation &mdash; the ability to move into activation and back out again
without getting stuck at either end. This is not relaxation for its own sake. It is range.</p>
<ul class="ticks" style="margin-top:1.5rem">
<li>Nervous system education in plain, non-clinical language</li>
<li>Breath and orienting practices for daily regulation</li>
<li>Titrated exploration of sensation, with clear exits at every point</li>
<li>Practices small enough to actually use on an ordinary Tuesday</li>
</ul>
<p class="small muted" style="margin-top:1.5rem"><em>Session length: 60 minutes.
[Placeholder &mdash; add your rates.]</em></p>
</div>
<div class="reveal"><figure class="figure"><img src="assets/images/integration.jpg" alt="Still water meeting the sky at first light" loading="lazy" decoding="async"></figure></div>
</div>
</section>

<section class="section" id="integrative-coaching">
<div class="shell split">
<div class="reveal">
<p class="eyebrow">Service Three</p>
<h2 class="h2">Integrative Coaching</h2>
<p class="lede muted" style="margin-top:1.25rem">Conversation that keeps the body in the room.</p>
<p>Most coaching lives entirely in the head: goals, plans, accountability. Integrative coaching
holds the practical alongside the felt &mdash; because the decision you cannot make often has less
to do with information and more to do with what happens in your chest when you imagine making it.</p>
<p>Together we work with values, direction, boundaries, and the next honest step, checking each
against what your body reports. This is particularly suited to seasons of transition: career
change, grief, caregiving, recovery, identity shifts, or the quiet sense that the life you built no
longer fits.</p>
<ul class="ticks" style="margin-top:1.5rem">
<li>Clarifying values and what actually matters now</li>
<li>Somatic checkpoints for decisions and boundaries</li>
<li>Support through grief, transition, and reorientation</li>
<li>Practical next steps sized to your current capacity</li>
</ul>
<p class="small muted" style="margin-top:1.5rem"><em>Session length: 50&ndash;60 minutes.
[Placeholder &mdash; add your rates or package structure.]</em></p>
</div>
<div class="reveal"><figure class="figure"><img src="assets/images/becoming.jpg" alt="Seed heads in an open field catching low golden sunlight" loading="lazy" decoding="async"></figure></div>
</div>
</section>

<section class="section section--deep">
<div class="shell">
<div class="center measure" style="margin-bottom:clamp(2.5rem,5vw,3.5rem)">
<p class="eyebrow">Formats</p>
<h2 class="h2">Ways to Work Together</h2>
</div>
<div class="grid grid-3">
<article class="card reveal"><h3 class="h3">Private Sessions</h3>
<p>One-to-one, fully paced to you. The most supportive entry point for anyone who finds group
settings activating.</p></article>
<article class="card reveal"><h3 class="h3">Small Groups</h3>
<p>Intentionally small, trauma-informed groups where shared practice becomes shared permission.
Enrollment is by conversation.</p></article>
<article class="card reveal"><h3 class="h3">Online Sessions</h3>
<p>Held over secure video for clients who prefer to practice in their own space, or who live outside
Colorado Springs.</p></article>
<article class="card reveal"><h3 class="h3">Workshops &amp; Series</h3>
<p>Themed multi-week series on regulation, grief, and transition. <em>[Placeholder &mdash; list
upcoming offerings.]</em></p></article>
<article class="card reveal"><h3 class="h3">Organizations &amp; Teams</h3>
<p>Trauma-informed movement and nervous-system education for caregiving teams, nonprofits, and
helping professionals.</p></article>
<article class="card reveal"><h3 class="h3">Collaborative Care</h3>
<p>With your written consent, sessions can be coordinated with your therapist, physician, or
treatment team.</p></article>
</div>
</div>
</section>

<section class="section">
<div class="shell-narrow reveal">
<div class="callout">
<strong>A clear note on scope.</strong> Art of Liminality provides yoga instruction, somatic
wellness education, and coaching. These services are supportive and educational. They are not
psychotherapy, counseling, medical care, or a substitute for treatment by a licensed professional,
and no service offered here diagnoses or treats any physical or mental health condition. If you are
working with a therapist or physician, that relationship is welcomed and can be complemented &mdash;
never replaced &mdash; by this work.
</div>
</div>
</section>

<section class="section section--navy">
<div class="shell-narrow center">
<h2 class="h2">Not Sure Which Doorway?</h2>
<p class="muted" style="margin-top:1.25rem;max-width:52ch;margin-inline:auto">That is a good place
to start. Tell me a little about where you are, and we will find the entrance together.</p>
<div class="btn-row btn-row--center" style="margin-top:2rem">
<a class="btn btn--gold" href="contact.html#inquire">Begin a Conversation</a>
<a class="btn btn--light" href="approach.html">See the Approach</a>
</div>
</div>
</section>

</main>"""


# ================================================================ APPROACH
def approach():
    return f"""<main id="main">

<section class="page-head">
<div class="shell">
{breadcrumb('Approach')}
<h1 class="display">The Approach</h1>
<hr class="rule--gold">
<p class="lede muted measure-tight" style="margin-top:1.25rem">What trauma-informed actually means
in a room, in a body, and in an hour of your life.</p>
</div>
</section>

<section class="section">
<div class="shell-narrow reveal">
<p class="eyebrow">The Premise</p>
<h2 class="h2">Creating the Conditions</h2>
<p class="lede" style="margin-top:1.25rem">Healing is not something one person performs on another.
It is what a nervous system does on its own once it is convinced it is safe enough to stop
defending.</p>
<p class="muted">Everything in this practice is organized around that single idea. The postures are
ordinary. The sequences are unremarkable. What matters is the architecture around them &mdash; who
holds authority, how much is predictable, how easy it is to say no, and whether curiosity is
permitted to outrank achievement.</p>
</div>
{ornament()}
</section>

<section class="section section--cream">
<div class="shell">
<div class="center measure" style="margin-bottom:clamp(2.5rem,5vw,3.5rem)">
<p class="eyebrow">The Foundation</p>
<h2 class="h2">Five Commitments</h2>
<p class="muted" style="margin-top:1.25rem">Drawn from the recognized principles of trauma-informed
care and translated into how a session is actually held.</p>
</div>
<div class="steps">
<div class="step reveal"><h3 class="h3">Safety</h3>
<p>Physical and emotional. Predictable structure, clear timing, a room you can leave, and a practice
that never asks you to override a warning signal in order to be a good student.</p></div>
<div class="step reveal"><h3 class="h3">Choice</h3>
<p>Invitational language throughout: <em>you might</em>, <em>if it feels right</em>, <em>an option
is</em>. Declining is a complete answer and is never treated as resistance.</p></div>
<div class="step reveal"><h3 class="h3">Collaboration</h3>
<p>You are the authority on your own body. I bring structure and knowledge; you bring the only
information that actually matters. We build the session between us.</p></div>
<div class="step reveal"><h3 class="h3">Trustworthiness</h3>
<p>Clear scope, clear boundaries, consistent presence, and honesty about what this work is and is
not. Nothing hidden, nothing implied.</p></div>
<div class="step reveal" style="grid-column:1/-1"><h3 class="h3">Empowerment</h3>
<p>The goal is not dependence on a teacher. It is the growing conviction that you can read your own
signals and respond to them &mdash; on the mat, and long after you leave it.</p></div>
</div>
</div>
</section>

<section class="section">
<div class="shell split">
<div class="reveal">
<p class="eyebrow">The Framework</p>
<h2 class="h2">Threshold, Passage, Return</h2>
<p class="muted" style="margin-top:1.25rem">Liminality has a shape. Naming it makes it survivable.</p>
<p><strong style="font-weight:500">Threshold.</strong> Something ends. The old structure no longer
holds and the ground is unfamiliar. The work here is orienting &mdash; slowing down enough to feel
where you actually are.</p>
<p><strong style="font-weight:500">Passage.</strong> The long middle, where most people feel they
are failing. The work here is capacity: tolerating not-knowing, widening the window, tending the
body while the answers are still forming.</p>
<p><strong style="font-weight:500">Return.</strong> Something new becomes livable. The work here is
integration &mdash; carrying what you learned into how you rest, choose, relate, and move.</p>
</div>
<div class="reveal">
<figure class="figure figure--wide"><img src="assets/images/transition.jpg" alt="Layered ridgelines receding into dawn mist" loading="lazy" decoding="async"></figure>
<p class="quote" style="margin-top:2rem">The threshold is not a waiting room.
<em>It is the practice itself.</em></p>
</div>
</div>
</section>

<section class="section section--deep">
<div class="shell">
<div class="center measure" style="margin-bottom:clamp(2.5rem,5vw,3.5rem)">
<p class="eyebrow">In Practice</p>
<h2 class="h2">What a Session Actually Looks Like</h2>
</div>
<div class="grid grid-2">
<div class="card card--plain reveal"><h3 class="h3">We Begin Seated and Talking</h3>
<p>A brief check-in: how you arrived, what your body is reporting, what you would like from the next
hour. Nothing is required of you here beyond showing up.</p></div>
<div class="card card--plain reveal"><h3 class="h3">You Set the Terms</h3>
<p>Eyes open or closed. Lights up or low. Facing the door. Chair or floor. Music or silence. These
are not accommodations &mdash; they are the design.</p></div>
<div class="card card--plain reveal"><h3 class="h3">We Move Slowly and Say Why</h3>
<p>Each movement is offered with its purpose and its exit. You always know how long we will stay and
what comes after.</p></div>
<div class="card card--plain reveal"><h3 class="h3">We Notice Rather Than Achieve</h3>
<p>The recurring question is not <em>can you go further</em> but <em>what do you notice</em>.
Curiosity is the skill being trained.</p></div>
<div class="card card--plain reveal"><h3 class="h3">We Close Deliberately</h3>
<p>Time to reorient before you drive home &mdash; grounding, a sip of water, a few words. Endings
matter as much as beginnings.</p></div>
<div class="card card--plain reveal"><h3 class="h3">You Leave With One Small Thing</h3>
<p>A single practice, sized to your actual life, that you can use before we meet again. Small enough
to succeed at.</p></div>
</div>
</div>
</section>

<section class="section">
<div class="shell-narrow reveal">
<div class="callout">
<strong>Where this work ends.</strong> Trauma-informed yoga and somatic wellness support regulation
and embodiment. They do not process traumatic memory, and they are not psychotherapy. If something
surfaces that calls for clinical care, I will say so plainly and help you find appropriate support.
Referrals and collaboration with licensed providers are a normal, healthy part of this practice.
</div>
</div>
</section>

<section class="section section--navy">
<div class="shell-narrow center">
<p class="mantra">{BIZ['mantra']}</p>
<div class="btn-row btn-row--center" style="margin-top:2.25rem">
<a class="btn btn--gold" href="contact.html#inquire">Begin a Conversation</a>
</div>
</div>
</section>

</main>"""


# ===================================================================== FAQ
def faq():
    items = "\n".join(
        f"""<details{' open' if i == 0 else ''}>
<summary>{q}</summary>
<div class="answer"><p>{a}</p></div>
</details>"""
        for i, (q, a) in enumerate(FAQ)
    )
    return f"""<main id="main">

<section class="page-head">
<div class="shell">
{breadcrumb('FAQ')}
<h1 class="display">Common Questions</h1>
<hr class="rule--gold">
<p class="lede muted measure-tight" style="margin-top:1.25rem">Honest answers about trauma-informed
yoga, somatic wellness, and what happens when we work together.</p>
</div>
</section>

<section class="section">
<div class="shell-narrow">
<div class="faq reveal">
{items}
</div>
<p class="small muted" style="margin-top:2.5rem">Have a question that is not here?
<a href="contact.html#inquire">Ask it directly</a> &mdash; there is no such thing as a question that
is too small to bring.</p>
</div>
</section>

<section class="section section--navy">
<div class="shell-narrow center">
<h2 class="h2">Still Wondering If This Is for You?</h2>
<p class="muted" style="margin-top:1.25rem;max-width:52ch;margin-inline:auto">The first conversation
is exactly for that. No commitment, no pressure, no need to explain more than you want to.</p>
<div class="btn-row btn-row--center" style="margin-top:2rem">
<a class="btn btn--gold" href="contact.html#inquire">Begin a Conversation</a>
</div>
</div>
</section>

</main>"""


# ================================================================= CONTACT
def contact():
    return f"""<main id="main">

<section class="page-head">
<div class="shell">
{breadcrumb('Contact')}
<h1 class="display">Begin</h1>
<hr class="rule--gold">
<p class="lede muted measure-tight" style="margin-top:1.25rem">Tell me a little about where you are.
You are welcome to share as much or as little as you like.</p>
</div>
</section>

<section class="section">
<div class="shell split" id="inquire">
<div class="reveal">
<p class="eyebrow">Inquiry</p>
<h2 class="h2">Send a Note</h2>
<p class="muted" style="margin-top:1.25rem;margin-bottom:2rem">Every inquiry is read personally by
Aleecia. You can expect a reply within two business days.</p>

<!-- ============================================================
     FORM SETUP: replace the action URL below with your form
     handler before going live. Options that require no server:
       Formspree  -> https://formspree.io/f/YOUR_FORM_ID
       Netlify    -> add  netlify  and  data-netlify="true"
       Basin      -> https://usebasin.com/f/YOUR_FORM_ID
     Until then the form falls back to opening an email draft.
     ============================================================ -->
<form class="form" id="inquiry-form" method="POST"
      action="https://formspree.io/f/YOUR_FORM_ID"
      data-fallback-email="{BIZ['email']}">
<div class="form-2">
<div class="field">
<label for="name">Name <span class="req" aria-hidden="true">*</span></label>
<input type="text" id="name" name="name" autocomplete="name" required>
</div>
<div class="field">
<label for="email">Email <span class="req" aria-hidden="true">*</span></label>
<input type="email" id="email" name="email" autocomplete="email" required>
</div>
</div>
<div class="form-2">
<div class="field">
<label for="phone">Phone <span class="hint" style="text-transform:none;letter-spacing:0">(optional)</span></label>
<input type="tel" id="phone" name="phone" autocomplete="tel">
</div>
<div class="field">
<label for="interest">What draws you here</label>
<select id="interest" name="interest">
<option value="Not sure yet">Not sure yet &mdash; let's talk</option>
<option value="Trauma-Informed Yoga">Trauma-Informed Yoga</option>
<option value="Somatic Wellness">Somatic Wellness</option>
<option value="Integrative Coaching">Integrative Coaching</option>
<option value="Small group or workshop">Small group or workshop</option>
<option value="Organization or team">Organization or team</option>
</select>
</div>
</div>
<div class="field">
<label for="format">Preferred format</label>
<select id="format" name="format">
<option value="No preference">No preference</option>
<option value="In person - Colorado Springs">In person &mdash; Colorado Springs</option>
<option value="Online">Online</option>
</select>
</div>
<div class="field">
<label for="message">What would you like me to know? <span class="req" aria-hidden="true">*</span></label>
<textarea id="message" name="message" required
placeholder="Share only what feels comfortable. Where you are, what you are hoping for, or simply a question."></textarea>
<span class="hint">Please do not include detailed medical or mental health information in this form.
We can talk through anything sensitive by phone or in person.</span>
</div>
<label class="checkline" for="consent">
<input type="checkbox" id="consent" name="consent" value="yes" required>
<span>I have read the <a href="privacy.html">Privacy Policy</a> and consent to being contacted about
my inquiry. <span class="req" aria-hidden="true">*</span></span>
</label>
<!-- honeypot -->
<div style="position:absolute;left:-9999px" aria-hidden="true">
<label for="company">Company</label><input type="text" id="company" name="_gotcha" tabindex="-1" autocomplete="off">
</div>
<div class="btn-row">
<button class="btn" type="submit">Send Inquiry</button>
</div>
<p class="form-note" role="status" id="form-status"></p>
<p class="form-note">This form is not a secure or confidential channel and is not monitored for
emergencies. If you are in crisis, please call or text 988 (Suicide &amp; Crisis Lifeline) or dial
911.</p>
</form>
</div>

<div class="reveal">
<p class="eyebrow">Details</p>
<h2 class="h2">Reach Directly</h2>
<ul class="contact-list" style="margin-top:1.75rem">
<li><h3 class="h4">Phone</h3><a href="tel:{BIZ['phone_e164']}">{BIZ['phone_display']}</a></li>
<li><h3 class="h4">Email</h3><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li>
<li><h3 class="h4">Fax</h3><span>{BIZ['fax_display']}</span></li>
<li><h3 class="h4">Studio</h3>
<address>{BIZ['street']}<br>{BIZ['city']}, {BIZ['region']} {BIZ['postal']}</address>
<p class="small muted" style="margin-top:.5rem">Sessions are by appointment. Please do not drop in
&mdash; the space may be in use.</p></li>
<li><h3 class="h4">Hours</h3>
<p class="small muted" style="margin:0">Monday&ndash;Friday, 9:00 a.m. &ndash; 6:00 p.m.<br>
Saturday, 9:00 a.m. &ndash; 1:00 p.m.<br>Sunday, closed.
<em>[Placeholder &mdash; replace with your actual availability.]</em></p></li>
<li><h3 class="h4">Online Sessions</h3>
<p class="small muted" style="margin:0">Available for clients in Colorado and beyond.</p></li>
</ul>
{ornament()}
<h3 class="h3">What Happens Next</h3>
<ul class="ticks" style="margin-top:1.25rem">
<li>You send a note. It is read by Aleecia, not a service.</li>
<li>You receive a reply within two business days.</li>
<li>We schedule a short conversation &mdash; free, and with no obligation.</li>
<li>If it feels right, we build a first session together.</li>
</ul>
</div>
</div>
</section>

<section class="section section--navy">
<div class="shell-narrow center">
<p class="mantra">{BIZ['mantra']}</p>
</div>
</section>

</main>"""
