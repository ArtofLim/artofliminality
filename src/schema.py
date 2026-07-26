# -*- coding: utf-8 -*-
"""JSON-LD structured data — for Google rich results and AI answer engines."""

from shell import BIZ

O = BIZ["origin"]

BUSINESS_ID = O + "/#business"
PERSON_ID = O + "/#aleecia"
SITE_ID = O + "/#website"

BUSINESS = {
    "@context": "https://schema.org",
    "@type": ["LocalBusiness", "HealthAndBeautyBusiness"],
    "@id": BUSINESS_ID,
    "name": "Art of Liminality",
    "alternateName": "Art of Liminality — Trauma-Informed Yoga",
    "slogan": "Honoring the Space Between",
    "description": (
        "Art of Liminality offers trauma-informed yoga, somatic wellness, and integrative "
        "coaching in Colorado Springs, Colorado. Led by Aleecia Mata, RYT-200, the practice "
        "creates the conditions in which healing naturally occurs — supporting nervous system "
        "regulation, embodied self-awareness, and growth through life transitions."
    ),
    "url": O + "/",
    "logo": O + "/assets/images/essence-monogram.png",
    "image": O + "/assets/og-image.png",
    "telephone": BIZ["phone_e164"],
    "faxNumber": "+18776530852",
    "email": BIZ["email"],
    "founder": {"@id": PERSON_ID},
    "employee": {"@id": PERSON_ID},
    "priceRange": "$$",
    "currenciesAccepted": "USD",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": BIZ["street"],
        "addressLocality": BIZ["city"],
        "addressRegion": BIZ["region"],
        "postalCode": BIZ["postal"],
        "addressCountry": BIZ["country"],
    },
    "geo": {"@type": "GeoCoordinates", "latitude": BIZ["lat"], "longitude": BIZ["lon"]},
    "areaServed": [
        {"@type": "City", "name": "Colorado Springs"},
        {"@type": "City", "name": "Manitou Springs"},
        {"@type": "City", "name": "Monument"},
        {"@type": "City", "name": "Falcon"},
        {"@type": "AdministrativeArea", "name": "El Paso County, Colorado"},
    ],
    "knowsAbout": [
        "Trauma-informed yoga",
        "Somatic wellness",
        "Nervous system regulation",
        "Integrative coaching",
        "Polyvagal-informed movement",
        "Interoception and embodiment",
        "Grief and life transition support",
        "Restorative and gentle yoga",
        "Breathwork",
        "Mindfulness-based stress reduction",
    ],
    "openingHoursSpecification": [
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "opens": "09:00",
            "closes": "18:00",
        },
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": "Saturday",
            "opens": "09:00",
            "closes": "13:00",
        },
    ],
    "contactPoint": {
        "@type": "ContactPoint",
        "contactType": "Client inquiries",
        "telephone": BIZ["phone_e164"],
        "email": BIZ["email"],
        "areaServed": "US",
        "availableLanguage": "English",
    },
    "hasOfferCatalog": {
        "@type": "OfferCatalog",
        "name": "Services",
        "itemListElement": [
            {
                "@type": "Offer",
                "itemOffered": {
                    "@type": "Service",
                    "name": "Trauma-Informed Yoga",
                    "serviceType": "Trauma-informed yoga instruction",
                    "description": (
                        "Private and small-group yoga built on choice, predictability, and "
                        "invitational language, designed to help the nervous system feel safe "
                        "enough to settle."
                    ),
                    "provider": {"@id": BUSINESS_ID},
                    "areaServed": {"@type": "City", "name": "Colorado Springs"},
                },
            },
            {
                "@type": "Offer",
                "itemOffered": {
                    "@type": "Service",
                    "name": "Somatic Wellness",
                    "serviceType": "Somatic movement and nervous system education",
                    "description": (
                        "Body-based sessions using breath, gentle movement, and interoceptive "
                        "awareness to build capacity for regulation and self-trust."
                    ),
                    "provider": {"@id": BUSINESS_ID},
                    "areaServed": {"@type": "City", "name": "Colorado Springs"},
                },
            },
            {
                "@type": "Offer",
                "itemOffered": {
                    "@type": "Service",
                    "name": "Integrative Coaching",
                    "serviceType": "Integrative wellness coaching",
                    "description": (
                        "Conversation-based coaching that integrates somatic awareness with "
                        "values, direction, and practical next steps through periods of transition."
                    ),
                    "provider": {"@id": BUSINESS_ID},
                    "areaServed": {"@type": "City", "name": "Colorado Springs"},
                },
            },
        ],
    },
}

