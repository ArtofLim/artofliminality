# -*- coding: utf-8 -*-
"""Terms of Service and Privacy Policy."""

from shell import BIZ, breadcrumb

ADDR = f"{BIZ['street']}, {BIZ['city']}, {BIZ['region']} {BIZ['postal']}"
UPDATED = BIZ["updated"]

LAWYER_NOTE = """<div class="callout">
<strong>Please have this reviewed.</strong> This document was prepared as a thorough, well-organized
starting point tailored to a Colorado yoga, somatic, and coaching practice. It is not legal advice
and no attorney&ndash;client relationship is created by it. Before publishing, have a Colorado
attorney review it against your actual services, insurance requirements, studio or landlord
agreements, and any third-party tools you use.
</div>"""


def _toc(items):
    lis = "\n".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items)
    return f'<nav class="toc" aria-label="Contents"><ol>{lis}</ol></nav>'


# ==================================================================== TERMS
TERMS_SECTIONS = [
    ("agreement", "Agreement to These Terms"),
    ("about", "About Art of Liminality"),
    ("scope", "Nature of Services and Scope of Practice"),
    ("not-medical", "Not Medical or Mental Health Care"),
    ("eligibility", "Eligibility and Minors"),
    ("health", "Your Health Disclosure and Responsibilities"),
    ("risk", "Assumption of Risk"),
    ("release", "Release and Waiver of Liability"),
    ("booking", "Booking, Payment, and Fees"),
    ("cancellation", "Cancellation, Rescheduling, and No-Shows"),
    ("conduct", "Conduct, Consent, and the Right to Decline"),
    ("confidentiality", "Confidentiality and Its Limits"),
    ("communications", "Communications and Electronic Consent"),
    ("website", "Acceptable Use of This Website"),
    ("ip", "Intellectual Property"),
    ("results", "Testimonials and Results"),
    ("third-party", "Third-Party Links and Services"),
    ("accessibility", "Accessibility"),
    ("termination", "Refusal and Termination of Services"),
    ("indemnity", "Indemnification"),
    ("warranties", "Disclaimer of Warranties"),
    ("liability", "Limitation of Liability"),
    ("disputes", "Governing Law and Dispute Resolution"),
    ("general", "General Provisions"),
    ("changes", "Changes to These Terms"),
    ("contact-terms", "How to Reach Us"),
]