PERSON = {
    "@context": "https://schema.org",
    "@type": "Person",
    "@id": PERSON_ID,
    "name": "Aleecia Mata",
    "honorificSuffix": "RYT-200",
    "jobTitle": "Certified Trauma-Informed Yoga Instructor & Peer Support Coach",
    "description": (
        "Aleecia Mata is a certified trauma-informed yoga instructor with over a decade of "
        "experience in healthcare and the founder of Art of Liminality in Colorado Springs, "
        "Colorado. She specializes in trauma recovery through mindful posture, breathwork, and "
        "self-regulation strategies, integrates somatic EMDR-informed practice, and is a "
        "certified Peer Support Coach trained in culturally competent care for military and "
        "veteran clients."
    ),
    "worksFor": {"@id": BUSINESS_ID},
    "url": O + "/about.html",
    "telephone": BIZ["phone_e164"],
    "email": BIZ["email"],
    "knowsLanguage": "en-US",
    "knowsAbout": [
        "Trauma-Informed Yoga", "Somatic EMDR", "Peer Support Coaching",
        "Breathwork & Self-Regulation", "Military & Veteran Care",
    ],
    "hasCredential": [
        {
            "@type": "EducationalOccupationalCredential",
            "credentialCategory": "200-Hour Yoga Teacher Training (RYT-200)",
            "recognizedBy": {"@type": "Organization", "name": "Yoga Alliance"},
        },
        {
            "@type": "EducationalOccupationalCredential",
            "credentialCategory": "Certified Trauma-Informed Yoga Instructor",
        },
        {
            "@type": "EducationalOccupationalCredential",
            "credentialCategory": "Certified Peer Support Coach",
        },
    ],
    "workLocation": {
        "@type": "Place",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": BIZ["street"],
            "addressLocality": BIZ["city"],
            "addressRegion": BIZ["region"],
            "postalCode": BIZ["postal"],
            "addressCountry": BIZ["country"],
        },
    },
}

WEBSITE = {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "@id": SITE_ID,
    "url": O + "/",
    "name": "Art of Liminality",
    "description": "Trauma-informed yoga, somatic wellness, and integrative coaching in Colorado Springs, Colorado.",
    "inLanguage": "en-US",
    "publisher": {"@id": BUSINESS_ID},
}


def crumbs(items):
    """items: list of (name, slug-or-None)"""
    out = [{"@type": "ListItem", "position": 1, "name": "Home", "item": O + "/"}]
    for i, (name, slug) in enumerate(items, start=2):
        entry = {"@type": "ListItem", "position": i, "name": name}
        if slug:
            entry["item"] = O + "/" + slug
        out.append(entry)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": out}


def webpage(slug, name, desc, ptype="WebPage"):
    return {
        "@context": "https://schema.org",
        "@type": ptype,
        "@id": O + "/" + ("" if slug == "index.html" else slug) + "#webpage",
        "url": O + "/" + ("" if slug == "index.html" else slug),
        "name": name,
        "description": desc,
        "isPartOf": {"@id": SITE_ID},
        "about": {"@id": BUSINESS_ID},
        "inLanguage": "en-US",
    }


def faqpage(qa):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": O + "/faq.html#faq",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in qa
        ],
    }