def terms():
    return f"""<main id="main">

<section class="page-head">
<div class="shell">
{breadcrumb('Terms of Service')}
<h1 class="display">Terms of Service</h1>
<hr class="rule--gold">
<p class="meta-dates" style="margin-top:1.25rem">Effective {UPDATED} &nbsp;&bull;&nbsp; Last updated {UPDATED}</p>
</div>
</section>

<section class="section">
<div class="shell-narrow legal">

{LAWYER_NOTE}

<p class="lede">These Terms of Service govern your use of the Art of Liminality website and your
participation in any yoga, somatic wellness, coaching, workshop, or group service offered by Art of
Liminality. Please read them carefully. They include an assumption of risk, a release of liability,
and a limitation of liability that affect your legal rights.</p>

{_toc(TERMS_SECTIONS)}

<h2 id="agreement">1. Agreement to These Terms</h2>
<p>By visiting this website, submitting an inquiry, booking a session, or participating in any
service offered by Art of Liminality (&ldquo;we,&rdquo; &ldquo;us,&rdquo; &ldquo;our,&rdquo; or the
&ldquo;Practice&rdquo;), you (&ldquo;you,&rdquo; the &ldquo;Client,&rdquo; or the
&ldquo;Participant&rdquo;) agree to be bound by these Terms of Service and by our
<a href="privacy.html">Privacy Policy</a>, which is incorporated here by reference. If you do not
agree, please do not use this website or participate in our services.</p>
<p>Some services may also require you to sign a separate participation agreement, informed consent,
or liability waiver. Where a signed document conflicts with these Terms, the signed document
controls for that service.</p>

<h2 id="about">2. About Art of Liminality</h2>
<p>Art of Liminality is a wellness practice owned and operated by Aleecia Mata, RYT-200, a Registered
Yoga Teacher, offering trauma-informed yoga, somatic wellness education, and integrative coaching.
The Practice is located at {ADDR}, and also offers services online.</p>
<p>Art of Liminality is not a licensed medical practice, psychotherapy practice, counseling agency,
or healthcare facility, and is not licensed by the Colorado Department of Regulatory Agencies to
provide psychotherapy or medical services.</p>

<h2 id="scope">3. Nature of Services and Scope of Practice</h2>
<p>Our services consist of movement instruction, breath and somatic awareness education, general
wellness education, and non-clinical coaching conversations. They are designed to support
self-regulation, embodied awareness, and personal growth.</p>
<p>Within our scope of practice, we may:</p>
<ul>
<li>Teach yoga postures, breath practices, and mindfulness or grounding techniques;</li>
<li>Offer general, non-clinical education about the nervous system and stress responses;</li>
<li>Facilitate reflective coaching conversations about values, goals, and life transitions;</li>
<li>Provide invitational, choice-based movement adapted to your stated needs.</li>
</ul>
<p>Outside our scope of practice, we do <strong>not</strong>:</p>
<ul>
<li>Diagnose, treat, cure, or prevent any physical, psychological, or emotional condition;</li>
<li>Provide psychotherapy, counseling, trauma processing, or mental health treatment;</li>
<li>Provide medical, chiropractic, physical therapy, nutritional, or nursing services;</li>
<li>Prescribe, adjust, or advise on medication, supplements, or medical treatment;</li>
<li>Provide crisis intervention, emergency services, or after-hours clinical support;</li>
<li>Provide legal, financial, or tax advice.</li>
</ul>
<p>If your needs fall outside this scope, we will tell you plainly and, where possible, offer
referral information for licensed providers.</p>

<h2 id="not-medical">4. Not Medical or Mental Health Care</h2>
<div class="callout">
<strong>Nothing on this website or in any session is medical or mental health advice.</strong>
Content and services are provided for general educational and wellness purposes only. They are not a
substitute for diagnosis, treatment, or advice from a licensed physician, psychologist, licensed
therapist, or other qualified healthcare professional. Never disregard professional medical advice
or delay seeking it because of something you read here or discussed in a session.
</div>
<p><strong>In an emergency, do not use this website or contact form.</strong> Call 911, go to your
nearest emergency department, or call or text 988 to reach the Suicide &amp; Crisis Lifeline.
Inquiries submitted through this website are not monitored continuously and must not be used to
communicate urgent or emergency needs.</p>

<h2 id="eligibility">5. Eligibility and Minors</h2>
<p>Services and this website are intended for individuals eighteen (18) years of age or older. By
using the site or booking a session, you represent that you are at least 18 and have the legal
capacity to enter into these Terms.</p>
<p>Participants under 18 may be accepted only by prior arrangement and only with the written consent
and, where we require it, the on-site presence of a parent or legal guardian. A parent or guardian
who enrolls a minor agrees to these Terms on the minor's behalf and on their own behalf.</p>

<h2 id="health">6. Your Health Disclosure and Responsibilities</h2>
<p>You agree that you are responsible for your own physical and emotional wellbeing during any
session. Specifically, you agree to:</p>
<ul>
<li>Consult a physician before beginning any new movement practice, particularly if you are pregnant
or postpartum, recovering from injury or surgery, or living with cardiovascular, respiratory,
neurological, musculoskeletal, or other health conditions;</li>
<li>Disclose any injury, condition, limitation, medication, or circumstance that could reasonably
affect your safe participation, and to update us if it changes;</li>
<li>Practice within your own limits, modify or rest at any time, and stop immediately if you feel
pain, dizziness, faintness, or distress;</li>
<li>Decline any invitation that does not feel right for you, without needing to explain;</li>
<li>Inform us promptly of any discomfort, injury, or adverse experience during or after a session.</li>
</ul>
<p>We rely on the accuracy and completeness of what you disclose. We cannot adapt a practice to a
condition we do not know about.</p>

<h2 id="risk">7. Assumption of Risk</h2>
<p>You understand that yoga, somatic movement, breathwork, and related practices are physical
activities that carry inherent risks, including but not limited to: muscle strain, sprain, or tear;
joint, back, or neck injury; falls; dizziness, lightheadedness, or fainting; aggravation of a
pre-existing condition; and, in rare cases, serious injury.</p>
<p>You further understand that practices involving breath, stillness, interoceptive attention, or
reflection may bring up strong emotions, unexpected memories, physical sensations, or temporary
distress, and that this is a recognized possibility in body-based work.</p>
<p><strong>Knowing these risks, you voluntarily choose to participate and expressly assume all risk
of injury, loss, or harm, whether foreseen or unforeseen, arising from your participation.</strong></p>

<h2 id="release">8. Release and Waiver of Liability</h2>
<p>To the fullest extent permitted by Colorado law, you release, waive, discharge, and covenant not
to sue Art of Liminality, Aleecia Mata, and their respective owners, employees, contractors,
volunteers, agents, landlords, and facility providers (collectively, the &ldquo;Released
Parties&rdquo;) from any and all claims, demands, damages, causes of action, or liabilities of any
kind arising out of or related to your participation in any service, your use of any facility or
equipment, or your use of this website, including claims based on the ordinary negligence of the
Released Parties.</p>
<p>This release does not apply to, and nothing in these Terms limits liability for, willful and
wanton conduct, gross negligence, intentional misconduct, or any liability that cannot be released
or limited under Colorado law.</p>

<h2 id="booking">9. Booking, Payment, and Fees</h2>
<ul>
<li>Sessions are scheduled by mutual agreement following an initial conversation. A session is
confirmed only when we confirm it in writing.</li>
<li>Current rates are provided at the time of inquiry or booking and may change with notice. Rates
already agreed for a scheduled session or a purchased package will be honored.</li>
<li>Unless otherwise agreed in writing, payment is due at or before the time of service.</li>
<li>Packages, series, and workshop fees are due in full in advance unless a payment arrangement is
agreed in writing.</li>
<li>Packages and class passes expire as stated at purchase and are non-transferable unless we agree
otherwise in writing.</li>
<li>Services are private pay. We are not a licensed medical or mental health provider, we do not bill
insurance, and we make no representation that any fee is eligible for insurance reimbursement or for
payment from an HSA or FSA. Please confirm eligibility with your own plan administrator.</li>
<li>Returned payments or failed charges may incur a reasonable processing fee, and outstanding
balances may result in suspension of scheduling until resolved.</li>
</ul>

<h2 id="cancellation">10. Cancellation, Rescheduling, and No-Shows</h2>
<ul>
<li><strong>24-hour policy.</strong> Please provide at least twenty-four (24) hours notice to cancel
or reschedule a private session. Sessions cancelled with less notice, and sessions missed without
notice, may be charged in full.</li>
<li><strong>Late arrival.</strong> Sessions end at the scheduled time so that the day's rhythm is
protected for everyone. Late arrival shortens the session and does not reduce the fee.</li>
<li><strong>Workshops, series, and groups.</strong> Because a seat is held for you and group size is
intentionally limited, cancellations within seven (7) days of the start date are generally
non-refundable, though a credit may be offered at our discretion.</li>
<li><strong>Cancellation by us.</strong> If we must cancel a session for illness, emergency, or
weather, you will be offered a reschedule or a full refund of that session's fee.</li>
<li><strong>Grace.</strong> Genuine emergencies, sudden illness, and unavoidable circumstances are
considered individually and in good faith. Please simply tell us.</li>
</ul>

<h2 id="conduct">11. Conduct, Consent, and the Right to Decline</h2>
<p>This practice depends on a safe, respectful environment for everyone in it. You agree to treat
other participants and the instructor with respect, to refrain from harassing, discriminatory,
threatening, or disruptive behavior, and not to attend while impaired by alcohol or non-prescribed
substances.</p>
<p><strong>Consent to touch.</strong> Hands-on assistance is never provided unless you specifically
request it and consent to it in advance. Consent is specific, revocable at any time, and may be
withdrawn without explanation. Declining touch will never affect the quality of your care.</p>
<p><strong>Your right to stop.</strong> You may modify, rest, pause, leave the room, or end a session
at any time. Sessions ended early at your request are charged as scheduled unless we agree
otherwise.</p>
<p><strong>Recording.</strong> Please do not photograph, film, or record any session, group, or
workshop without prior written permission from us and from every participant present.</p>

<h2 id="confidentiality">12. Confidentiality and Its Limits</h2>
<p>We treat what you share with discretion and respect, and we do not sell, rent, or trade client
information. However, because Art of Liminality is not a licensed healthcare provider, our services
are <strong>not</strong> covered by HIPAA, and what you share is <strong>not</strong> protected by
psychotherapist&ndash;client privilege or any comparable legal privilege.</p>
<p>We may disclose information without your consent where we reasonably believe disclosure is
required by law or necessary to prevent serious harm, including: a credible risk of serious harm to
you or to an identifiable other person; suspected abuse or neglect of a child, an at-risk elder, or
an at-risk adult, as required by Colorado reporting law; a valid subpoena, court order, or other
lawful demand; or a medical emergency occurring during a session.</p>
<p>With your written consent, we are glad to coordinate with your therapist, physician, or care team.</p>

<h2 id="communications">13. Communications and Electronic Consent</h2>
<p>By providing your email address or phone number, you consent to receive communications from us
electronically regarding scheduling, your inquiry, and your services. You may opt out of marketing
or newsletter emails at any time using the unsubscribe link; transactional messages about a
scheduled session are not marketing and will continue while you are an active client.</p>
<p>Email, text message, web forms, and voicemail are not secure or confidential channels. Please do
not send detailed health information, and never use these channels for urgent or emergency needs.
You agree that electronic agreements, notices, and signatures satisfy any requirement that such
communications be in writing.</p>

<h2 id="website">14. Acceptable Use of This Website</h2>
<p>You agree not to use this website to violate any law; to attempt to gain unauthorized access to
any system or data; to introduce malware or other harmful code; to scrape, harvest, or bulk-collect
content or contact information; to submit false, misleading, or third-party personal information
without authorization; to interfere with the site's operation; or to reproduce site content for
commercial purposes without permission.</p>
<p>We may suspend or block access to the site for any conduct we reasonably believe violates these
Terms.</p>

<h2 id="ip">15. Intellectual Property</h2>
<p>All content on this website &mdash; including text, copy, photography, illustrations, the
&ldquo;Art of Liminality&rdquo; name, the dragonfly monogram, logos, brand colors and typography
treatments, session materials, handouts, sequences, and recordings &mdash; is owned by Art of
Liminality or its licensors and is protected by copyright, trademark, and other intellectual
property laws.</p>
<p>You may view, download, and print site content for your own personal, non-commercial use. You may
not reproduce, republish, distribute, adapt, teach from, or create derivative works from our content
or materials without our prior written permission. Materials provided to you as a client are licensed
for your personal use only and may not be shared, resold, or used to instruct others.</p>

<h2 id="results">16. Testimonials and Results</h2>
<p>Any testimonials, reviews, or client experiences shared on this website reflect the individual
experiences of specific people and are not a guarantee, warranty, or prediction of any particular
outcome. Results vary based on many factors, and we make no promise regarding the results you may
experience. Testimonials are published only with the individual's permission and may be edited for
length or to protect privacy.</p>

<h2 id="third-party">17. Third-Party Links and Services</h2>
<p>This website may link to or rely on third-party websites and services, including form handling,
scheduling, payment processing, email delivery, and hosting. We do not control third-party sites or
services and are not responsible for their content, availability, security, or privacy practices.
Your use of a third-party service is governed by that provider's own terms and privacy policy.</p>

<h2 id="accessibility">18. Accessibility</h2>
<p>We want this website and this practice to be usable by everyone. We aim to meet the Web Content
Accessibility Guidelines (WCAG) 2.1 Level AA and we work to accommodate physical, sensory, and
cognitive access needs in sessions wherever we reasonably can. If you encounter a barrier on this
site, or need an accommodation to participate, please contact us at
<a href="mailto:{BIZ['email']}">{BIZ['email']}</a> or {BIZ['phone_display']} and we will work with
you to find an alternative.</p>

<h2 id="termination">19. Refusal and Termination of Services</h2>
<p>We reserve the right to decline, postpone, or discontinue services at any time, including where
we believe the service is not appropriate for your needs, where a licensed provider would serve you
better, where conduct or safety concerns arise, where scope-of-practice boundaries cannot be
maintained, or where fees remain unpaid. Where services are discontinued by us for reasons other
than conduct, unused prepaid fees will be refunded on a pro-rata basis.</p>

<h2 id="indemnity">20. Indemnification</h2>
<p>You agree to indemnify, defend, and hold harmless the Released Parties from and against any
claims, liabilities, damages, losses, and expenses, including reasonable attorneys' fees, arising
out of or related to your breach of these Terms, your violation of any law or the rights of a third
party, or your participation in any service, except to the extent caused by our gross negligence or
willful misconduct.</p>

<h2 id="warranties">21. Disclaimer of Warranties</h2>
<p>This website and all services are provided on an &ldquo;as is&rdquo; and &ldquo;as
available&rdquo; basis. To the fullest extent permitted by law, we disclaim all warranties, express
or implied, including implied warranties of merchantability, fitness for a particular purpose, and
non-infringement. We do not warrant that the site will be uninterrupted, secure, or error-free, or
that any information on it is complete, current, or accurate.</p>

<h2 id="liability">22. Limitation of Liability</h2>
<p>To the fullest extent permitted by Colorado law, the Released Parties will not be liable for any
indirect, incidental, special, consequential, exemplary, or punitive damages, or for lost profits,
lost data, or loss of goodwill, arising out of or related to this website or any service, regardless
of the theory of liability and even if advised of the possibility of such damages.</p>
<p>To the fullest extent permitted by law, our total aggregate liability for any claim arising out of
or related to these Terms, this website, or any service will not exceed the greater of the total
amount you paid to Art of Liminality in the six (6) months preceding the event giving rise to the
claim, or one hundred dollars ($100).</p>
<p>Some jurisdictions do not allow certain limitations, so some of the above may not apply to you.
Nothing in this section limits liability for willful and wanton conduct, gross negligence, or any
liability that cannot lawfully be limited.</p>

<h2 id="disputes">23. Governing Law and Dispute Resolution</h2>
<p>These Terms are governed by the laws of the State of Colorado, without regard to conflict-of-laws
principles.</p>
<p><strong>Informal resolution first.</strong> If a dispute arises, you agree to contact us first and
to attempt in good faith to resolve it informally for at least thirty (30) days before initiating
formal proceedings. Most concerns are resolved this way.</p>
<p><strong>Mediation.</strong> If informal resolution fails, the parties agree to attempt mediation
in El Paso County, Colorado, with a mutually acceptable mediator, sharing the mediator's fees
equally, before filing suit.</p>
<p><strong>Venue.</strong> Any action not resolved through mediation shall be brought exclusively in
the state or federal courts located in El Paso County, Colorado, and you consent to the personal
jurisdiction of those courts. Nothing here prevents either party from seeking relief in small claims
court or seeking injunctive relief to protect intellectual property.</p>

<h2 id="general">24. General Provisions</h2>
<p><strong>Severability.</strong> If any provision is held unenforceable, it will be modified to the
minimum extent necessary or severed, and the remaining provisions will remain in full force.</p>
<p><strong>No waiver.</strong> Our failure to enforce any provision is not a waiver of our right to
do so later.</p>
<p><strong>Assignment.</strong> You may not assign these Terms. We may assign them in connection with
a sale or transfer of the practice.</p>
<p><strong>Force majeure.</strong> We are not liable for failure or delay caused by events beyond our
reasonable control, including illness, severe weather, utility or internet failure, facility
closure, or public health orders.</p>
<p><strong>Entire agreement.</strong> These Terms, the Privacy Policy, and any signed participation
agreement or waiver constitute the entire agreement between you and Art of Liminality regarding this
subject matter.</p>

<h2 id="changes">25. Changes to These Terms</h2>
<p>We may update these Terms from time to time. The &ldquo;Last updated&rdquo; date at the top of
this page reflects the most recent revision. Material changes will be posted here, and your continued
use of the site or services after changes take effect constitutes acceptance. Please review this page
periodically.</p>

<h2 id="contact-terms">26. How to Reach Us</h2>
<p>Questions about these Terms are welcome.</p>
<p><strong>Art of Liminality</strong><br>
Aleecia Mata, RYT-200<br>
{BIZ['street']}<br>
{BIZ['city']}, {BIZ['region']} {BIZ['postal']}<br>
Phone: <a href="tel:{BIZ['phone_e164']}">{BIZ['phone_display']}</a><br>
Email: <a href="mailto:{BIZ['email']}">{BIZ['email']}</a></p>

</div>
</section>
</main>"""


# ================================================================== PRIVACY
PRIVACY_SECTIONS = [
    ("intro", "Our Commitment"),
    ("scope-p", "Scope of This Policy"),
    ("collect", "Information We Collect"),
    ("sensitive", "Health and Sensitive Information"),
    ("use", "How We Use Information"),
    ("legal-basis", "Why We Are Permitted to Use It"),
    ("share", "How We Share Information"),
    ("processors", "Third-Party Services We May Use"),
    ("cookies", "Cookies and Analytics"),
    ("signals", "Do Not Track and Global Privacy Control"),
    ("ai", "Artificial Intelligence and Automated Decisions"),
    ("retention", "How Long We Keep Information"),
    ("security", "How We Protect Information"),
    ("rights", "Your Privacy Rights"),
    ("exercise", "How to Exercise Your Rights"),
    ("appeal", "Right to Appeal"),
    ("marketing", "Email and Text Communications"),
    ("children", "Children's Privacy"),
    ("links", "Links to Other Sites"),
    ("international", "Visitors Outside the United States"),
    ("changes-p", "Changes to This Policy"),
    ("contact-privacy", "How to Reach Us"),
]


def privacy():
    return f"""<main id="main">

<section class="page-head">
<div class="shell">
{breadcrumb('Privacy Policy')}
<h1 class="display">Privacy Policy</h1>
<hr class="rule--gold">
<p class="meta-dates" style="margin-top:1.25rem">Effective {UPDATED} &nbsp;&bull;&nbsp; Last updated {UPDATED}</p>
</div>
</section>

<section class="section">
<div class="shell-narrow legal">

{LAWYER_NOTE}

<p class="lede">Art of Liminality is a practice built on safety and trust. That has to include how we
handle your information. This policy explains what we collect, why, who it is shared with, how long
we keep it, and the choices and rights you have &mdash; including your rights under the Colorado
Privacy Act.</p>

{_toc(PRIVACY_SECTIONS)}

<h2 id="intro">1. Our Commitment</h2>
<p>We collect as little as we reasonably can, we use it only for the purposes described here, and we
never sell it. People come to this practice in vulnerable seasons of life. We treat their information
accordingly.</p>

<h2 id="scope-p">2. Scope of This Policy</h2>
<p>This policy applies to information collected through this website and in the course of inquiries,
scheduling, and providing services. It does not apply to third-party websites we link to, or to
information you provide directly to another provider.</p>
<div class="callout">
<strong>A note about HIPAA.</strong> Art of Liminality is not a licensed healthcare provider and is
not a HIPAA covered entity. Information you share with us is <strong>not</strong> protected health
information under HIPAA and is <strong>not</strong> subject to psychotherapist&ndash;client
privilege. We protect it carefully as a matter of policy and professional ethics, and the legal
protections that apply are those described in this policy and in applicable Colorado law.
</div>

<h2 id="collect">3. Information We Collect</h2>
<h3>Information you give us</h3>
<ul>
<li><strong>Contact details</strong> &mdash; name, email address, phone number, and mailing or
billing address where relevant.</li>
<li><strong>Inquiry content</strong> &mdash; what you write in the contact form, in email, in text
messages, or in voicemail, including your stated interests and preferred format.</li>
<li><strong>Scheduling information</strong> &mdash; appointment dates, times, formats, attendance,
and cancellations.</li>
<li><strong>Intake and participation information</strong> &mdash; information you choose to disclose
about injuries, physical limitations, preferences, goals, or circumstances that affect safe
participation.</li>
<li><strong>Consent records</strong> &mdash; signed waivers, participation agreements, consent to
touch, and communication preferences.</li>
<li><strong>Payment information</strong> &mdash; processed by a third-party payment processor. We do
not store full card numbers on our systems; we may retain transaction records, amounts, dates, and
the last four digits of a card.</li>
<li><strong>Correspondence</strong> &mdash; records of our communications with you.</li>
</ul>
<h3>Information collected automatically</h3>
<ul>
<li><strong>Technical and usage data</strong> &mdash; IP address, browser type and version, operating
system, device type, referring page, pages viewed, and dates and times of access, collected by our
hosting provider's server logs and, if enabled, by analytics.</li>
<li><strong>Cookies and similar technologies</strong> &mdash; see the Cookies section below.</li>
</ul>
<h3>Information from other sources</h3>
<p>If you contact us through a social media profile, a directory listing, or a referral, we may
receive your name and message from that platform, subject to that platform's own privacy policy.</p>

<h2 id="sensitive">4. Health and Sensitive Information</h2>
<p>Some information relevant to safe participation &mdash; an injury, a pregnancy, a health condition
&mdash; may be considered sensitive under Colorado law. We ask you to share only what is necessary
for your safety, and we ask that you <strong>not</strong> include detailed medical, psychiatric, or
diagnostic information in the website contact form, which is not a secure channel.</p>
<p>Where we process sensitive information, we do so only with your consent, only for the purpose of
delivering services safely, and we retain it no longer than necessary. You may withdraw that consent
at any time, understanding that doing so may limit our ability to adapt a practice to your needs.</p>

<h2 id="use">5. How We Use Information</h2>
<ul>
<li>To respond to your inquiry and answer your questions;</li>
<li>To schedule, confirm, reschedule, and deliver sessions;</li>
<li>To adapt practices to your stated needs and support your safety;</li>
<li>To process payments and maintain business and tax records;</li>
<li>To send service-related communications such as confirmations and reminders;</li>
<li>To send newsletters, offerings, or updates &mdash; only if you have asked to receive them;</li>
<li>To maintain, secure, and improve this website;</li>
<li>To comply with legal obligations and to establish, exercise, or defend legal claims.</li>
</ul>
<p><strong>We do not sell your personal information, and we do not share it for cross-context
behavioral advertising.</strong> We do not use your information to profile you for decisions that
produce legal or similarly significant effects.</p>

<h2 id="legal-basis">6. Why We Are Permitted to Use It</h2>
<p>Depending on the law that applies to you, we rely on: your consent (for example, for marketing
email or for sensitive information); the necessity of performing a contract with you (delivering a
session you booked); our legitimate interests in operating and securing a small practice; and
compliance with legal obligations such as tax and recordkeeping requirements.</p>

<h2 id="share">7. How We Share Information</h2>
<p>We share personal information only in these circumstances:</p>
<ul>
<li><strong>Service providers</strong> who process information on our behalf under contract &mdash;
for example website hosting, form handling, email delivery, scheduling, and payment processing.</li>
<li><strong>With your written consent</strong> &mdash; for example, coordinating with your therapist,
physician, or care team.</li>
<li><strong>Professional advisors</strong> such as our accountant, insurer, or attorney, where
reasonably necessary.</li>
<li><strong>Legal and safety reasons</strong> &mdash; to comply with a subpoena, court order, or
other lawful request; to comply with mandatory reporting obligations under Colorado law regarding
suspected abuse or neglect of a child, at-risk elder, or at-risk adult; or where we reasonably
believe disclosure is necessary to prevent serious harm to you or another identifiable person.</li>
<li><strong>Business transfer</strong> &mdash; if the practice is sold or transferred, information
may be transferred as part of that transaction, subject to this policy.</li>
</ul>

<h2 id="processors">8. Third-Party Services We May Use</h2>
<p>This site and practice may rely on the following categories of provider. Each processes limited
information under its own privacy policy, and we encourage you to review the ones relevant to you.</p>
<ul>
<li><strong>Website hosting and content delivery</strong> &mdash; serves the site and keeps security
logs.</li>
<li><strong>Web fonts</strong> &mdash; typefaces are served directly from this website rather than
from a third-party font service, so viewing this site does not disclose your IP address to a font
provider.</li>
<li><strong>Form handling</strong> &mdash; delivers contact form submissions to our inbox.</li>
<li><strong>Email and scheduling</strong> &mdash; sends confirmations and manages the calendar.</li>
<li><strong>Payment processing</strong> &mdash; handles card payments; card data goes to the
processor, not to us.</li>
<li><strong>Analytics</strong> &mdash; if enabled, measures aggregate site usage.</li>
</ul>
<p class="small muted"><em>[Placeholder &mdash; once your final tools are chosen, list them by name
here with links to their privacy policies. Naming them is a trust signal and is required by some
state privacy laws.]</em></p>

<h2 id="cookies">9. Cookies and Analytics</h2>
<p>This website is built to run without advertising or third-party tracking cookies. We may use
strictly necessary cookies or local storage required for the site to function, and we may use
privacy-respecting analytics to understand which pages are useful.</p>
<p>You can control cookies through your browser settings, including blocking or deleting them. Note
that blocking some cookies may affect how parts of the site work. If we add analytics or any
non-essential cookies in the future, we will update this policy and, where required, request your
consent first.</p>

<h2 id="signals">10. Do Not Track and Global Privacy Control</h2>
<p>Because we do not track visitors across other websites and do not sell personal information or
share it for targeted advertising, there is nothing for a tracking signal to turn off. We
nevertheless honor the Global Privacy Control (GPC) and similar opt-out preference signals as a valid
opt-out request where applicable law requires it.</p>

<h2 id="ai">11. Artificial Intelligence and Automated Decisions</h2>
<p>We do not use automated processing or profiling to make decisions about you that produce legal or
similarly significant effects. Decisions about whether services are appropriate for you are made by a
person, in conversation with you. We do not submit client information to public generative AI tools.</p>

<h2 id="retention">12. How Long We Keep Information</h2>
<ul>
<li><strong>Inquiries that do not become clients</strong> &mdash; generally up to twenty-four (24)
months, then deleted.</li>
<li><strong>Client records, waivers, and consents</strong> &mdash; generally for the duration of the
relationship and for a period afterward consistent with Colorado's statute of limitations for
personal injury and contract claims, and with our insurer's requirements.</li>
<li><strong>Financial and tax records</strong> &mdash; as required by law, generally seven (7) years.</li>
<li><strong>Marketing contacts</strong> &mdash; until you unsubscribe, plus a suppression record so
we do not email you again.</li>
<li><strong>Server and security logs</strong> &mdash; typically a short period set by our host.</li>
</ul>

<h2 id="security">13. How We Protect Information</h2>
<p>We use reasonable administrative, technical, and physical safeguards appropriate to a small
practice: encrypted connections (HTTPS) for this website, access limited to those who need it,
password protection and multi-factor authentication on business accounts, reputable vendors, and
secure disposal of records we no longer need.</p>
<p>No method of transmission or storage is perfectly secure. Email, text, and web forms in particular
are not confidential channels. Please do not use them to send detailed health information.</p>

<h2 id="rights">14. Your Privacy Rights</h2>
<p>Under the <strong>Colorado Privacy Act</strong>, Colorado residents have the right to:</p>
<ul>
<li><strong>Access</strong> &mdash; confirm whether we process your personal data and obtain a copy;</li>
<li><strong>Correct</strong> &mdash; have inaccurate personal data corrected;</li>
<li><strong>Delete</strong> &mdash; request deletion of personal data we hold about you;</li>
<li><strong>Data portability</strong> &mdash; receive your data in a portable, readily usable format,
up to twice per year;</li>
<li><strong>Opt out</strong> &mdash; of targeted advertising, the sale of personal data, and certain
profiling. We do not engage in any of these;</li>
<li><strong>Withdraw consent</strong> &mdash; including consent to process sensitive data;</li>
<li><strong>Appeal</strong> &mdash; if we decline a request, as described below.</li>
</ul>
<p>Residents of other states with comprehensive privacy laws, and individuals in the European
Economic Area or United Kingdom, may have comparable rights including access, correction, deletion,
portability, restriction, objection, and the right to lodge a complaint with a supervisory authority.
We honor equivalent requests regardless of where you live.</p>
<p><strong>We will never discriminate against you for exercising a privacy right.</strong> Your care
will not change.</p>

<h2 id="exercise">15. How to Exercise Your Rights</h2>
<p>Email <a href="mailto:{BIZ['email']}">{BIZ['email']}</a> or call
<a href="tel:{BIZ['phone_e164']}">{BIZ['phone_display']}</a> with the subject line &ldquo;Privacy
Request.&rdquo; Please tell us which right you wish to exercise and provide enough information for us
to locate your records and verify your identity. We may ask you to confirm details we already hold;
we will not ask you to create an account.</p>
<p>We will respond within forty-five (45) days. Where a request is complex or numerous, we may extend
once by an additional forty-five (45) days and will tell you why. An authorized agent may submit a
request on your behalf with written permission that we can verify.</p>
<p>Some information may be retained where the law requires it, or where it is necessary to establish,
exercise, or defend legal claims &mdash; for example, a signed liability waiver.</p>

<h2 id="appeal">16. Right to Appeal</h2>
<p>If we decline your request, we will explain why. You may appeal within a reasonable time by
replying to our response or emailing <a href="mailto:{BIZ['email']}">{BIZ['email']}</a> with
&ldquo;Privacy Appeal&rdquo; in the subject line. We will respond in writing within forty-five (45)
days with our decision and reasoning. If your appeal is denied, you may contact the Colorado Attorney
General's Office to submit a complaint.</p>

<h2 id="marketing">17. Email and Text Communications</h2>
<p>We send transactional messages &mdash; confirmations, reminders, changes to a scheduled session
&mdash; to active clients as part of providing the service. Marketing or newsletter emails are sent
only to people who have asked for them, and every one includes an unsubscribe link. If we offer text
message reminders, they are opt-in, message and data rates may apply, and you can stop them at any
time by replying STOP.</p>

<h2 id="children">18. Children's Privacy</h2>
<p>This website is intended for adults. We do not knowingly collect personal information from
children under 13, and we do not process the personal data of a known minor under 18 for targeted
advertising or sale under any circumstances. If you believe a child has provided information to us,
please contact us and we will delete it promptly. Services for minors are arranged only through a
parent or legal guardian.</p>

<h2 id="links">19. Links to Other Sites</h2>
<p>This site may link to other websites. We are not responsible for their content or privacy
practices, and this policy does not apply to them. Please review the privacy policy of any site you
visit.</p>

<h2 id="international">20. Visitors Outside the United States</h2>
<p>This website is operated in the United States, and any information you provide will be processed
and stored in the United States, where data protection laws may differ from those in your country. By
using this site, you understand that your information will be transferred to and processed in the
United States.</p>

<h2 id="changes-p">21. Changes to This Policy</h2>
<p>We may update this policy as the practice, our tools, or the law changes. The &ldquo;Last
updated&rdquo; date at the top reflects the latest revision. Material changes will be posted here and,
where appropriate, communicated directly. Continued use of the site after a change takes effect
indicates acceptance of the updated policy.</p>

<h2 id="contact-privacy">22. How to Reach Us</h2>
<p>Questions, requests, or concerns about privacy are always welcome.</p>
<p><strong>Art of Liminality</strong><br>
Attn: Privacy &mdash; Aleecia Mata, RYT-200<br>
{BIZ['street']}<br>
{BIZ['city']}, {BIZ['region']} {BIZ['postal']}<br>
Phone: <a href="tel:{BIZ['phone_e164']}">{BIZ['phone_display']}</a><br>
Email: <a href="mailto:{BIZ['email']}">{BIZ['email']}</a></p>
<p class="small muted">Colorado residents may also contact the Colorado Attorney General's Office
regarding privacy concerns.</p>

</div>
</section>
</main>"""
