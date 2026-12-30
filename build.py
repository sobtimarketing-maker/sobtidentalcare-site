#!/usr/bin/env python3
"""Builds www.sobtidentalcare.com into _site/.

Plain Python, no dependencies. Run `python3 build.py` and open _site/index.html.
Clinic details (NAP) live in the CLINIC block below and must match the
Google Business Profile exactly.
"""
import html
import json
import shutil
from pathlib import Path

from videos_data import V as VIDEOS, obj as video_obj, card as video_card, JS as VIDEO_JS
from treatment_pages import TREATMENT_PAGES
from general_pages import GENERAL_PAGES, GENERAL_VIDEOS
from appointment_form import APPOINTMENT_FORM
import clinic_blog

ROOT = Path(__file__).parent
OUT = ROOT / "_site"
SITE = "https://www.sobtidentalcare.com"
GA4_ID = "G-LH3PX35WRL"  # Google Analytics 4 measurement ID, same on all 3 clinic sites

# ---- Clinic details: keep identical to the Google Business Profile ----
CLINIC = {
    "name": "Dr Sobti's Dental Care",
    "street": "J 12/26, First Floor, Rajouri Garden",
    "landmark": "Above Rajmandir, Rajouri Garden",
    "locality": "New Delhi",
    "region": "Delhi",
    "postcode": "110027",
    "phone_display": "+91 87449 85976",
    "phone_tel": "+918744985976",
    "wa_display": "+91 80767 77307",
    "wa_tel": "+918076777307",
    "wa_link": "https://wa.me/918076777307",
    "email": "sobticlinic@gmail.com",
    "lat": 28.6407497,
    "lng": 77.120662,
    "maps": "https://maps.google.com/maps?cid=6577991291147149801",
    "review_link": "https://search.google.com/local/writereview?placeid=ChIJf7C_p8MDDTkR6WFwRDq4SVs",
    "rating": "5.0",
    "review_count": 128,
}
ADDRESS_LINE = f'{CLINIC["street"]}, {CLINIC["locality"]}, {CLINIC["region"]} {CLINIC["postcode"]}'
MAP_EMBED = "https://maps.google.com/maps?q=Dr+Sobti%27s+Dental+Care,+J+12/26+Rajouri+Garden,+New+Delhi+110027&z=16&output=embed"
IMPLANTS = "https://dentalimplantsdelhi.com"
UPDATED = "2026-12-09"  # change when facts on the site change; shown to AI search as dateModified
LINKEDIN_PUSHKAR = "https://www.linkedin.com/in/pushkar-sobti-159699200/"
LINKEDIN_CLINIC = "https://www.linkedin.com/company/sobti-dental-clinic/"
SMILE = "https://drparulssobti.com"
SOCIAL = {
    "Google": "https://maps.google.com/maps?cid=6577991291147149801",
    "Instagram": "https://www.instagram.com/sobtidentalcare/",
    "Facebook": "https://www.facebook.com/sobtidentalcare",
    "YouTube": "https://www.youtube.com/@DrSobtiDental",
}
# ---- Brand and branches ----
# One brand, several clinics. Rajouri Garden (CLINIC above) is the main clinic: it owns the home page
# and all marketing. Other branches get their own page at /<slug>.html, built from BRANCHES.
# A branch is only published once its signboard name, own phone and hours are confirmed by Dr,
# and its NAP must match that branch's own Google Business Profile exactly.
BRAND = {
    "name": "Dr Sobti's Dental Care",
    "founding_year": "1982",
    "founding_place": "Vishnu Garden, New Delhi",
    "founder": "Dr Rajesh Sobti",
    "founder_quals": "MBBS, DCH",
    "story": "A family clinic since 1982, when Dr Rajesh Sobti (MBBS, DCH), Dr Pushkar Sobti's father, opened it in Vishnu Garden. Dr Pushkar joined him in 2009 and opened the Rajouri Garden dental clinic in 2024.",
}
CLINIC_AREA = "Rajouri Garden"
CLINIC_OPENED = "2024-10-01"  # opening date on the Rajouri Garden Google profile
CLINIC_DOCTORS = ["dr-pushkar", "dr-parul"]
BRANCHES = [
    {
        "slug": "vishnu-garden",
        "publish": True,
        "area": "Vishnu Garden",
        "name": "Sobti Medical & Dental Clinic",  # signboard name (Dr, 4 Nov 2026)
        "types": ["MedicalClinic", "Dentist"],
        "specialty": ["Pediatric", "Dentistry"],
        "street": "WZ 168, Mangal Bazaar Road, Vishnu Garden",  # as on the branch's Google profile
        "landmark": "",
        "locality": "New Delhi", "region": "Delhi", "postcode": "110018",
        "phone_display": "+91 11 4214 3719", "phone_tel": "+911142143719",  # Vishnu Garden landline (Dr, 4 Nov 2026)
        "hours": [("Monday to Saturday, morning", "Mo-Sa", "09:30", "12:00"),
                  ("Monday to Saturday, evening", "Mo-Sa", "17:30", "19:30")],
        "closed": "Sunday",
        # (doctor, when, based here?). Dr Pushkar and Dr Parul are based at Rajouri Garden and see
        # Vishnu Garden patients by appointment only (Dr, 4 Nov 2026), so they stay out of this branch's schema.
        "doctors": [("dr-rajesh", "Monday to Saturday, 9:30 am to 12 noon and 5:30 pm to 7:30 pm", True),
                    ("dr-pushkar", "By appointment only; based at the Rajouri Garden clinic", False),
                    ("dr-parul", "By appointment only; based at the Rajouri Garden clinic", False)],
        "lat": 28.6451866, "lng": 77.1008765,
        "maps": "https://maps.google.com/maps?cid=4235763968755079234",
        "opened": "1982",
        "about": "The family's first clinic, opened in 1982 by Dr Rajesh Sobti (MBBS, DCH). Dr Pushkar Sobti began practice here in 2009.",
    },
]
LIVE_BRANCHES = [b for b in BRANCHES if b["publish"]]
DAY_NAMES = {"Mo": "Monday", "Tu": "Tuesday", "We": "Wednesday", "Th": "Thursday", "Fr": "Friday", "Sa": "Saturday", "Su": "Sunday"}
DAY_ORDER = list(DAY_NAMES)


def clock(t):
    """'17:30' -> '5:30 pm', '12:00' -> '12 noon'."""
    h, m = map(int, t.split(":"))
    if (h, m) == (12, 0):
        return "12 noon"
    return f"{h % 12 or 12}{':%02d' % m if m else ''} {'am' if h < 12 else 'pm'}"


def day_list(spec):
    """'Mo-Sa' or 'Mo,We,Fr' -> schema.org day names."""
    if "-" in spec:
        a, b = spec.split("-")
        return [DAY_NAMES[d] for d in DAY_ORDER[DAY_ORDER.index(a):DAY_ORDER.index(b) + 1]]
    return [DAY_NAMES[d] for d in spec.split(",")]


FONTS = "https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Manrope:wght@400;500;600;700&display=swap"

# Named links to the main treatment pages, always visible under the header (Dr, 16 Nov 2026).
QUICK_NAV = [
    ("toothache-emergency-dentist-rajouri-garden.html", "Tooth pain? Open 7 days"),  # general dentistry push, 5 Dec 2026
    ("same-day-dental-implants-rajouri-garden.html", "Same-day implants"),
    ("all-on-x-full-mouth-implants-rajouri-garden.html", "All-on-X full mouth"),
    ("implant-crowns-bridges-rajouri-garden.html", "Implant crowns &amp; bridges"),
    ("same-day-dentistry-rajouri-garden.html", "Same-day dentistry"),
]

NAV = [
    ("index.html", "Home"),
    ("about.html", "About us"),
    ("treatments.html", "Treatments"),
    ("reviews.html", "Reviews"),
    ("contact.html", "Contact"),
]

e = html.escape


WA_HELLO = "Hi, I found you on Google."  # lets the front desk log website chats as Google (Dr, 19 Nov 2026)


def wa(text=""):
    from urllib.parse import quote
    msg = f"{WA_HELLO} {text}".strip()
    return f'{CLINIC["wa_link"]}?text={quote(msg)}'


WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.2-.2-.5-.3Z"/></svg>'

# ---------------- Schema ----------------

ORG_ID = f"{SITE}/#organization"


def org_schema():
    org = {
        "@type": "MedicalOrganization",
        "@id": ORG_ID,
        "name": BRAND["name"],
        "url": f"{SITE}/",
        "logo": f"{SITE}/assets/img/logo.png",
        "description": BRAND["story"],
        "foundingDate": BRAND["founding_year"],
        "foundingLocation": {"@type": "Place", "name": BRAND["founding_place"]},
        "email": CLINIC["email"],
        "medicalSpecialty": ["Dentistry"],
        "sameAs": [SOCIAL["Instagram"], SOCIAL["Facebook"], SOCIAL["YouTube"], LINKEDIN_CLINIC],
        "subOrganization": [{"@id": f"{SITE}/#clinic", "name": f"{CLINIC['name']}, {CLINIC_AREA}", "url": f"{SITE}/"}]
        + [{"@id": f"{SITE}/{b['slug']}.html#clinic", "name": f"{b['name']}, {b['area']}", "url": f"{SITE}/{b['slug']}.html"}
           for b in LIVE_BRANCHES],
        "employee": [{"@id": f"{SITE}/#dr-pushkar"}, {"@id": f"{SITE}/#dr-parul"}],
    }
    if BRAND["founder"]:
        org["founder"] = {"@type": "Person", "@id": f"{SITE}/#dr-rajesh", "name": BRAND["founder"], "honorificSuffix": BRAND["founder_quals"],
                          "jobTitle": "Physician"}
    return org


def branch_schema(b):
    node = {
        "@type": b.get("types", "Dentist"),
        "@id": f"{SITE}/{b['slug']}.html#clinic",
        "name": b["name"],
        "url": f"{SITE}/{b['slug']}.html",
        "parentOrganization": {"@id": ORG_ID},
        "telephone": b["phone_tel"],
        "address": {"@type": "PostalAddress", "streetAddress": b["street"], "addressLocality": b["locality"],
                    "addressRegion": b["region"], "postalCode": b["postcode"], "addressCountry": "IN"},
        "hasMap": b["maps"],
        "foundingDate": b["opened"],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": day_list(spec),
                                       "opens": o, "closes": c} for _, spec, o, c in b["hours"]],
        "employee": [{"@id": f"{SITE}/#{d}"} for d, _, here in b["doctors"] if here],
        "medicalSpecialty": b.get("specialty", ["Dentistry"]),
        "sameAs": [b["maps"]],
    }
    if b["lat"]:
        node["geo"] = {"@type": "GeoCoordinates", "latitude": b["lat"], "longitude": b["lng"]}
    return node


def clinic_schema():
    return {
        "@type": "Dentist",
        "@id": f"{SITE}/#clinic",
        "parentOrganization": {"@id": ORG_ID},
        "foundingDate": CLINIC_OPENED,
        "name": CLINIC["name"],
        "url": f"{SITE}/",
        "logo": f"{SITE}/assets/img/logo.png",
        "image": [f"{SITE}/assets/img/clinic-reception-waiting.jpg", f"{SITE}/assets/img/clinic-treatment-room.jpg", f"{SITE}/assets/img/clinic-treatment-room-3.jpg"],
        "description": "Dental clinic in Rajouri Garden, West Delhi, led by implantologist Dr Pushkar Sobti and aesthetic dentist Dr Parul Sharma Sobti. Implants, cosmetic dentistry and family dental care with in-house CBCT and lab.",
        "telephone": "+91-87449-85976",
        "email": CLINIC["email"],
        "priceRange": "₹₹",
        "currenciesAccepted": "INR",
        "paymentAccepted": "Cash, Credit Card, Bank Transfer",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": CLINIC["street"],
            "addressLocality": CLINIC["locality"],
            "addressRegion": CLINIC["region"],
            "postalCode": CLINIC["postcode"],
            "addressCountry": "IN",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": CLINIC["lat"], "longitude": CLINIC["lng"]},
        "hasMap": CLINIC["maps"],
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "10:00", "closes": "19:00",
        }],
        "contactPoint": [
            {"@type": "ContactPoint", "telephone": "+91-87449-85976", "contactType": "customer service", "areaServed": "IN", "availableLanguage": ["English", "Hindi"]},
            {"@type": "ContactPoint", "telephone": "+91-80767-77307", "contactType": "reservations", "description": "WhatsApp", "availableLanguage": ["English", "Hindi"]},
        ],
        "areaServed": ["Rajouri Garden", "Punjabi Bagh", "Tagore Garden", "Subhash Nagar", "Ramesh Nagar", "Tilak Nagar", "Janakpuri", "Vikaspuri", "Paschim Vihar", "Naraina", "Kirti Nagar", "Moti Nagar", "Patel Nagar", "Rajinder Nagar", "Pitampura", "Netaji Subhash Place", "West Delhi"],
        "medicalSpecialty": ["Dentistry"],
        "isAcceptingNewPatients": True,
        "knowsLanguage": ["English", "Hindi"],
        "knowsAbout": ["Dental implants", "All-on-4 and All-on-X full mouth implants", "CBCT 3D dental scanning",
                       "Veneers", "Teeth whitening", "Smile design", "Root canal treatment", "Zirconia and E-max crowns",
                       "Children's dentistry", "Emergency dental care"],
        "makesOffer": [offer(n, price, unit) for n, price, unit in PRICES],
        "employee": [{"@id": f"{SITE}/#{d}"} for d in CLINIC_DOCTORS],
        "sameAs": [CLINIC["maps"], SOCIAL["Instagram"], SOCIAL["Facebook"], SOCIAL["YouTube"], LINKEDIN_CLINIC],
        # hasOfferCatalog, not availableService: availableService is only valid on MedicalClinic/Hospital/Physician,
        # so Semrush Site Audit flagged it as invalid on every page (11 Nov 2026).
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Dental treatments", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "MedicalProcedure", "name": n}} for n in [
            "Dental implants", "Full mouth dental implants (All-on-4 / All-on-X)", "Veneers", "Teeth whitening",
            "Smile makeover", "Root canal treatment", "Dental crowns and bridges", "Braces", "Clear aligners",
            "Teeth cleaning (air polishing)", "Wisdom tooth removal", "Dentures", "Children's dentistry", "Emergency dental care"]]},
    }


PRICES = [
    # (service, starting price in INR, unit). Only prices already published on the clinic's sites.
    ("In-clinic dental consultation with examination", 700, None),
    ("Single dental implant with crown", 35000, None),
    ("All-on-X full arch dental implants (All-on-4 or All-on-6)", 200000, "per jaw"),
    ("Veneers", 10000, "per tooth"),
    ("Teeth whitening", 8000, None),
    ("Zirconia crown", 8000, "per tooth"),
    ("E-max crown", 10000, "per tooth"),
]


def inr(n):
    """Indian digit grouping: 300000 -> 3,00,000."""
    t = str(n)
    if len(t) <= 3:
        return t
    head, tail = t[:-3], t[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    return ",".join([head, *parts, tail]) if head else ",".join([*parts, tail])


def offer(name, price, unit):
    return {"@type": "Offer", "itemOffered": {"@type": "MedicalProcedure", "name": name},
            "priceSpecification": {"@type": "PriceSpecification", "minPrice": price, "priceCurrency": "INR",
                                   **({"description": f"From ₹{inr(price)} {unit}"} if unit else {})}}


def work_locations(doc):
    """The clinic(s) a doctor works at: Rajouri Garden plus any published branch that lists them."""
    locs = [{"@id": f"{SITE}/#clinic"}] if doc in CLINIC_DOCTORS else []
    return locs + [{"@id": f"{SITE}/{b['slug']}.html#clinic"} for b in LIVE_BRANCHES if any(d == doc and here for d, _, here in b["doctors"])]


def doctor_schema():
    return [
        {"@type": "Person", "@id": f"{SITE}/#dr-pushkar", "name": "Dr Pushkar Sobti",
         "jobTitle": "Implantologist", "honorificSuffix": "BDS, MDS",
         "identifier": {"@type": "PropertyValue", "propertyID": "Dental Council registration", "value": "A-7647"},
         "image": f"{SITE}/assets/img/dr-pushkar-sobti-portrait.jpg",
         "worksFor": {"@id": ORG_ID}, "workLocation": work_locations("dr-pushkar"), "url": f"{IMPLANTS}/",
         "sameAs": [f"{IMPLANTS}/", LINKEDIN_PUSHKAR],
         "alumniOf": {"@type": "CollegeOrUniversity", "name": "UCAM Universidad Católica San Antonio de Murcia"},
         "description": "Implantologist at Dr Sobti's Dental Care, Rajouri Garden. In practice since 2009, more than 5,000 implants placed, focused on All-on-X full-arch implants planned on CBCT with guided surgery.",
         "knowsAbout": ["Dental implants", "All-on-X full-arch implants", "Guided implant surgery", "Bone grafting"],
         "knowsLanguage": ["English", "Hindi"]},
        {"@type": "Person", "@id": f"{SITE}/#dr-parul", "name": "Dr Parul Sharma Sobti",
         "jobTitle": "Aesthetic dentist", "honorificSuffix": "BDS",
         "identifier": {"@type": "PropertyValue", "propertyID": "Dental Council registration", "value": "A-8604"},
         "image": f"{SITE}/assets/img/dr-parul-sharma-sobti.jpg",
         "worksFor": {"@id": ORG_ID}, "workLocation": work_locations("dr-parul"), "url": f"{SMILE}/", "sameAs": [f"{SMILE}/"],
         "description": "Aesthetic dentist at Dr Sobti's Dental Care, Rajouri Garden: veneers, whitening, smile makeovers and everyday dentistry.",
         "knowsAbout": ["Smile design", "Veneers", "Teeth whitening", "Cosmetic dentistry"],
         "knowsLanguage": ["English", "Hindi"]},
    ]


def website_schema():
    return {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": CLINIC["name"],
            "publisher": {"@id": ORG_ID}, "inLanguage": "en-IN"}


def crumbs_schema(path, name):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": f"{SITE}/{path}"}]}


def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


# ---------------- Layout ----------------

def layout(path, title, desc, body, current, extra_ld=(), og_image="assets/img/share.jpg"):
    canonical = f"{SITE}/" if path == "index.html" else f"{SITE}/{path[:-10] if path.endswith('/index.html') else path}"
    webpage = {"@type": "WebPage", "@id": f"{canonical}#webpage", "url": canonical, "name": title, "description": desc,
               "isPartOf": {"@id": f"{SITE}/#website"},
               "about": {"@id": next((n["@id"] for n in extra_ld if n.get("@type") == "Dentist"), f"{SITE}/#clinic")},
               "inLanguage": "en-IN", "dateModified": UPDATED}
    graph = [org_schema(), clinic_schema(), *doctor_schema(), website_schema(), webpage, *extra_ld]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    quick = "".join(
        f'<a href="/{href}"{" aria-current=\"page\"" if href == path else ""}>{label}</a>' for href, label in QUICK_NAV)
    nav = "".join(
        f'<a href="{"/" if href == "index.html" else "/" + href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a>' for href, label in NAV)
    return f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#1e4ea2">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(CLINIC['name'])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/{og_image}">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/assets/img/favicon.png">
<link rel="apple-touch-icon" href="/assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{ld}</script>
<!-- Google Analytics 4: counts website visits (property "Dr Sobti's Dental Care") -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA4_ID}');</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">
  <span class="addr">{e(CLINIC['street'])}, New Delhi 110027 · Open all 7 days, 10 am to 7 pm</span>
  <span>Call <a href="tel:{CLINIC['phone_tel']}" data-track="call">{CLINIC['phone_display']}</a> · WhatsApp <a href="{wa()}" data-track="whatsapp">{CLINIC['wa_display']}</a></span>
</div></div>
<header class="site"><div class="wrap">
  <a class="brand" href="/" aria-label="{e(CLINIC['name'])}, home"><img src="/assets/img/logo.png" alt="{e(CLINIC['name'])}" width="560" height="167"></a>
  <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="main" id="nav" aria-label="Main">{nav}</nav>
  <a class="btn" href="/booking.html">Book a visit</a>
</div>
<nav class="quick" aria-label="Popular treatments"><div class="wrap">{quick}</div></nav>
</header>
<main id="main">
{body}
</main>
<footer class="site"><div class="wrap">
  <div class="cols">
    <div>
      <span class="flogo"><img src="/assets/img/logo.png" alt="{e(CLINIC['name'])}" width="560" height="167" loading="lazy"></span>
      <p><strong style="color:#fff">{e(CLINIC['name'])}</strong><br>{e(CLINIC['street'])}<br>{e(CLINIC['locality'])}, {e(CLINIC['region'])} {CLINIC['postcode']}<br><span class="muted" style="color:#9fb0cf">{e(CLINIC['landmark'])}</span></p>
      <p>Phone <a href="tel:{CLINIC['phone_tel']}" data-track="call">{CLINIC['phone_display']}</a><br>WhatsApp <a href="{wa()}" data-track="whatsapp">{CLINIC['wa_display']}</a><br><a href="mailto:{CLINIC['email']}">{CLINIC['email']}</a><br>Open all 7 days, 10 am to 7 pm</p>
    </div>
    <div><h3>Clinic</h3><ul>
      <li><a href="/">Dental clinic in Rajouri Garden</a></li>
      <li><a href="/about.html">About the clinic</a></li>
      <li><a href="/about.html#doctors">Our dentists</a></li>
      <li><a href="/reviews.html">Patient reviews</a></li>
      <li><a href="/contact.html">Timings and directions</a></li>
      <li><a href="/faq.html">Clinic facts and FAQ</a></li>
      <li><a href="/dentist-west-delhi.html">Dentist in West Delhi</a></li>
      {'<li><a href="/clinics.html">Our clinics</a></li>' if LIVE_BRANCHES else ''}
      <li><a href="/blog/">From the clinic (blog)</a></li>
      <li><a href="/booking.html">Book an appointment</a></li>
    </ul></div>
    <div><h3>Treatments</h3><ul>
      <li><a href="{IMPLANTS}/">Dental implants in Delhi</a></li>
      <li><a href="{IMPLANTS}/dental-implant-cost-delhi/">Implant cost in Delhi</a></li>
      <li><a href="{SMILE}/veneers.html">Veneers</a></li>
      <li><a href="{SMILE}/teeth-whitening-cost-delhi.html">Teeth whitening</a></li>
      <li><a href="/root-canal-cost-delhi.html">Root canal</a></li>
      <li><a href="/teeth-cleaning-cost-delhi.html">Cleaning and air polishing</a></li>
      <li><a href="/kids-dentist-delhi.html">Children's dentistry</a></li>
      <li><a href="/treatments.html">All treatments</a></li>
    </ul></div>
    <div><h3>Our websites</h3><ul>
      <li><a href="{IMPLANTS}/">dentalimplantsdelhi.com</a><br><small>Dr Pushkar Sobti, implants</small></li>
      <li><a href="{SMILE}/">drparulssobti.com</a><br><small>Dr Parul Sharma Sobti, smile design</small></li>
      <li><a href="{SOCIAL['Google']}" rel="noopener">Google</a> · <a href="{SOCIAL['Instagram']}" rel="noopener">Instagram</a> · <a href="{SOCIAL['Facebook']}" rel="noopener">Facebook</a> · <a href="{SOCIAL['YouTube']}" rel="noopener">YouTube</a> · <a href="{LINKEDIN_CLINIC}" rel="noopener">LinkedIn</a> · <a href="/videos.html">Videos</a></li>
    </ul></div>
  </div>
  <div class="legal"><span>© 2026 {e(CLINIC['name'])}, Rajouri Garden, New Delhi.</span><span>Information on this site is general and is not a diagnosis. Treatment is planned after an examination. <a href="/privacy-policy.html">Privacy policy</a></span></div>
</div></footer>
<a class="wa-float" href="{wa('I would like to book an appointment at Dr Sobti' + chr(39) + 's Dental Care.')}" data-track="whatsapp" aria-label="Chat on WhatsApp">{WA_ICON}<span>WhatsApp us</span></a>
<script>
(function(){{var b=document.querySelector('.menu-btn'),n=document.getElementById('nav');if(b&&n)b.addEventListener('click',function(){{var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
document.addEventListener('click',function(ev){{var a=ev.target.closest&&ev.target.closest('[data-track]');if(a&&window.gtag)gtag('event',a.getAttribute('data-track')+'_click',{{link_url:a.href}})}});}})();
</script>
<script src="/assets/ad-visitor.js" defer></script>
<script src="/assets/wa-form.js" defer></script>
</body>
</html>
"""


def pagehead(title, crumb, lead=""):
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f"""<section class="pagehead"><div class="wrap">
  <div class="crumbs"><a href="/">Home</a> › {e(crumb)}</div>
  <h1>{title}</h1>{lead_html}
</div></section>"""


def stars(n=5):
    return '<span aria-label="5 out of 5 stars">' + "★" * n + "</span>"


# ---------------- Content ----------------

TREATMENT_GROUPS = [
    {
        "cls": "", "title": "Dental implants", "who": "Dr Pushkar Sobti",
        "intro": "Fixed teeth for one gap or a whole jaw, planned in 3D on our own CBCT scanner.",
        "items": [
            ("Dental implants in Delhi", f"{IMPLANTS}/", "Dr Pushkar Sobti"),
            ("Single tooth implant in Delhi", f"{IMPLANTS}/dental-implant-cost-delhi/", ""),
            ("Dental implant cost in Delhi", f"{IMPLANTS}/dental-implant-cost-delhi/", "prices"),
            ("All-on-X full mouth implants", "/all-on-x-full-mouth-implants-rajouri-garden.html", "with case photos"),
            ("Same-day dental implants", "/same-day-dental-implants-rajouri-garden.html", ""),
            ("Implant crowns, bridges and full-arch teeth", "/implant-crowns-bridges-rajouri-garden.html", ""),
            ("Basal implants", f"{IMPLANTS}/basal-implants-delhi/", ""),
            ("Bone grafting and sinus lift", f"{IMPLANTS}/bone-grafting-for-dental-implants-delhi/", ""),
            ("Implant consultation: what happens", f"{IMPLANTS}/blog/dental-implant-consultation/", "guide"),
        ],
        "more": (f"{IMPLANTS}/", "dentalimplantsdelhi.com"),
    },
    {
        "cls": "gold", "title": "Smile design and cosmetic", "who": "Dr Parul Sharma Sobti",
        "intro": "Changes to colour, shape and line of the smile, planned around your face before anything is done.",
        "items": [
            ("Veneers in Delhi", f"{SMILE}/veneers.html", "from ₹10,000 per tooth"),
            ("Teeth whitening cost in Delhi", f"{SMILE}/teeth-whitening-cost-delhi.html", "from ₹8,000"),
            ("Smile makeover", f"{SMILE}/smile-makeover-delhi.html", "case by case"),
            ("Composite bonding", f"{SMILE}/treatments.html", ""),
        ],
        "more": (f"{SMILE}/", "drparulssobti.com"),
    },
    {
        "cls": "teal", "title": "Everyday dental care", "who": "Both doctors and the team",
        "intro": "Check-ups, pain relief and repairs for the whole family, including children.",
        "items": [
            ("Teeth cleaning and air polishing", "/teeth-cleaning-cost-delhi.html", ""),
            ("Crowns and caps (zirconia, E-max)", "/dental-crown-cost-delhi.html", ""),
            ("Zirconia crowns", "/zirconia-crowns-delhi.html", "made in our lab"),
            ("Dental bridges", "/dental-bridge-delhi.html", ""),
            ("Same-day crowns and one-visit treatments", "/same-day-dentistry-rajouri-garden.html", ""),
            ("Root canal, single sitting and microscopic", "/root-canal-cost-delhi.html", ""),
            ("Children's dentistry", "/kids-dentist-delhi.html", ""),
            ("Braces: metal, ceramic, self-ligating", "/braces-cost-delhi.html", ""),
            ("Clear aligners (invisible braces)", "/clear-aligners-cost-delhi.html", ""),
            ("Wisdom tooth removal", "/wisdom-tooth-removal-cost-delhi.html", "Dr Pushkar Sobti"),
            ("TMJ and jaw pain", "/tmj-jaw-pain-treatment-delhi.html", "night guards, splints"),
            ("Tooth pain and dental emergencies", "/toothache-emergency-dentist-rajouri-garden.html", "open 7 days"),
            ("Tooth-coloured fillings", "/tooth-filling-rajouri-garden.html", ""),
            ("Tooth extraction", "/tooth-extraction-rajouri-garden.html", ""),
            ("Gum treatment", "/gum-treatment-rajouri-garden.html", "bleeding, swollen gums"),
            ("Dentures", "/dentures-rajouri-garden.html", "full, partial, repairs"),
        ],
        "more": ("/booking.html", "Book a check-up"),
    },
]


def treatment_groups_html(full=False):
    out = []
    for g in TREATMENT_GROUPS:
        lis = []
        for name, href, note in g["items"]:
            small = f" <small>{e(note)}</small>" if note else ""
            ext = "" if href.startswith("/") else ' rel="noopener"'
            lis.append(f'<li><a href="{href}"{ext}><span>{e(name)}{small}</span></a></li>')
        more_href, more_label = g["more"]
        foot = (f'Led by {e(g["who"])}. Full details on <a href="{more_href}">{e(more_label)}</a>.'
                if not more_href.startswith("/") else f'Led by {e(g["who"])}. <a href="{more_href}">{e(more_label)}</a>.')
        out.append(f"""<article class="tgroup {g['cls']}">
  <header><h3>{e(g['title'])}</h3><p>{e(g['intro'])}</p></header>
  <ul>{''.join(lis)}</ul>
  <footer>{foot}</footer>
</article>""")
    return f'<div class="grid g3">{"".join(out)}</div>'


REVIEWS = [
    # (name, treatment, words, source). Quoted word for word from Google and Practo, shortened only where marked "…".
    ("Ravi G.", "Root canal and crown", "My Root Canal Treatment (RCT) was completed in a single sitting, and the crown was also prepared in-house and fitted on the same day. I am extremely happy and fully satisfied with the treatment.", "rg"),
    ("Nidhi G.", "Implant consultation", "I walked into the clinic feeling nervous, but I walked out smiling… Another thing I loved was that all the advanced dental imaging, including CBCT, is available within the clinic itself.", "rg"),
    ("Puran Chand K.", "Implants", "Though I am myself a Doctor and close to five decades in Medicine… Everything is so precise… as in house CBCT scan as well as inhouse implant lab. I can recommend to all my patients as well as fellow Doctors.", "rg"),
    ("Geet K.", "Wisdom tooth removal", "He was very professional, patient, and explained the entire procedure clearly, which made me feel comfortable and confident throughout the treatment. The surgery was handled smoothly, and the post-surgery guidance and care were excellent.", "rg"),
    ("Kiran N.", "Long-time patient", "I've been visiting Dr. Pushkar Sobti for almost two decades, and he has always been my go-to dentist. He is warm, patient and genuinely caring, and makes every visit feel comfortable and easy.", "rg"),
    ("Raghunandan K.", "Treatment for his son", "The clinic is neat, clean, and well-maintained. The entire procedure was handled very softly and gently. The doctor and staff were patient, caring, and made sure my son felt at ease throughout the treatment.", "rg"),
    ("Shaurya D.", "Root canal", "She and her team explained the procedure to me exceptionally well and gave me clarity, I would recommend this place to anyone looking for dental care.", "rg"),
    ("Sunita M.", "Implants", "I have been getting all my dental treatments done from them for 8 years now and recently got implants done from Dr Sobti's Dental Care, painless procedure throughout, very kind and patient doctors.", "rg"),
    ("Rohit K.", "CBCT consultation", "The doctor examined my condition, explained the findings of my CBCT scan, and discussed the possible treatment options in detail. The front desk receptionist was also professional, polite, and helpful.", "rg"),
    ("Jaspreet S.", "Air polishing cleaning", "The air polishing cleaning procedure was entirely pain free handled gently. The doctor and staff explained things in detail.", "rg"),
    ("Mona T.", "Dental implant", "Went in with lot of apprehension for tooth implant… but had an amazing experience with super supportive staff and thoroughly professional doctor.", "rg"),
    ("Ekta A.", "General care", "You don't get the usual feeling of being at a dentist's clinic—it has a very calm and relaxing atmosphere. The doctors are highly skilled, professional and make you feel completely at ease.", "rg"),
    ("Shobhit K.", "Fillings and root canal", "I have had the privilege to get treated by Both, Dr. Parul & Dr. Pushkar. I had minor fillings and a Root Canal Treatment, both of which were taken care with utmost care. All appointments were on time…", "vg"),
    ("Ishmeet K.", "Treatment for her daughter", "I had a great experience with Dr Sobti. Actually I should say he is amazing doctor because the way he handle my daughter during treatment . He is friendly and make patient so comfortable while treating.", "vg"),
    ("Soumyajit C.", "Treatment while travelling", "It is very neat and clean with professional staff. The treatment quality is extremely high… I had limited time because of travel and they did my work in time.", "vg"),
    ("Seema S.", "Long-time patient", "I have been receiving treatment at Sobti Dental Care, Rajouri garden from Dr. Pushkar Sobti and Dr Parul Sobti since many years . Both doctors are very professional dentist and along with experienced staff… Highly meticulous and great quality of work.", "practo"),
    ("Dhirendra S.", "Tooth pain", "I had severe pain in my tooth. The doctor not only explained me the treatment thoroughly but also answered all my queries patiently. My treatment was painless n smooth. The clinic is hygienic and the staff is friendly too.", "practo"),
    ("Anju G.", "Scaling and filling", "I'm thoroughly impressed with Dr. Sobti's Dental Care all the staff here is friendly professional and made me feel at ease throughout my entire visit to Dr. Parul Sharma . I have got my scaling and filling done here smoothly and comfortably.", "practo"),
]


PRACTO = "https://www.practo.com/delhi/clinic/sobti-dental-clinic-vishnu-garden/reviews"
REVIEW_SOURCES = {
    "rg": "Google review, Rajouri Garden",
    "vg": "Google review, Vishnu Garden clinic",
    "practo": "Practo patient story",
}


def review_cards(items):
    return "".join(f"""<article class="review"><div class="stars">{stars()}</div>
<blockquote>“{e(text)}”</blockquote><cite>{e(name)}<small>{e(what)} · {REVIEW_SOURCES[src]}</small></cite></article>""" for name, what, text, src in items)


PHOTOS = [
    ("clinic-reception-waiting.jpg", "Reception and waiting area"),
    ("clinic-treatment-room.jpg", "Treatment room, Rajouri Garden"),
    ("clinic-treatment-room-blue.jpg", "Treatment room with dental microscope"),
    ("clinic-treatment-room-3.jpg", "Treatment room, wide view"),
    ("clinic-treatment-room-2.jpg", "Second treatment room"),
    ("clinic-lounge-certificates.jpg", "Patient lounge"),
    ("clinic-lounge-sofa.jpg", "Waiting lounge"),
    ("clinic-cbct-scanner.jpg", "CBCT 3D scanner"),
    ("clinic-dental-lab.jpg", "In-house lab"),
]

LAB_WORK = [
    ("lab-full-arch-implant-bridge.jpg", "Full-arch implant bridge on a titanium framework"),
    ("lab-implant-bridge.jpg", "Implant bridge on its implant analogues"),
    ("lab-zirconia-bridge.jpg", "Zirconia bridge, milled in-house"),
    ("lab-veneers-on-model.jpg", "Veneers on the patient's model"),
    ("lab-smile-design-mock-up.jpg", "Smile design mock-up on a printed model"),
    ("lab-full-arch-teeth.jpg", "Full-arch teeth, finished in our lab"),
    ("lab-full-arch-bridge-try-in.jpg", "Full-arch bridge beside its clear try-in"),
    ("lab-clear-aligner.jpg", "Clear aligner"),
    ("lab-zirconia-molar-bridge.jpg", "Zirconia molar bridge"),
    ("lab-front-implant-bridge.jpg", "Front implant bridge with pink gum"),
    ("lab-implant-overdenture.jpg", "Implant-supported denture on bar attachments"),
    ("lab-front-teeth-bridge.jpg", "Front teeth bridge, hand-finished"),
    ("lab-crowns-on-printed-model.jpg", "Crowns on a 3D-printed model"),
    ("lab-full-arch-try-in.jpg", "Full-arch try-in before the final teeth"),
]


def photo_grid(items):
    return '<div class="photos">' + "".join(
        f'<figure><img src="/assets/img/{f}" alt="{e(c)}" width="1200" height="900" loading="lazy"><figcaption>{e(c)}</figcaption></figure>'
        for f, c in items) + "</div>"


def doctors_html():
    return f"""<div class="grid g2">
  <article class="card doc" id="dr-pushkar">
    <img class="pic" src="/assets/img/dr-pushkar-sobti-portrait.jpg" alt="Dr Pushkar Sobti, implantologist" width="800" height="1000" loading="lazy">
    <div>
      <h3>Dr Pushkar Sobti</h3>
      <div class="role">Implantologist · Full mouth rehabilitation</div>
      <p>Dr Pushkar heads implant work at the clinic, from a single missing tooth to fixed teeth for a whole jaw on four to six implants. He has placed more than 5,000 implants since he began practice in 2009, and plans each case on the clinic's own CBCT scan with guided surgery.</p>
      <p class="quals">BDS, MDS, PG in Oral Implantology (UCAM) · Dental Council reg. A-7647</p>
      <p><a href="{IMPLANTS}/">His implant website →</a></p>
    </div>
  </article>
  <article class="card doc" id="dr-parul">
    <img class="pic" src="/assets/img/dr-parul-sharma-sobti.jpg" alt="Dr Parul Sharma Sobti, aesthetic dentist" width="800" height="1000" loading="lazy">
    <div>
      <h3>Dr Parul Sharma Sobti</h3>
      <div class="role">Aesthetic dentist · Smile design</div>
      <p>Dr Parul looks after cosmetic and everyday dentistry: veneers, whitening, bonding and smile makeovers, along with root canals, crowns and gentle cleanings. Patients often mention how clearly she explains a treatment before starting it.</p>
      <p class="quals">BDS · Digital Smile Design · Dental Council reg. A-8604</p>
      <p><a href="{SMILE}/">Her smile design website →</a></p>
    </div>
  </article>
</div>"""


def visit_html():
    return f"""<div class="visit">
  <div>
    <dl class="info">
      <div><dt>Address</dt><dd><strong>{e(CLINIC['name'])}</strong><br>{e(CLINIC['street'])}<br>{e(CLINIC['locality'])}, {e(CLINIC['region'])} {CLINIC['postcode']}<br><span class="muted">{e(CLINIC['landmark'])}</span></dd></div>
      <div><dt>Phone</dt><dd><a href="tel:{CLINIC['phone_tel']}" data-track="call">{CLINIC['phone_display']}</a></dd></div>
      <div><dt>WhatsApp</dt><dd><a href="{wa()}" data-track="whatsapp">{CLINIC['wa_display']}</a></dd></div>
      <div><dt>Timings</dt><dd><table class="hours"><tbody>
        <tr><td>Monday to Saturday</td><td>10:00 am – 7:00 pm</td></tr>
        <tr><td>Sunday</td><td>10:00 am – 7:00 pm</td></tr>
      </tbody></table><p class="muted" style="margin:8px 0 0;font-size:.92rem">Dr Pushkar Sobti and Dr Parul Sharma Sobti see patients by prior appointment only. Please call or WhatsApp to book a time.</p></dd></div>
    </dl>
    <p style="margin-top:22px" class="actions"><a class="btn" href="{CLINIC['maps']}" rel="noopener">Get directions</a> <a class="btn ghost" href="/booking.html">Book a visit</a></p>
  </div>
  <iframe class="map" src="{MAP_EMBED}" title="Map to Dr Sobti's Dental Care, Rajouri Garden" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
</div>"""


def social_buttons():
    labels = {"Google": "Google reviews", "Instagram": "Instagram", "Facebook": "Facebook", "YouTube": "YouTube"}
    return "".join(f'<a class="btn ghost" href="{SOCIAL[k]}" rel="noopener">{v}</a>' for k, v in labels.items())


def cta_band():
    return f"""<section><div class="wrap"><div class="cta">
  <div><h2>Not sure what you need?</h2><p>Message us on WhatsApp or call the clinic, or book an in-clinic consultation (₹700) with an examination and a written plan.</p></div>
  <div class="actions"><a class="btn gold" href="{wa('I would like to ask about my teeth.')}" data-track="whatsapp">WhatsApp {CLINIC['wa_display']}</a><a class="btn light" href="tel:{CLINIC['phone_tel']}" data-track="call">Call {CLINIC['phone_display']}</a></div>
</div></div></section>"""


HOME_FAQ = [
    ("Where is Dr Sobti's Dental Care?", "On the first floor of J 12/26, Rajouri Garden, New Delhi 110027, above Rajmandir. It is a short walk from Rajouri Garden metro station and easy to reach from Punjabi Bagh, Tagore Garden, Subhash Nagar and Janakpuri."),
    ("What are the clinic timings?", "The clinic is open all seven days, Monday to Sunday, from 10 am to 7 pm. Dr Pushkar Sobti and Dr Parul Sharma Sobti see patients by prior appointment only, so please call or WhatsApp to book a time."),
    ("How much is a consultation?", "An in-clinic consultation with an examination is ₹700. You can message or call the clinic first with any questions."),
    ("Do you place dental implants at the clinic?", "Yes. Dr Pushkar Sobti places implants at the clinic, from single teeth to full mouth implants, planned on the clinic's own CBCT 3D scanner."),
    ("Is the clinic open on Sunday?", "Yes. Dr Sobti's Dental Care in Rajouri Garden is open on Sundays too, 10 am to 7 pm, which helps patients from across West Delhi who cannot come on weekdays."),
    ("Which areas do your patients come from?", "Mostly West Delhi: Rajouri Garden, Punjabi Bagh, Tagore Garden, Subhash Nagar, Ramesh Nagar, Tilak Nagar, Janakpuri, Vikaspuri and Paschim Vihar. Implant patients also travel from elsewhere in Delhi NCR and from abroad."),
    ("Can I see a dentist today for tooth pain?", "Call 87449 85976 or WhatsApp 80767 77307 before you come. The clinic is open every day from 10 am to 7 pm, and the front desk tries to fit in anyone in pain the same day."),
    ("Do you treat children?", "Yes. The clinic sees patients of all ages, including children, for check-ups, fillings and other routine care."),
    ("Who places dental implants at Dr Sobti's Dental Care?", "Dr Pushkar Sobti (BDS, MDS, PG in Oral Implantology, UCAM), who has placed more than 5,000 implants since 2009. A single implant with crown starts from ₹35,000 and All-on-X (All-on-4 or All-on-6) from ₹2,00,000 per jaw; the exact price follows a CBCT scan."),
    ("How do patients rate the clinic?", f"Dr Sobti's Dental Care in Rajouri Garden is rated {CLINIC['rating']} out of 5 from {CLINIC['review_count']} Google reviews. Patients most often mention the in-house CBCT scan and lab, clear explanations before treatment and painless procedures."),
]


def page_home():
    facts = """<div class="facts">
  <div><b>5,000+</b><span>implants placed</span></div>
  <div><b>Since 2009</b><span>in practice</span></div>
  <div><b>CBCT + lab</b><span>under one roof</span></div>
  <div><b>7 days</b><span>10 am to 7 pm</span></div>
</div>"""
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in HOME_FAQ)
    return f"""<section class="hero"><div class="wrap">
  <div>
    <div class="eyebrow">Dr Sobti's Dental Care · family practice since 1982</div>
    <h1>Dentist and dental clinic in Rajouri Garden, <em>West Delhi</em></h1>
    <p class="lead">Dr Sobti's Dental Care is a family-run dental clinic in Rajouri Garden, J 12/26 above Rajmandir, open all seven days. Come to us for a check-up, tooth pain, fillings, root canals, cleaning and children's teeth, as well as implants with Dr Pushkar Sobti and smile design with Dr Parul Sharma Sobti. Your dentist explains every step before treatment begins, with 3D scanning and our own dental lab in the same building.</p>
    <div class="actions"><a class="btn" href="#appointment">Book an appointment</a><a class="btn ghost" href="tel:{CLINIC['phone_tel']}" data-track="call">Call {CLINIC['phone_display']}</a></div>
    {facts}
  </div>
  <div class="photo">
    <img src="/assets/img/clinic-reception-waiting.jpg" alt="Reception and waiting area at Dr Sobti's Dental Care, Rajouri Garden" width="1280" height="720" fetchpriority="high">
    <a class="badge" href="/reviews.html" style="text-decoration:none"><b>{CLINIC['rating']}</b><div><div class="stars">★★★★★</div><small>{CLINIC['review_count']} Google reviews</small></div></a>
  </div>
</div></section>

{APPOINTMENT_FORM}
<section class="tint" id="today"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Need a dentist soon?</div><h2>Tooth pain, a broken tooth or a check-up</h2>
  <p class="lead">Open every day, Sunday included, 10 am to 7 pm. If you are in pain, call before you come and we will try to see you the same day.</p></div>
  <div class="grid g3">
    <a class="card" href="/toothache-emergency-dentist-rajouri-garden.html"><h3>Tooth pain or swelling</h3><p class="muted">Toothache, a swollen gum, a broken tooth or a cap that came off.</p></a>
    <a class="card" href="/root-canal-cost-delhi.html"><h3>Root canal</h3><p class="muted">Done under a microscope, often in a single sitting.</p></a>
    <a class="card" href="/tooth-filling-rajouri-garden.html"><h3>Fillings</h3><p class="muted">Tooth-coloured fillings, usually in one short visit.</p></a>
    <a class="card" href="/teeth-cleaning-cost-delhi.html"><h3>Cleaning</h3><p class="muted">Scaling and air polishing for tartar and tea or coffee stains.</p></a>
    <a class="card" href="/kids-dentist-delhi.html"><h3>Children</h3><p class="muted">Gentle first visits, fillings for milk teeth, laughing gas if nervous.</p></a>
    <a class="card" href="/tooth-extraction-rajouri-garden.html"><h3>Extractions</h3><p class="muted">Only when a tooth can't be saved, done gently.</p></a>
  </div>
  <p class="actions" style="margin-top:22px"><a class="btn" href="tel:{CLINIC['phone_tel']}" data-track="call">Call {CLINIC['phone_display']}</a><a class="btn ghost" href="{wa('I have a problem with my tooth.')}" data-track="whatsapp">WhatsApp {CLINIC['wa_display']}</a></p>
</div></section>

<section id="treatments"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Treatments</div><h2>Three kinds of care, one clinic</h2>
  <p class="lead">Each doctor writes in depth about their own work on a separate website. Pick a treatment below to read about it, with prices where we publish them.</p></div>
  {treatment_groups_html()}
  <p style="margin-top:24px"><a href="/treatments.html">See the full treatment list →</a></p>
</div></section>

<section class="tint" id="doctors"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Your dentists</div><h2>Two doctors, one plan for your mouth</h2>
  <p class="lead">Implant and cosmetic cases are often planned by both doctors together, so the teeth that go on an implant also look right in your smile.</p></div>
  {doctors_html()}
</div></section>

<section><div class="wrap">
  <div class="section-head"><div class="eyebrow">Inside the clinic</div><h2>Diagnosis, planning and lab work in one place</h2>
  <p class="lead">Scans, crowns and treatment all happen on the same floor in Rajouri Garden. That saves you trips to outside imaging centres and labs, and lets some treatments finish in fewer visits.</p></div>
  {photo_grid(PHOTOS[:4])}
  <p style="margin-top:22px"><a href="/about.html#clinic">See more of the clinic →</a></p>
</div></section>

<section class="tint"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Reviews</div><h2>Rated {CLINIC['rating']} by {CLINIC['review_count']} patients on Google</h2></div>
  <div class="grid g3">{review_cards(REVIEWS[:3])}</div>
  <p style="margin-top:24px" class="actions"><a class="btn ghost" href="/reviews.html">Read more reviews</a></p>
</div></section>

<section><div class="wrap" style="max-width:960px">
  <div class="section-head"><div class="eyebrow">Videos</div><h2>Watch our dentists explain treatments</h2>
  <p class="lead">Short videos from Dr Pushkar Sobti and Dr Parul Sharma Sobti on implants, smile design and what to expect at the clinic. The latest videos from our YouTube channel play below.</p></div>
  <div style="position:relative;padding-top:56.25%;border-radius:16px;overflow:hidden;background:#0b1b3a">
    <iframe src="https://www.youtube-nocookie.com/embed/videoseries?list=UUsgOAckYkgZCJXmDpgCAgVg" title="Latest videos from Dr Sobti's Dental Care on YouTube" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe>
  </div>
  <p class="actions" style="margin-top:20px"><a class="btn" href="/videos.html">Watch our videos by topic</a><a class="btn ghost" href="{SOCIAL['YouTube']}" rel="noopener">See all videos on YouTube</a></p>
</div></section>

<section class="tint"><div class="wrap">
  <div class="grid g2" style="align-items:start">
    <div><div class="eyebrow">Areas we serve</div><h2>A dentist close to home in West Delhi</h2>
    <p class="muted">Patients reach us easily from Rajouri Garden, <a href="/dentist-punjabi-bagh.html">Punjabi Bagh</a>, Tagore Garden, Subhash Nagar, Ramesh Nagar, <a href="/dentist-kirti-nagar.html">Kirti Nagar</a>, <a href="/dentist-naraina.html">Naraina</a>, <a href="/dentist-tilak-nagar.html">Tilak Nagar</a>, <a href="/dentist-janakpuri.html">Janakpuri</a>, <a href="/dentist-vikaspuri.html">Vikaspuri</a>, <a href="/dentist-uttam-nagar.html">Uttam Nagar</a>, <a href="/dentist-paschim-vihar.html">Paschim Vihar</a>, <a href="/dentist-patel-nagar-rajinder-nagar.html">Patel Nagar and Rajinder Nagar</a> and <a href="/dentist-pitampura.html">Pitampura</a>. Rajouri Garden metro station (Blue and Pink lines) is the nearest stop. <a href="/dentist-west-delhi.html">Looking for a dentist in West Delhi? See how to reach us</a>.</p></div>
    <div><div class="eyebrow">Follow the clinic</div><h2>Find us online</h2>
    <p class="actions">{social_buttons()}</p>
    <p class="muted">Before-and-after cases, short videos and answers to common questions, posted by the doctors.</p></div>
  </div>
</div></section>

<section id="visit"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Visit us</div><h2>Rajouri Garden, above Rajmandir</h2></div>
  {visit_html()}
</div></section>

<section class="tint"><div class="wrap" style="max-width:860px">
  <div class="section-head"><div class="eyebrow">Questions</div><h2>Before your first visit</h2></div>
  {faq}
</div></section>
{cta_band()}"""


def page_about():
    steps = """<ol class="steps">
  <li><h3>Talk</h3><p>Tell us what is bothering you. Send photos on WhatsApp first if you like.</p></li>
  <li><h3>Examine and scan</h3><p>An examination, and X-rays or a CBCT scan only if your case needs them.</p></li>
  <li><h3>Written plan</h3><p>Options, visits and costs in writing, so you can decide at home.</p></li>
  <li><h3>Treatment</h3><p>Done in our rooms, with crowns and teeth made in our own lab.</p></li>
</ol>"""
    return pagehead("About Dr Sobti's Dental Care", "About us",
                    "A <a href=\"/\">dental clinic in Rajouri Garden</a> run by two dentists, Dr Pushkar Sobti and Dr Parul Sharma Sobti. A family clinic since 1982, when Dr Rajesh Sobti (MBBS, DCH) opened it in Vishnu Garden; Dr Pushkar joined in 2009 and opened this Rajouri Garden dental clinic, on the first floor of J 12/26, in 2024.") + f"""
<section id="doctors"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Your dentists</div><h2>Meet the doctors</h2></div>
  {doctors_html()}
  <div class="duo">
    <figure><img src="/assets/img/dr-pushkar-and-dr-parul-sobti.jpg" alt="Dr Pushkar Sobti and Dr Parul Sharma Sobti at Dr Sobti's Dental Care" width="1440" height="1200" loading="lazy"><figcaption>Dr Pushkar Sobti and Dr Parul Sharma Sobti</figcaption></figure>
    <figure><img src="/assets/img/dr-pushkar-sobti-reception.jpg" alt="Dr Pushkar Sobti at the reception of Dr Sobti's Dental Care, Rajouri Garden" width="1600" height="901" loading="lazy"><figcaption>Dr Pushkar at the Rajouri Garden reception</figcaption></figure>
  </div>
</div></section>

<section class="tint"><div class="wrap">
  <div class="section-head"><div class="eyebrow">How a visit works</div><h2>No treatment before you understand it</h2>
  <p class="lead">Patients tell us the thing they value most is knowing what will happen and what it will cost. So every course of treatment starts the same way.</p></div>
  {steps}
</div></section>

<section id="clinic"><div class="wrap">
  <div class="section-head"><div class="eyebrow">The clinic</div><h2>What is on the first floor</h2>
  <p class="lead">A CBCT 3D scanner, a dental microscope, an implant surgery room and <a href="/lab.html">our in-house lab, Titanium Arts Dental Studio</a>, which mills crowns on site. Instruments are sterilised in a Class B autoclave, and single-use items are used once.</p></div>
  {photo_grid(PHOTOS)}
</div></section>

<section class="tint"><div class="wrap">
  <div class="grid g3">
    <div class="card"><h3>Implant brands</h3><p>Implant plans name the brand in writing. The clinic regularly uses Osstem, Hiossen and Nobel Biocare, among others.</p></div>
    <div class="card"><h3>Gentle cleaning</h3><p>Air polishing removes stains and deposits with a fine powder and water spray, which most people with sensitive teeth find more comfortable.</p></div>
    <div class="card"><h3>Patients from far away</h3><p>Patients come from across West Delhi, the wider NCR and abroad. Ask on WhatsApp and we will plan your visits around your travel.</p></div>
  </div>
</div></section>
{cta_band()}"""


def page_treatments():
    rows = [
        ("Dental implants", "Single tooth, several teeth or full mouth (All-on-4, All-on-X). Planned on CBCT, guided surgery.", f"{IMPLANTS}/dental-implant-cost-delhi/", "Implant costs"),
        ("All-on-X full mouth implants", "Fixed teeth for a whole jaw on four to six implants, for people with loose dentures or many failing teeth. From ₹2,00,000 per jaw.", "/all-on-x-full-mouth-implants-rajouri-garden.html", "All-on-X"),
        ("Same-day dental implants", "An implant and a fixed temporary tooth in one visit, when the bone allows.", "/same-day-dental-implants-rajouri-garden.html", "Same-day implants"),
        ("Teeth on implants", "Implant crowns, bridges and full arches made in our own lab.", "/implant-crowns-bridges-rajouri-garden.html", "Implant teeth"),
        ("Same-day dentistry", "Crowns in one visit, single-sitting root canal and one-visit whitening.", "/same-day-dentistry-rajouri-garden.html", "Same-day dentistry"),
        ("Basal implants", "An option for some patients with thin or low bone.", f"{IMPLANTS}/basal-implants-delhi/", "Basal implants"),
        ("Veneers", "Thin porcelain or composite facings that change the colour and shape of front teeth. From ₹10,000 per tooth.", f"{SMILE}/veneers.html", "Veneers"),
        ("Teeth whitening", "In-clinic whitening, from ₹8,000 depending on the case.", f"{SMILE}/teeth-whitening-cost-delhi.html", "Whitening cost"),
        ("Smile makeover", "A combined plan (whitening, veneers, bonding, aligners) designed digitally first. Priced case by case.", f"{SMILE}/smile-makeover-delhi.html", "Smile design"),
        ("Clear aligners", "Removable clear trays that straighten teeth gradually.", "/clear-aligners-cost-delhi.html", "Clear aligners"),
        ("Braces", "Fixed braces for teenagers and adults.", "/braces-cost-delhi.html", "Braces"),
        ("Root canal treatment", "Saves an infected or badly decayed tooth; often finished in one sitting.", "/root-canal-cost-delhi.html", "Root canal"),
        ("Crowns and bridges", "Caps made in the clinic's own lab, sometimes fitted the same day.", "/dental-crown-cost-delhi.html", "Crowns"),
        ("Our in-house lab", "Titanium Arts Dental Studio makes our crowns, veneers and implant teeth on the same floor.", "/lab.html", "See the lab"),
        ("Teeth cleaning", "Scaling and air polishing to remove tartar and stains.", "/teeth-cleaning-cost-delhi.html", "Cleaning and air polishing"),
        ("Wisdom tooth removal", "Surgical removal of impacted wisdom teeth, planned on a scan when needed.", "/wisdom-tooth-removal-cost-delhi.html", "Wisdom teeth"),
        ("Tooth pain and emergencies", "Toothache, swelling, a broken tooth or a lost cap. Open 7 days; call first.", "/toothache-emergency-dentist-rajouri-garden.html", "Tooth pain"),
        ("Tooth fillings", "Tooth-coloured fillings, usually in one short visit.", "/tooth-filling-rajouri-garden.html", "Fillings"),
        ("Tooth extraction", "Gentle extractions when a tooth cannot be saved.", "/tooth-extraction-rajouri-garden.html", "Extraction"),
        ("Gum treatment", "Bleeding, swollen or receding gums: gum check, deep cleaning and laser.", "/gum-treatment-rajouri-garden.html", "Gums"),
        ("Dentures", "Full and partial dentures, relines and repairs.", "/dentures-rajouri-garden.html", "Dentures"),
        ("Children's dentistry", "Check-ups, fillings, root canals and crowns for milk teeth, and early braces checks.", "/kids-dentist-delhi.html", "Children's dentistry"),
        ("Emergency dental care", "Toothache, swelling, a broken tooth or a lost crown. Call or WhatsApp and we will fit you in the same day where we can.", f"tel:{CLINIC['phone_tel']}", "Call now"),
    ]
    cards = "".join(f'<article class="card"><h3>{e(n)}</h3><p class="muted">{e(d)}</p><p><a href="{h}">{e(l)} →</a></p></article>' for n, d, h, l in rows)
    return pagehead("Dental treatments in Rajouri Garden", "Treatments",
                    "Everything the clinic offers. Implants are covered in detail on Dr Pushkar's website and smile design on Dr Parul's; everything else has its own page here.") + f"""
<section><div class="wrap">{treatment_groups_html()}</div></section>
<section class="tint"><div class="wrap">
  <div class="section-head"><h2>All treatments A to Z</h2></div>
  <div class="grid g3">{cards}</div>
</div></section>
<section><div class="wrap" style="max-width:860px">
  <div class="pricebox"><h3>Published prices</h3><ul>
    <li>Questions answered on WhatsApp or by phone</li>
    <li>In-clinic consultation with examination: ₹700</li>
    <li>Veneers: from ₹10,000 per tooth</li>
    <li>Teeth whitening: from ₹8,000, depending on the case</li>
    <li>Implants: see <a href="{IMPLANTS}/dental-implant-cost-delhi/">implant costs in Delhi</a></li>
  </ul><p class="muted" style="margin:12px 0 0">Every plan comes with a written estimate after your examination.</p></div>
</div></section>
{cta_band()}"""


LAB_MACHINES = [
    ("lab-roland-dwx-52d-plus-mill.jpg", "Roland DWX-52D Plus dry mill: zirconia crowns and bridges"),
    ("lab-upcera-a52w-mill.jpg", "Upcera A52W wet mill: E-max crowns, glass-ceramic veneers and titanium pre-mill abutments"),
    ("lab-kelkar-ivorymill-5xw.jpg", "Kelkar ivoryMill 5XW wet mill: titanium parts for implant teeth"),
    ("lab-zirconia-sintering-furnace.jpg", "Sintering furnace: hardens milled zirconia"),
    ("lab-upcera-ceramic-furnace.jpg", "Upcera ceramic furnace: firing and glazing for a natural finish"),
]


def machine_grid(items):
    return '<div class="photos tall">' + "".join(
        f'<figure><img src="/assets/img/{f}" alt="{e(c)}, at Titanium Arts Dental Studio, Dr Sobti\'s Dental Care, Rajouri Garden" width="960" height="1200" loading="lazy"><figcaption>{e(c)}</figcaption></figure>'
        for f, c in items) + "</div>"


def page_lab():
    made = [
        ("Zirconia crowns and bridges", "Milled in-house on a Roland dry mill. Zirconia crowns from ₹8,000 per tooth, with a warranty.", "/dental-crown-cost-delhi.html", "Crowns"),
        ("E-max crowns and glass-ceramic veneers", "Milled on an Upcera wet mill. E-max crowns from ₹10,000 per tooth; veneers from ₹10,000 per tooth.", f"{SMILE}/veneers.html", "Veneers"),
        ("Teeth on implants", "Titanium parts for implant teeth, including custom abutments from pre-mill blanks, milled on our Kelkar and Upcera wet mills, so the crown, bridge or full-arch teeth fit the implant exactly.", f"{IMPLANTS}/dental-implant-cost-delhi/", "Implant cost"),
        ("Surgical guides", "3D-printed guides that carry the implant plan from the CBCT scan to the mouth.", f"{IMPLANTS}/", "Guided implants"),
        ("Temporaries and trial smiles", "PMMA temporary teeth, mock-ups and study models, printed or milled in-house.", f"{SMILE}/treatments.html", "Smile design"),
    ]
    cards = "".join(f'<article class="card"><h3>{e(n)}</h3><p class="muted">{e(d)}</p><p><a href="{h}" rel="noopener">{e(l)} →</a></p></article>' for n, d, h, l in made)
    return pagehead("Our in-house dental lab: Titanium Arts Dental Studio", "Our lab",
                    "Crowns, veneers and implant teeth for our patients are designed and made on the same floor as the clinic, at Titanium Arts Dental Studio (TADS), our in-house digital lab.") + f"""
<section><div class="wrap grid g2">
  <div class="prose">
    <h2>Why an in-house lab matters to you</h2>
    <ul>
      <li><strong>Fewer visits.</strong> A crown can often be scanned, milled and fitted on the same day, instead of waiting a week for an outside lab.</li>
      <li><strong>A better fit.</strong> Your doctor checks the crown's design on screen against your scan before it is milled.</li>
      <li><strong>Changes on the spot.</strong> If a shade or shape needs adjusting, it is done in the clinic, not sent away again.</li>
    </ul>
    <h2>How a crown is made here</h2>
    <ol>
      <li>Your tooth is scanned with an intraoral 3D scanner (Medit i900, Medit i500 or Upcera). No impression trays.</li>
      <li>The crown is designed in exocad and checked against your bite.</li>
      <li>It is milled from zirconia or E-max and finished to match your teeth.</li>
      <li>It is fitted and checked, often on the same day for a single crown.</li>
    </ol>
  </div>
  <figure style="margin:0"><img src="/assets/img/clinic-dental-lab.jpg" alt="3D printers and milling machines at Titanium Arts Dental Studio" width="1200" height="900" loading="lazy" style="width:100%;height:auto;border-radius:16px"><figcaption class="muted">3D printers and milling machines at Titanium Arts Dental Studio</figcaption></figure>
</div></section>

<section class="tint"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Made at TADS</div><h2>What our lab makes</h2></div>
  <div class="grid g3">{cards}</div>
</div></section>

<section><div class="wrap">
  <div class="section-head"><div class="eyebrow">Equipment</div><h2>The machines in our lab</h2>
  <p class="lead">Three milling machines and two furnaces, on the same floor as the treatment rooms.</p></div>
  {machine_grid(LAB_MACHINES)}
</div></section>

<section class="tint"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Recent work</div><h2>From our lab bench</h2>
  <p class="lead">Teeth, bridges and veneers made at Titanium Arts Dental Studio for patients of the clinic.</p></div>
  {photo_grid(LAB_WORK)}
</div></section>

<section class="tint"><div class="wrap">
  <div class="section-head"><div class="eyebrow">On video</div><h2>Watch the lab at work</h2></div>
  {video_grid(LAB_VIDEOS)}
</div></section>
{VIDEO_JS}
{cta_band()}"""


CLINIC_VIDEOS = [
    ("The clinic", "Our story and a look inside the Rajouri Garden clinic.",
     ["thmGh27-57I", "lDd7hbX0E9k", "VL64ySkZs60", "u_y8lzaJhoQ"]),
    ("Patients in their own words", "Patients from Delhi, Greater Noida and abroad on their treatment here.",
     ["YsTfqx1xLLM", "Q4XgYfekrpw", "_LgsARouKa0", "8W8GF76DnyA", "mOf8SY1nW9Y"]),
    ("Made in our lab", "Crowns, bridges and implant parts designed and milled at Titanium Arts Dental Studio, on the same floor.",
     ["kRn6ixupOLc", "nkUCoO-IgKk", "3rPYx82hlhk", "fvKcdFYR3R8"]),
]
LAB_VIDEOS = ["kRn6ixupOLc", "nkUCoO-IgKk", "3rPYx82hlhk", "fvKcdFYR3R8"]


def video_grid(ids):
    return '<div class="yt-grid">' + "".join(video_card(VIDEOS[i], e) for i in ids) + "</div>"


def video_ld(ids, page):
    return [dict(video_obj(VIDEOS[i], f"{SITE}/{page}"), publisher={"@id": f"{SITE}/#clinic"}) for i in ids]


def page_videos():
    secs = "".join(f"""<section{' class="tint"' if n % 2 else ''}><div class="wrap">
  <div class="section-head"><div class="eyebrow">Videos</div><h2>{e(h)}</h2><p class="lead">{e(intro)}</p></div>
  {video_grid(ids)}
</div></section>""" for n, (h, intro, ids) in enumerate(CLINIC_VIDEOS))
    return pagehead("Videos from Dr Sobti's Dental Care", "Videos",
                    "Short videos from our clinic in Rajouri Garden, New Delhi: a tour of the clinic, patients in their own words, and work from our in-house lab. Tap a video to play it here.") + secs + f"""
<section><div class="wrap grid g2">
  <article class="card"><h3>Dental implant videos</h3><p class="muted">Dr Pushkar Sobti on CBCT scans, guided surgery, All-on-X, bone grafting, and implants for diabetics, patients on blood thinners and older patients.</p><p><a href="{IMPLANTS}/videos/" rel="noopener">Watch the implant videos →</a></p></article>
  <article class="card"><h3>Smile makeover videos</h3><p class="muted">Smile designing, composite veneers, same-day crowns, gentle root canals for children, and laughing gas for nervous patients.</p><p><a href="{SMILE}/videos.html" rel="noopener">Watch the smile videos →</a></p></article>
</div></section>
{VIDEO_JS}
{cta_band()}"""


def page_reviews():
    return pagehead(f"Patient reviews: {CLINIC['rating']} stars on Google", "Reviews",
                    f"{CLINIC['review_count']} patients have reviewed Dr Sobti's Dental Care, Rajouri Garden on Google, with an average of {CLINIC['rating']} out of 5. Our family's Vishnu Garden clinic is rated 4.9 from 107 Google reviews, and the Rajouri Garden clinic has 59 patient stories on Practo (5.0). A few of them are below, in the patients' own words (shortened where marked …).") + f"""
<section><div class="wrap">
  <div class="columns">{review_cards(REVIEWS)}</div>
  <p class="actions" style="margin-top:12px"><a class="btn" href="{CLINIC['maps']}" rel="noopener">Read all reviews on Google</a><a class="btn ghost" href="{PRACTO}" rel="noopener">Read stories on Practo</a><a class="btn ghost" href="{CLINIC['review_link']}" rel="noopener">Leave us a review</a></p>
</div></section>
{cta_band()}"""


CONTACT_FAQ = [
    ("Which metro station is closest?", "Rajouri Garden metro station (Blue and Pink lines). The clinic is on the first floor of J 12/26, above Rajmandir."),
    ("Do I need an appointment?", "Yes. Dr Pushkar Sobti and Dr Parul Sharma Sobti see patients by prior appointment only. Call or WhatsApp to book; for pain or swelling, call and we will try to fit you in the same day."),
]


def page_contact():
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in CONTACT_FAQ)
    return pagehead("Contact and timings", "Contact",
                    "Open all seven days, 10 am to 7 pm. Call, WhatsApp or walk in at J 12/26, Rajouri Garden.") + f"""
<section><div class="wrap">{visit_html()}</div></section>
<section class="tint"><div class="wrap">
  <p class="actions" style="margin-bottom:24px">{social_buttons()}</p>
  <div class="grid g3">
    <div class="card"><h3>Call</h3><p>For appointments and emergencies.</p><p><a class="btn" href="tel:{CLINIC['phone_tel']}" data-track="call">{CLINIC['phone_display']}</a></p></div>
    <div class="card"><h3>WhatsApp</h3><p>Message us to ask a question or book a visit.</p><p><a class="btn gold" href="{wa()}" data-track="whatsapp">{CLINIC['wa_display']}</a></p></div>
    <div class="card"><h3>Email</h3><p>For reports, records and anything that is not urgent.</p><p><a class="btn ghost" href="mailto:{CLINIC['email']}">{CLINIC['email']}</a></p></div>
  </div>
</div></section>
<section><div class="wrap" style="max-width:860px">
  <div class="section-head"><h2>Getting here</h2><p class="lead">Our <a href="/">dental clinic in Rajouri Garden</a> sees patients from Rajouri Garden, Punjabi Bagh, Tagore Garden, Subhash Nagar, <a href="/dentist-tilak-nagar.html">Tilak Nagar</a>, <a href="/dentist-janakpuri.html">Janakpuri</a>, <a href="/dentist-vikaspuri.html">Vikaspuri</a>, <a href="/dentist-uttam-nagar.html">Uttam Nagar</a>, <a href="/dentist-paschim-vihar.html">Paschim Vihar</a> and <a href="/dentist-west-delhi.html">across West Delhi</a>.</p></div>
  {faq}
</div></section>"""


def page_booking():
    opts = "".join(f"<option>{e(o)}</option>" for o in [
        "Check-up or consultation", "Tooth pain or emergency", "Dental implants", "Full mouth implants",
        "Veneers or smile makeover", "Teeth whitening", "Braces or aligners", "Root canal", "Cleaning", "Something else"])
    return pagehead("Book an appointment", "Book",
                    "Fill this in and it opens WhatsApp with your message ready to send. The clinic will confirm a time with you.") + f"""
<section><div class="wrap">
  <div class="grid g2" style="align-items:start">
    <form class="book card" id="book" data-wa-form data-site="sobtidentalcare.com/booking" novalidate>
      <label>Your name<input name="name" data-line="Name" required autocomplete="name"></label>
      <label>Phone number<input name="phone" data-line="Phone" type="tel" required autocomplete="tel" inputmode="tel"></label>
      <label>What is it about?<select name="reason" data-line="For">{opts}</select></label>
      <label>Preferred day and time<input name="when" data-line="Preferred time" placeholder="e.g. Saturday morning"></label>
      <label>Anything else (optional)<textarea name="note" data-line="Note" rows="3"></textarea></label>
      <p class="wa-form-error" role="alert" style="margin:0;color:#b42318;font-weight:700"></p>
      <button class="btn" type="submit">{WA_ICON.replace('<svg', '<svg width="20" height="20"')} Send on WhatsApp</button>
      <p class="muted" style="margin:0;font-size:.88rem">Nothing is stored on this website. Your details go only into the WhatsApp message you send.</p>
    </form>
    <div>
      <div class="card" style="margin-bottom:22px"><h3>Prefer to call?</h3><p><a href="tel:{CLINIC['phone_tel']}" data-track="call">{CLINIC['phone_display']}</a>, every day 10 am to 7 pm.</p></div>
      <div class="pricebox"><h3>Good to know</h3><ul>
        <li>Questions answered on WhatsApp or by phone.</li>
        <li>In-clinic consultation: ₹700.</li>
        <li>Bring old X-rays, scans or reports if you have them.</li>
        <li>{e(CLINIC['street'])}, above Rajmandir. <a href="{CLINIC['maps']}" rel="noopener">Map</a></li>
      </ul></div>
    </div>
  </div>
</div></section>"""


FAQ_GROUPS = [
    ("Visiting the clinic", [
        ("Where is Dr Sobti's Dental Care?", "Dr Sobti's Dental Care is on the first floor of J 12/26, Rajouri Garden, New Delhi 110027, above Rajmandir. The nearest metro station is Rajouri Garden (Blue and Pink lines)."),
        ("What are the clinic timings?", "The clinic is open every day, Monday to Sunday, from 10 am to 7 pm, including Sundays."),
        ("How do I book an appointment?", "Call +91 87449 85976, WhatsApp +91 80767 77307, or use the booking page on this website, which opens WhatsApp with your message ready. Walk-ins are seen when a doctor is free."),
        ("Can I be seen the same day for tooth pain?", "Usually yes. Call the clinic for pain, swelling or a broken tooth and the team will try to see you the same day."),
        ("How long has Dr Sobti's Dental Care been running?", "It has been a family clinic since 1982, when Dr Rajesh Sobti (MBBS, DCH) opened it in Vishnu Garden. Dr Pushkar Sobti joined in 2009 and opened the Rajouri Garden dental clinic in 2024."),
        ("Which languages do the dentists speak?", "English and Hindi."),
        ("Which areas do patients come from?", "Mostly West Delhi: Rajouri Garden, Punjabi Bagh, Tagore Garden, Subhash Nagar, Ramesh Nagar, Tilak Nagar, Janakpuri, Vikaspuri and Paschim Vihar. Implant patients also come from across Delhi NCR and from abroad."),
    ]),
    ("Costs and payment", [
        ("How much is a dental consultation?", "An in-clinic consultation with an examination and a written plan is ₹700. You can message or call the clinic first with any questions."),
        ("How much does a dental implant cost at Dr Sobti's Dental Care?", "A single implant with crown starts from ₹35,000, and All-on-X full arch implants (All-on-4 or All-on-6) start from ₹2,00,000 per jaw. The final price depends on the implant brand, bone and the type of teeth, and is given in writing after a CBCT scan."),
        ("How much do veneers and whitening cost?", "Veneers start from ₹10,000 per tooth and in-clinic teeth whitening from ₹8,000, depending on the case. A smile makeover is priced case by case after a digital design."),
        ("How much does a crown cost?", "Zirconia crowns start from ₹8,000 per tooth and E-max crowns from ₹10,000 per tooth. Both are made in the clinic's own lab."),
        ("How can I pay?", "Cash, credit or debit card, and bank transfer. Dr Sobti's Dental Care is not on the CGHS panel."),
    ]),
    ("Doctors and expertise", [
        ("Who are the dentists at Dr Sobti's Dental Care?", "Dr Pushkar Sobti, an implantologist (BDS, MDS, PG in Oral Implantology, UCAM), and Dr Parul Sharma Sobti, an aesthetic dentist (BDS) who leads smile design, veneers and everyday dentistry."),
        ("How experienced is the implant dentist?", "Dr Pushkar Sobti has been in practice since 2009 and has placed more than 5,000 dental implants, from single teeth to fixed teeth for a whole jaw on four to six implants (All-on-4, All-on-6, All-on-X)."),
        ("Which implant brands does the clinic use?", "The brand is named in writing on every implant plan. The clinic regularly uses Osstem, Hiossen and Nobel Biocare, among others."),
        ("Does the clinic have a CBCT scanner and its own lab?", "Yes. A CBCT 3D scanner, a dental microscope, an implant surgery room and an in-house lab, Titanium Arts Dental Studio, are all on the same floor in Rajouri Garden. Many crowns are made and fitted the same day."),
        ("How are instruments sterilised?", "In a Class B autoclave, and single-use items are used once."),
    ]),
    ("Choosing a dentist in West Delhi", [
        ("How do patients rate Dr Sobti's Dental Care?", f"Dr Sobti's Dental Care in Rajouri Garden is rated {CLINIC['rating']} out of 5 from {CLINIC['review_count']} Google reviews. Reviews often mention painless treatment, clear explanations and having the CBCT scan and lab in the clinic."),
        ("What should I look for in an implant clinic?", "Ask who places the implant and how many they have placed, whether a CBCT scan is used to plan it, which implant brand you will get, what warranty applies and whether the price is given in writing. Dr Sobti's Dental Care answers all of these in a written plan before treatment."),
        ("Do you treat patients from abroad?", "Yes. Message the clinic on WhatsApp with your X-ray or CBCT and your travel dates. The clinic can provide a medical visa invitation letter and plan your visits around your travel."),
        ("Do you treat children?", "Yes. The clinic sees patients of all ages, including children, for check-ups, fillings and preventive care."),
    ]),
]
FAQ_ALL = [qa for _, qs in FAQ_GROUPS for qa in qs]


def page_faq():
    facts = [
        ("Name", CLINIC["name"]),
        ("Type", "Dental clinic (dentist), family-run"),
        ("Address", f"{ADDRESS_LINE}, India"),
        ("Landmark", "Above Rajmandir. Nearest metro: Rajouri Garden (Blue and Pink lines)"),
        ("Timings", "Monday to Sunday, 10 am to 7 pm"),
        ("Phone", CLINIC["phone_display"]),
        ("WhatsApp", CLINIC["wa_display"]),
        ("Email", CLINIC["email"]),
        ("Dentists", "Dr Pushkar Sobti (implantologist) and Dr Parul Sharma Sobti (aesthetic dentist)"),
        ("History", "A family clinic since 1982, opened by Dr Rajesh Sobti (MBBS, DCH) in Vishnu Garden; Dr Pushkar Sobti joined in 2009 and opened the Rajouri Garden dental clinic in 2024"),
        ("Experience", "5,000+ implants placed by Dr Pushkar Sobti"),
        ("Equipment", "CBCT 3D scanner, dental microscope, implant surgery room, Class B autoclave"),
        ("In-house lab", "Titanium Arts Dental Studio (zirconia and E-max crowns, veneers, implant teeth)"),
        ("Implant brands", "Osstem, Hiossen and Nobel Biocare, among others"),
        ("Starting prices", "Consultation ₹700 · single implant with crown ₹35,000 · All-on-X ₹2,00,000 per jaw · veneers ₹10,000 per tooth · whitening ₹8,000 · zirconia crown ₹8,000"),
        ("Languages", "English, Hindi"),
        ("Payment", "Cash, card, bank transfer"),
        ("Google rating", f"{CLINIC['rating']} from {CLINIC['review_count']} reviews"),
        ("Websites", "sobtidentalcare.com (clinic) · dentalimplantsdelhi.com (implants) · drparulssobti.com (smile design and other treatments)"),
    ]
    rows = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in facts)
    groups = "".join(
        f'<h2 style="margin-top:36px">{e(title)}</h2>' + "".join(
            f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in qs)
        for title, qs in FAQ_GROUPS)
    return pagehead("Clinic facts and frequently asked questions", "FAQ",
                    "Dr Sobti's Dental Care is a family-run dental clinic at J 12/26, Rajouri Garden, New Delhi, open 7 days from 10 am to 7 pm, led by implantologist Dr Pushkar Sobti and aesthetic dentist Dr Parul Sharma Sobti. The key facts and the questions patients ask most are below.") + f"""
<section><div class="wrap" style="max-width:860px">
  <div class="section-head"><div class="eyebrow">At a glance</div><h2>Clinic facts</h2></div>
  <dl class="info">{rows}</dl>
  <p class="muted" style="margin-top:14px">Last updated {UPDATED}.</p>
</div></section>
<section class="tint"><div class="wrap" style="max-width:860px">
  <div class="section-head"><div class="eyebrow">Questions</div><h2>Frequently asked questions</h2></div>
  {groups}
</div></section>
{cta_band()}"""


DOCTOR_NAMES = {"dr-pushkar": "Dr Pushkar Sobti", "dr-parul": "Dr Parul Sharma Sobti",
                "dr-rajesh": "Dr Rajesh Sobti (MBBS, DCH)"}


def branch_card(name, area, street, postcode, phone_display, phone_tel, hours_line, href, note, main=False):
    tag = '<div class="eyebrow">Main clinic</div>' if main else '<div class="eyebrow">Branch</div>'
    return f"""<article class="card">{tag}<h3>{e(name)}, {e(area)}</h3>
  <p>{e(street)}<br>New Delhi {postcode}</p>
  <p>{e(hours_line)}<br>Phone <a href="tel:{phone_tel}" data-track="call">{phone_display}</a></p>
  <p class="muted">{e(note)}</p>
  <p><a class="btn ghost" href="{href}">{'Visit this clinic' if main else 'Branch details'}</a></p>
</article>"""


def page_clinics():
    cards = [branch_card(CLINIC["name"], CLINIC_AREA, CLINIC["street"], CLINIC["postcode"], CLINIC["phone_display"],
                         CLINIC["phone_tel"], "Open all 7 days, 10 am to 7 pm", "/", 
                         "Opened in 2024. CBCT scanner, implant surgery room and our in-house lab are here.", main=True)]
    cards += [branch_card(b["name"], b["area"], b["street"], b["postcode"], b["phone_display"], b["phone_tel"],
                          "Mon to Sat, " + " and ".join(f"{clock(o)} to {clock(c)}" for _, _, o, c in b["hours"]) + (f"; {b['closed']} closed" if b.get("closed") else ""), f"/{b['slug']}.html", b["about"])
              for b in LIVE_BRANCHES]
    return pagehead("Our clinics", "Our clinics", BRAND["story"]) + f"""
<section><div class="wrap">
  <div class="grid g2">{''.join(cards)}</div>
  <p style="margin-top:22px">For implants, smile design and anything that needs a CBCT scan, most patients are seen at the Rajouri Garden clinic. <a href="/booking.html">Book a visit</a> or <a href="{wa()}" data-track="whatsapp">WhatsApp {CLINIC['wa_display']}</a> and we will suggest the right clinic.</p>
</div></section>
{cta_band()}"""


def page_branch(b):
    hours = "".join(f"<tr><td>{e(label)}</td><td>{clock(o)} – {clock(c)}</td></tr>" for label, _, o, c in b["hours"])
    if b.get("closed"):
        hours += f"<tr><td>{e(b['closed'])}</td><td>Closed</td></tr>"
    docs = "".join(f"<li><strong>{DOCTOR_NAMES[d]}</strong>: {e(when)}</li>" for d, when, _ in b["doctors"])
    return pagehead(f"{b['name']}, {b['area']}", b["area"], b["about"]) + f"""
<section><div class="wrap"><div class="visit">
  <div>
    <dl class="info">
      <div><dt>Address</dt><dd><strong>{e(b['name'])}</strong><br>{e(b['street'])}<br>{e(b['locality'])}, {e(b['region'])} {b['postcode']}{'<br><span class="muted">' + e(b['landmark']) + '</span>' if b['landmark'] else ''}</dd></div>
      <div><dt>Phone</dt><dd><a href="tel:{b['phone_tel']}" data-track="call">{b['phone_display']}</a></dd></div>
      <div><dt>Timings</dt><dd><table class="hours"><tbody>{hours}</tbody></table></dd></div>
      <div><dt>Doctors here</dt><dd><ul>{docs}</ul></dd></div>
    </dl>
    <p style="margin-top:22px" class="actions"><a class="btn" href="{b['maps']}" rel="noopener">Get directions</a> <a class="btn ghost" href="/clinics.html">All our clinics</a></p>
  </div>
</div>
<p style="margin-top:22px">Implant surgery, CBCT scans and lab work are done at our main clinic, <a href="/">{e(CLINIC['name'])} in Rajouri Garden</a>, open all 7 days, 10 am to 7 pm. Call <a href="tel:{CLINIC['phone_tel']}" data-track="call">{CLINIC['phone_display']}</a> or WhatsApp <a href="{wa()}" data-track="whatsapp">{CLINIC['wa_display']}</a>.</p>
</div></section>"""


# ---------------- West Delhi area pages ----------------
# Honest "patients from" pages: the clinic is in Rajouri Garden only. Each page gives the real route,
# what patients from that area usually come for, and answers local questions. No fake addresses.
AREAS = [
    {
        "slug": "dentist-tilak-nagar",
        "area": "Tilak Nagar",
        "keyword": "Dentist near Tilak Nagar",
        "distance": "about 2.5 km",
        "route": [
            ("By metro", "Take the Blue Line from Tilak Nagar towards Noida or Vaishali. Rajouri Garden is three stops away (Subhash Nagar, Tagore Garden, Rajouri Garden). From the station it is a short walk to J 12/26, above Rajmandir."),
            ("By car or auto", "Come along Najafgarh Road towards Rajouri Garden. The clinic is on the first floor with a lift, and there is parking close by."),
        ],
        "intro": "Tilak Nagar is three metro stops from our clinic in Rajouri Garden, so many families from Tilak Nagar and Chaukhandi come to us for check-ups, root canals, crowns and dental implants.",
        "faq": [
            ("Is there a dental clinic of Dr Sobti's in Tilak Nagar?", "No. Our clinic is in Rajouri Garden, at J 12/26, First Floor, above Rajmandir. It is three stops from Tilak Nagar on the Blue Line, which is quicker for most patients than a drive through the market."),
            ("Can I get an appointment on Sunday?", "Yes. The clinic is open all seven days from 10 am to 7 pm, including Sunday. The doctors see patients by appointment, so call or WhatsApp first."),
            ("Can I ask questions before coming from Tilak Nagar?", "Yes. Message us on WhatsApp or call the clinic with your questions before you travel."),
        ],
    },
    {
        "slug": "dentist-janakpuri",
        "area": "Janakpuri",
        "keyword": "Dentist near Janakpuri",
        "distance": "about 4 km",
        "drive": "about 15 to 20 minutes by car from Janakpuri District Centre along Najafgarh Road",
        "route": [
            ("By metro", "From Janakpuri East take the Blue Line towards Noida or Vaishali; Rajouri Garden is four stops away. From Janakpuri West (Blue and Magenta lines) it is five stops. The clinic is a short walk from Rajouri Garden station."),
            ("By car", "Drive along Najafgarh Road past Tilak Nagar to Rajouri Garden. The clinic has a lift, and parking is close by."),
        ],
        "intro": "Patients from Janakpuri, including A, B, C and D blocks, Asalatpur and Possangipur, come to our Rajouri Garden clinic mainly for dental implants, full mouth implants and smile design, because the clinic has its own CBCT 3D scanner and dental lab on the same floor.",
        "title": "Dentist for Janakpuri, 4 Metro Stops Away | Dr Sobti's Dental Care",
        "desc": "Looking for a dentist in Janakpuri? Dr Sobti's Dental Care in Rajouri Garden is 4 Blue Line stops from Janakpuri East. Tooth pain, root canals, kids, cleaning and implants. Open 7 days.",
        "h1": "Looking for a dentist in Janakpuri?",
        "doctors": True,
        "guide_lead": "Janakpuri has plenty of dental clinics. Here is what is worth weighing, and where a short trip to Rajouri Garden makes sense.",
        "guide": [
            ("Tooth pain today", 'If a tooth is hurting, call or WhatsApp in the morning and the desk will try to fit you in the same day. Janakpuri East to Rajouri Garden is four stops on the Blue Line. Read more about <a href="/toothache-emergency-dentist-rajouri-garden.html">tooth pain and emergencies</a>.'),
            ("Root canals and crowns in fewer visits", 'Many <a href="/root-canal-cost-delhi.html">root canals</a> can be finished in one sitting, and <a href="/zirconia-crowns-delhi.html">zirconia crowns</a> are made in our own lab on the same floor, so there is less to-and-fro from Janakpuri.'),
            ("Children and parents in one place", 'Check-ups and cleaning for parents, and <a href="/kids-dentist-delhi.html">gentle first visits for children</a>, with laughing gas for nervous children, at the same clinic and on the same day if you book together.'),
            ("Implants planned in 3D", 'The CBCT scanner is inside the clinic, so an implant plan does not mean a separate trip to a scan centre. See <a href="https://dentalimplantsdelhi.com/dental-implants-janakpuri/">dental implants for Janakpuri patients</a>.'),
        ],
        "faq": [
            ("Is Dr Sobti's Dental Care in Janakpuri?", "No. The clinic is in Rajouri Garden, four metro stops from Janakpuri East on the Blue Line. Many Janakpuri patients choose to travel for implant and smile work because the scan, the surgery and the lab are all in one place."),
            ("Why travel from Janakpuri for dental implants?", "Dr Pushkar Sobti has placed more than 5,000 implants since 2009. Each case is planned on the clinic's own CBCT scan with guided surgery, and the implant teeth are made in the in-house lab, so you do not visit three different places."),
            ("Is the clinic open on Sundays?", "Yes, 10 am to 7 pm every day of the week, by appointment."),
            ("How long does it take to reach from Janakpuri?", "About 15 to 20 minutes by car from Janakpuri District Centre along Najafgarh Road, or four Blue Line stops from Janakpuri East. Allow more time in the evening rush."),
            ("Can I be seen the same day for tooth pain?", "Often, yes. Call or WhatsApp in the morning and the desk will try to fit you in that day."),
            ("Do you see children from Janakpuri?", "Yes. Dr Parul Sharma Sobti sees children for check-ups, fillings and milk-tooth care, and laughing gas is available for nervous children."),
        ],
    },
    {
        "slug": "dentist-vikaspuri",
        "area": "Vikaspuri",
        "keyword": "Dentist near Vikaspuri",
        "distance": "about 6 km by road",
        "drive": "about 17 minutes by car along Najafgarh Road (Shivaji Marg)",
        "route": [
            ("By car or cab", "Most patients from Vikaspuri come by car or cab: out to Najafgarh Road (Shivaji Marg), east past Janakpuri and Tilak Nagar, and into Rajouri Garden. It is about 6 km. The clinic is on the first floor of J 12/26, above Rajmandir, with a lift and parking close by."),
            ("By metro", "Take the metro to Janakpuri West or Janakpuri East and change to the Blue Line towards Noida or Vaishali. Get off at Rajouri Garden; the clinic is a short walk away."),
        ],
        "intro": "Vikaspuri is one of West Delhi's biggest residential areas, and many of our implant and full mouth patients come from its blocks and from nearby Hastsal and Krishna Park. They travel to Rajouri Garden for a team that plans, places and makes the implant teeth under one roof.",
        "title": "Dentist for Vikaspuri, 6 km Down Najafgarh Road | Dr Sobti's Dental Care",
        "desc": "Looking for a dentist in Vikaspuri? Dr Sobti's Dental Care in Rajouri Garden is about 17 minutes by car. Tooth pain, root canals, cleaning, kids and implants. Open 7 days, lift and parking.",
        "h1": "Looking for a dentist in Vikaspuri?",
        "doctors": True,
        "guide_lead": "There are dental clinics on most Vikaspuri blocks. Here is when the 17-minute drive to Rajouri Garden is worth it.",
        "guide": [
            ("When a tooth hurts", 'Call or WhatsApp in the morning and the desk will try to see you the same day. The clinic is open every day, Sundays included. More on <a href="/toothache-emergency-dentist-rajouri-garden.html">tooth pain and emergencies</a>.'),
            ("Fewer trips for crowns and root canals", 'Many <a href="/root-canal-cost-delhi.html">root canals</a> are finished in one sitting, and crowns are made in <a href="/lab.html">our own lab</a> on the same floor, which matters when you are driving in from Vikaspuri.'),
            ("Parents who need dentures or implants", 'The clinic is on the first floor with a lift and parking close by. For loose dentures, see <a href="/dentures-rajouri-garden.html">dentures</a>, or <a href="https://dentalimplantsdelhi.com/dental-implants-vikaspuri/">implants for Vikaspuri patients</a>.'),
            ("Cleaning and gum care", '<a href="/teeth-cleaning-cost-delhi.html">Scaling and air polishing</a>, and <a href="/gum-treatment-rajouri-garden.html">gum treatment</a> if your gums bleed when you brush.'),
        ],
        "faq": [
            ("Do you have a clinic in Vikaspuri?", "No. Our clinic is in Rajouri Garden. We would rather tell you that plainly: patients from Vikaspuri come to us for implants, full mouth implants and smile work, and we try to keep the number of visits low."),
            ("How many visits does an implant need?", "Usually a consultation with a CBCT scan, the surgery visit, and a visit for the final tooth after the implant has healed, plus short check-ups. Your plan, written after the scan, tells you exactly how many."),
            ("Can elderly patients manage the visit?", "Yes. The clinic is on the first floor and has a lift, and there is parking close by."),
            ("How long is the drive from Vikaspuri?", "About 17 minutes by car along Najafgarh Road (Shivaji Marg), roughly 6 km. Allow more time in the evening rush."),
            ("Can I be seen the same day for tooth pain?", "Often, yes. Call or WhatsApp in the morning and the desk will try to fit you in that day."),
            ("Is the clinic open on Sunday?", "Yes. It is open all seven days, 10 am to 7 pm, by appointment."),
        ],
    },
    {
        "slug": "dentist-uttam-nagar",
        "area": "Uttam Nagar",
        "keyword": "Dentist near Uttam Nagar",
        "distance": "about 8 km by road",
        "drive": "about 30 minutes by car, or about 40 minutes door to door by metro",
        "route": [
            ("By metro", "From Uttam Nagar East take the Blue Line towards Noida or Vaishali. Rajouri Garden is six stops away (Janakpuri West, Janakpuri East, Tilak Nagar, Subhash Nagar, Tagore Garden, Rajouri Garden); from Uttam Nagar West it is seven. The clinic is a short walk from the station, above Rajmandir."),
            ("By car or cab", "Come east on Najafgarh Road past Janakpuri and Tilak Nagar to Rajouri Garden. The clinic is on the first floor of J 12/26 with a lift, and there is parking close by."),
        ],
        "intro": "Uttam Nagar, Mohan Garden, Om Vihar, Bindapur and Hastsal are on the same Blue Line as our Rajouri Garden clinic, so the trip is one train with no change. People from these colonies come to us for root canals, crowns, cleanings, children's check-ups and dental implants, and we plan the visits so you make as few trips as possible.",
        "faq": [
            ("Is there a Dr Sobti's clinic in Uttam Nagar?", "No. Our clinic is in Rajouri Garden, six stops from Uttam Nagar East on the Blue Line, with no change of train."),
            ("How can I keep the number of trips low?", "Many crowns are made in our own lab on the same floor, root canals can often be finished in one sitting, and CBCT scans are taken in the clinic, so you are not sent elsewhere. Tell us when you message that you are coming from Uttam Nagar and we will plan around it."),
            ("Is the clinic open on Sunday?", "Yes. It is open all seven days, 10 am to 7 pm, by appointment. Please call or WhatsApp first."),
        ],
    },
    {
        "slug": "dentist-paschim-vihar",
        "area": "Paschim Vihar",
        "keyword": "Dentist near Paschim Vihar",
        "distance": "about 4 km",
        "drive": "about 20 minutes by car through Punjabi Bagh",
        "route": [
            ("By car or cab", "Come towards Punjabi Bagh and then Rajouri Garden. The clinic is on the first floor of J 12/26, above Rajmandir, with a lift and parking close by."),
            ("By metro", "Take the Green Line to Punjabi Bagh, walk across to Punjabi Bagh West on the Pink Line, and ride two stops to Rajouri Garden. The clinic is a short walk from the station."),
        ],
        "intro": "Families from Paschim Vihar, from the A and B blocks, Sunder Vihar, Jwala Heri, Meera Bagh and Mianwali Nagar, come to our Rajouri Garden clinic for check-ups, fillings, root canals, crowns and children's dentistry, as well as dental implants and smile design. Meera Bagh is about 15 minutes away by car along Outer Ring Road, and the clinic is open seven days, so Sunday appointments are easy to fit in.",
        "title": "Dentist for Paschim Vihar and Meera Bagh | Dr Sobti's Dental Care, Rajouri Garden",
        "desc": "Looking for a dentist in Paschim Vihar? Dr Sobti's Dental Care in Rajouri Garden is about 20 minutes away through Punjabi Bagh. Tooth pain, root canals, kids, cleaning and implants. Open 7 days.",
        "h1": "Looking for a dentist in Paschim Vihar?",
        "doctors": True,
        "guide_lead": "Paschim Vihar and Meera Bagh families come to us for everyday care as well as implants. Here is what to expect.",
        "guide": [
            ("Same-day help for tooth pain", 'Call or WhatsApp in the morning and the desk will try to see you that day, Sundays included. More on <a href="/toothache-emergency-dentist-rajouri-garden.html">tooth pain and emergencies</a>.'),
            ("One clinic for the whole family", 'Check-ups, <a href="/teeth-cleaning-cost-delhi.html">cleaning</a>, fillings and <a href="/root-canal-cost-delhi.html">root canals</a> for adults, and <a href="/kids-dentist-delhi.html">children\'s dentistry</a> with laughing gas for nervous children.'),
            ("Crowns from our own lab", '<a href="/zirconia-crowns-delhi.html">Zirconia crowns</a> and bridges are made in the lab on the same floor, so fitting them takes fewer trips from Paschim Vihar.'),
            ("Implants and full mouth teeth", 'Planned on the clinic\'s own CBCT scan with Dr Pushkar Sobti. See <a href="https://dentalimplantsdelhi.com/dental-implants-paschim-vihar/">dental implants for Paschim Vihar patients</a>.'),
        ],
        "faq": [
            ("Is there a Dr Sobti's clinic in Paschim Vihar?", "No. The clinic is in Rajouri Garden, a short drive from Paschim Vihar through Punjabi Bagh, or a short metro ride with one change to the Pink Line."),
            ("What do patients from Paschim Vihar usually come for?", "Mostly dental implants and full mouth implants with Dr Pushkar Sobti, and veneers, whitening and smile design with Dr Parul Sharma Sobti, plus root canals and crowns."),
            ("Can my whole family see the same dentist?", "Yes. Check-ups, cleaning, fillings, root canals and crowns for adults, and gentle first visits for children, are all done at the Rajouri Garden clinic, so a Paschim Vihar family does not need a different clinic for each person."),
            ("My tooth is hurting. Can I be seen the same day?", "Often, yes. Call or WhatsApp in the morning and the desk will try to fit you in that day. Many root canals can be started, and sometimes finished, in one sitting."),
            ("Is the clinic easy for elderly parents?", "Yes. The clinic is on the first floor with a lift, and there is parking close by. Tell the desk when you book and we will plan a shorter visit."),
            ("Can I ask questions before travelling?", "Yes. Message us on WhatsApp or call the clinic. An in-clinic consultation with an examination is ₹700."),
            ("What does a dental implant cost for patients from Paschim Vihar and Meera Bagh?", "A single implant starts at ₹35,000, including the CBCT scan, guided surgery, a custom abutment and a zirconia crown, with nothing extra to pay later. Your written plan after the scan gives the exact cost."),
        ],
    },
    {
        "slug": "dentist-punjabi-bagh",
        "area": "Punjabi Bagh",
        "keyword": "Dentist near Punjabi Bagh",
        "distance": "about 3 km",
        "route": [
            ("By metro", "From Punjabi Bagh West take the Pink Line; Rajouri Garden is two stops away (ESI Basaidarapur, then Rajouri Garden). The clinic is a short walk from the station, above Rajmandir."),
            ("By car", "Drive down Ring Road or Club Road towards Rajouri Garden. The clinic is on the first floor of J 12/26 with a lift, and there is parking close by."),
        ],
        "intro": "Families from East and West Punjabi Bagh, Madipur and Shivaji Park come to our Rajouri Garden clinic for dental implants, full mouth implants, veneers and smile design. The CBCT 3D scanner and our own dental lab are on the same floor, so planning, surgery and the final teeth happen in one place.",
        "faq": [
            ("Is there a Dr Sobti's clinic in Punjabi Bagh?", "No. Our clinic is in Rajouri Garden, two stops from Punjabi Bagh West on the Pink Line, or a short drive."),
            ("What do Punjabi Bagh patients usually come for?", "Mostly single and full mouth dental implants with Dr Pushkar Sobti, and veneers and smile design with Dr Parul Sharma Sobti. Root canals, crowns and cleanings are done here too."),
            ("Is the implant quote all-inclusive?", "Yes. The written plan you get after the CBCT scan lists the full cost of your treatment, with nothing extra to pay later."),
        ],
    },
    {
        "slug": "dentist-naraina",
        "area": "Naraina",
        "keyword": "Dentist near Naraina",
        "distance": "about 2 km",
        "route": [
            ("By metro", "From Naraina Vihar take the Pink Line towards Majlis Park. Rajouri Garden is two stops away (Mayapuri, then Rajouri Garden). The clinic is a short walk from the station."),
            ("By car or auto", "Come up Ring Road past Mayapuri to Rajouri Garden. The clinic is on the first floor of J 12/26, above Rajmandir, with a lift and parking close by."),
        ],
        "intro": "Naraina Vihar, Naraina Village and Inderpuri are only a few minutes from our Rajouri Garden clinic. Patients from these colonies come to us for dental implants, veneers, root canals and regular check-ups, any day of the week.",
        "faq": [
            ("Is Dr Sobti's Dental Care in Naraina?", "No. The clinic is in Rajouri Garden, two stops from Naraina Vihar on the Pink Line."),
            ("Can I come on a Sunday?", "Yes. The clinic is open all seven days, 10 am to 7 pm, by appointment. Please call or WhatsApp first."),
            ("Do you make crowns and implant teeth in-house?", "Yes. Crowns, veneers and implant teeth are made in our own lab on the same floor, which saves visits and waiting time."),
        ],
    },
    {
        "slug": "dentist-kirti-nagar",
        "area": "Kirti Nagar and Moti Nagar",
        "keyword": "Dentist near Kirti Nagar and Moti Nagar",
        "distance": "about 2 to 3 km",
        "route": [
            ("By metro", "From Kirti Nagar take the Blue Line towards Dwarka. Rajouri Garden is three stops away (Moti Nagar, Ramesh Nagar, Rajouri Garden); from Moti Nagar it is two stops. The clinic is a short walk from the station."),
            ("By car or auto", "Drive along Najafgarh Road towards Rajouri Garden. The clinic is on the first floor of J 12/26 with a lift, and parking is close by."),
        ],
        "intro": "Patients from Kirti Nagar, Moti Nagar, DLF Capital Greens and Ramesh Nagar come to our Rajouri Garden clinic for dental implants, smile design with veneers, root canals and crowns. It is a short metro ride on the Blue Line.",
        "faq": [
            ("Do you have a clinic in Kirti Nagar or Moti Nagar?", "No. The clinic is in Rajouri Garden, two or three stops away on the Blue Line."),
            ("Who does veneers and smile design?", "Dr Parul Sharma Sobti. She plans veneers, whitening and bonding digitally first, so you see the result before treatment starts."),
            ("Can I message before visiting?", "Yes. Message us on WhatsApp or call the clinic. An in-clinic consultation is ₹700."),
        ],
    },
    {
        "slug": "dentist-patel-nagar-rajinder-nagar",
        "area": "Patel Nagar and Rajinder Nagar",
        "keyword": "Dentist near Patel Nagar and Rajinder Nagar",
        "distance": "about 5 to 6 km",
        "route": [
            ("By metro", "From Patel Nagar take the Blue Line towards Dwarka. Rajouri Garden is five stops away (Shadipur, Kirti Nagar, Moti Nagar, Ramesh Nagar, Rajouri Garden). From Rajendra Place it is six stops. The clinic is a short walk from the station."),
            ("By car", "Drive along Patel Road and Najafgarh Road towards Rajouri Garden. The clinic is on the first floor of J 12/26, above Rajmandir, with a lift and parking close by."),
        ],
        "intro": "Patients from East and West Patel Nagar, Old and New Rajinder Nagar and Karol Bagh travel to our Rajouri Garden clinic for dental implants, full mouth implants and smile design. Each implant case is planned on our own CBCT scan with guided surgery, and the teeth are made in our in-house lab.",
        "faq": [
            ("Is there a Dr Sobti's clinic in Patel Nagar or Rajinder Nagar?", "No. The clinic is in Rajouri Garden, on the same Blue Line as Patel Nagar and Rajendra Place."),
            ("Why travel to Rajouri Garden for implants?", "Dr Pushkar Sobti has placed more than 5,000 implants since 2009. The CBCT scan, the guided surgery and the lab that makes your implant teeth are all in one clinic, which keeps the number of visits low."),
            ("How many visits will I need?", "Usually a consultation with a CBCT scan, the surgery visit, and a visit for the final teeth after healing, plus short check-ups. Your written plan tells you exactly how many."),
        ],
    },
    {
        "slug": "dentist-pitampura",
        "area": "Pitampura and Netaji Subhash Place",
        "keyword": "Dentist near Pitampura and Netaji Subhash Place",
        "distance": "about 8 km by road",
        "route": [
            ("By metro", "From Netaji Subhash Place take the Pink Line; Rajouri Garden is four stops away (Shakurpur, Punjabi Bagh West, ESI Basaidarapur, Rajouri Garden). From Pitampura station, take the Red Line two stops to Netaji Subhash Place and change to the Pink Line."),
            ("By car", "Come down Ring Road past Punjabi Bagh to Rajouri Garden. The clinic is on the first floor of J 12/26, above Rajmandir, with a lift and parking close by."),
        ],
        "intro": "Patients from Pitampura and Netaji Subhash Place, including Kohat Enclave, Sandesh Vihar, Lok Vihar, Harsh Vihar, Shakti Vihar, Sainik Vihar, Saraswati Vihar and Pushpanjali Enclave, travel to our Rajouri Garden clinic for dental implants, full mouth implants and veneers. The clinic is four stops away on the Pink Line, about 20 to 25 minutes by car, and it is open every day.",
        "faq": [
            ("Is Dr Sobti's Dental Care in Pitampura?", "No. The clinic is in Rajouri Garden, four stops from Netaji Subhash Place on the Pink Line, or about 8 to 9 km by road."),
            ("What is included in the implant price?", "A single implant starts at ₹35,000. That includes the CBCT scan, guided surgery, a custom abutment and a zirconia crown, with nothing extra to pay later. Your written plan after the scan gives the exact cost."),
            ("Can I ask questions before travelling from Pitampura?", "Yes. Message us on WhatsApp or call the clinic before you make the trip."),
            ("How many trips does an implant need from Kohat Enclave or Saraswati Vihar?", "Usually three main visits: a consultation with the CBCT scan, the guided surgery, and the visit for the final tooth after healing, plus short check-ups. The scan, surgery and lab are all in one clinic, so you do not travel to three different places."),
        ],
    },
    {
        "slug": "dentist-tagore-garden",
        "area": "Tagore Garden",
        "keyword": "Dentist near Tagore Garden",
        "distance": "about 1.3 km",
        "drive": "about 5 minutes by car from Tagore Garden metro along Najafgarh Road",
        "route": [
            ("On foot or by auto", "From Tagore Garden metro station it is about 1.3 km east along Najafgarh Road to J Block, Rajouri Garden. Many people walk it in under 20 minutes; an auto or e-rickshaw takes a few minutes. The clinic is on the first floor of J 12/26, above Rajmandir, with a lift."),
            ("By metro", "Tagore Garden is one stop from Rajouri Garden on the Blue Line towards Noida or Vaishali. The clinic is a short walk from Rajouri Garden station."),
        ],
        "intro": "Tagore Garden, Tagore Garden Extension and Raghubir Nagar are next door to our clinic in Rajouri Garden: one metro stop, or about five minutes by car. For families this close, we are the neighbourhood dentist for check-ups, cleanings, fillings, root canals, children's teeth and crowns, as well as implants and smile design.",
        "faq": [
            ("How far is the clinic from Tagore Garden?", "About 1.3 km. It is one stop on the Blue Line, or about five minutes by car along Najafgarh Road to J 12/26, Rajouri Garden, above Rajmandir."),
            ("I have a toothache. Can I come in today?", "Call or WhatsApp the clinic first and tell the desk it is painful. They will give you the earliest slot that day or the next. The clinic is open every day, 10 am to 7 pm."),
            ("Do you see children?", "Yes. Children's check-ups, fillings and fluoride, with laughing gas for nervous children when it helps. See children's dentistry on this site."),
            ("Is there parking?", "Yes, there is parking close to the clinic, and a lift to the first floor."),
        ],
    },
    {
        "slug": "dentist-subhash-nagar",
        "area": "Subhash Nagar",
        "keyword": "Dentist near Subhash Nagar",
        "distance": "about 3.1 km by road",
        "drive": "about 12 minutes by car from Subhash Nagar metro",
        "route": [
            ("By metro", "From Subhash Nagar take the Blue Line towards Noida or Vaishali. Rajouri Garden is two stops (Tagore Garden, then Rajouri Garden). The clinic is a short walk from the station, above Rajmandir."),
            ("By car or auto", "Come east along Najafgarh Road past Tagore Garden into Rajouri Garden. Google Maps shows about 3.1 km and 12 minutes on a Saturday afternoon. The clinic is on the first floor of J 12/26 with a lift."),
        ],
        "intro": "Subhash Nagar, Meenakshi Garden and Ashok Nagar are two metro stops from our clinic in Rajouri Garden. Families from these colonies come to us for regular check-ups and cleaning, painful teeth, root canals, crowns made in our own lab, braces and aligners, and children's dentistry.",
        "faq": [
            ("Is there a Dr Sobti's clinic in Subhash Nagar?", "No. The clinic is in Rajouri Garden, two stops from Subhash Nagar on the Blue Line, or about 12 minutes by car."),
            ("Can a root canal be done in one visit?", "Often, yes, when the tooth is not badly infected. Some teeth need two visits. The dentist will tell you after an X-ray."),
            ("Can I get a crown made quickly?", "Many crowns are designed and milled in our own lab on the same floor, which cuts the waiting time compared with sending them to an outside lab."),
            ("Is the clinic open on Sunday?", "Yes. It is open all seven days, 10 am to 7 pm, by appointment. Please call or WhatsApp first."),
        ],
    },
    {
        "slug": "dentist-hari-nagar",
        "area": "Hari Nagar",
        "keyword": "Dentist near Hari Nagar",
        "distance": "about 2.7 km by road",
        "drive": "about 9 minutes by car from Hari Nagar Ghanta Ghar (Clock Tower)",
        "route": [
            ("By car or auto", "From the Ghanta Ghar (Clock Tower) in Hari Nagar, Google Maps routes you via Shaheed Mangal Pandey Marg into Rajouri Garden: about 2.7 km and 9 minutes on a Saturday afternoon. The clinic is on the first floor of J 12/26, above Rajmandir, with a lift and parking close by."),
            ("By metro", "Hari Nagar has no metro station of its own. Take an auto to Tilak Nagar or Subhash Nagar on the Blue Line and ride towards Noida or Vaishali to Rajouri Garden, or to Mayapuri on the Pink Line, one stop from Rajouri Garden."),
        ],
        "intro": "Hari Nagar, Nanak Pura and the colonies around the Ghanta Ghar are under ten minutes by car from our clinic in Rajouri Garden. People from Hari Nagar come to us for check-ups and cleaning, painful teeth, root canals, crowns, wisdom tooth removal, jaw pain and children's dentistry, any day of the week.",
        "faq": [
            ("Is there a Dr Sobti's clinic in Hari Nagar?", "No. The clinic is in Rajouri Garden, about 2.7 km from the Hari Nagar Ghanta Ghar, or about 9 minutes by car."),
            ("Who removes wisdom teeth?", "Dr Pushkar Sobti, who does the clinic's oral surgery. A scan is taken first when the tooth is close to the nerve."),
            ("My jaw clicks and hurts. Can you help?", "Yes. The clinic checks the bite and the jaw joint, and treats jaw pain with night guards, splints and bite correction."),
            ("Can older family members manage the visit?", "Yes. The clinic is on the first floor with a lift, and parking is close by."),
        ],
    },
]

WEST_DELHI_NEARBY = [
    ("Tagore Garden", "One stop west on the Blue Line, or a few minutes by auto."),
    ("Ramesh Nagar and Moti Nagar", "One and two stops east on the Blue Line."),
    ("Subhash Nagar", "Two stops west on the Blue Line."),
    ("Punjabi Bagh", "Two stops north on the Pink Line (Punjabi Bagh West), or a short drive."),
    ("Kirti Nagar", "Three stops east on the Blue Line."),
    ("Mayapuri and Naraina", "One and two stops south on the Pink Line."),
    ("Hari Nagar", "A short drive by car or auto."),
]

WEST_DELHI_FAQ = [
    ("Where is Dr Sobti's Dental Care in West Delhi?", "At J 12/26, First Floor, Rajouri Garden, New Delhi 110027, above Rajmandir. It is a short walk from Rajouri Garden metro station, where the Blue and Pink lines meet, so it is easy to reach from most of West Delhi."),
    ("How do I choose the best dentist in West Delhi?", "Look for a dentist who examines you properly before quoting, explains your options and gives a written plan, has the scans and equipment for your treatment in the clinic, sterilises instruments properly, and has steady, detailed reviews from real patients. Check the doctor's Dental Council registration too. Ours are A-7647 (Dr Pushkar Sobti) and A-8604 (Dr Parul Sharma Sobti)."),
    ("Who are the dentists at the clinic?", "Dr Pushkar Sobti, implantologist, in practice since 2009 with more than 5,000 implants placed, and Dr Parul Sharma Sobti, aesthetic dentist, who looks after smile design, veneers, whitening and everyday dentistry. Both see patients by prior appointment."),
    ("Is the clinic open on Sunday?", "Yes. It is open all seven days, 10 am to 7 pm. Dr Pushkar Sobti and Dr Parul Sharma Sobti see patients by prior appointment, so please call or WhatsApp first."),
    ("Do you treat tooth pain the same day?", "Usually, yes. Call the clinic and we will fit you in as early as we can. Most toothaches are sorted with a root canal, a filling or an extraction once the tooth has been examined and, if needed, x-rayed."),
    ("Do you see children?", "Yes. Children are seen for check-ups, fillings, baby-tooth problems and early orthodontic checks. Laughing gas is available for nervous children."),
    ("Which treatments do patients from across West Delhi come for?", "Mostly dental implants and full mouth implants with Dr Pushkar Sobti, and veneers, whitening and smile design with Dr Parul Sharma Sobti, along with root canals, crowns, fillings, cleanings, wisdom teeth and children's dentistry."),
    ("Does the clinic have its own scanner and lab?", "Yes. A CBCT 3D scanner, a dental microscope and an in-house lab, Titanium Arts Dental Studio, with three milling machines and two furnaces, are all on the same floor. Many crowns are made and fitted without sending anything outside."),
    ("How are the reviews?", f"The Rajouri Garden clinic is rated {CLINIC['rating']} out of 5 from {CLINIC['review_count']} Google reviews. Patients most often mention clear explanations before treatment, painless procedures and the in-house scan and lab."),
    ("How much does a consultation cost?", "An in-clinic consultation with an examination and a written plan is ₹700."),
]


AREA_TREATMENTS = """<ul>
  <li><a href="/toothache-emergency-dentist-rajouri-garden.html">Tooth pain and dental emergencies</a>, open 7 days</li>
  <li><a href="/tooth-filling-rajouri-garden.html">Tooth-coloured fillings</a> and <a href="/tooth-extraction-rajouri-garden.html">gentle extractions</a></li>
  <li><a href="/teeth-cleaning-cost-delhi.html">Teeth cleaning, scaling and air polishing</a> and <a href="/gum-treatment-rajouri-garden.html">gum treatment</a></li>
  <li><a href="/dentures-rajouri-garden.html">Dentures</a>: full, partial and repairs</li>
  <li><a href="/zirconia-crowns-delhi.html">Zirconia crowns</a> and <a href="/dental-bridge-delhi.html">dental bridges</a>, made in our own lab</li>
  <li><a href="/root-canal-cost-delhi.html">Root canal treatment</a>, often in a single sitting</li>
  <li><a href="/kids-dentist-delhi.html">Children's dentistry</a>, with laughing gas for nervous children</li>
  <li><a href="/wisdom-tooth-removal-cost-delhi.html">Wisdom tooth removal</a> with Dr Pushkar Sobti</li>
  <li><a href="/tmj-jaw-pain-treatment-delhi.html">Jaw pain and TMJ</a>: bite checks, night guards and splints</li>
  <li><a href="https://dentalimplantsdelhi.com/">Dental implants in Delhi</a> with Dr Pushkar Sobti</li>
</ul>"""


IMPLANT_AREA = {  # matching implant area pages on dentalimplantsdelhi.com (added 28 Nov 2026)
    "dentist-janakpuri": "janakpuri", "dentist-vikaspuri": "vikaspuri", "dentist-paschim-vihar": "paschim-vihar",
    "dentist-tilak-nagar": "tilak-nagar", "dentist-kirti-nagar": "moti-nagar", "dentist-punjabi-bagh": "punjabi-bagh",
    "dentist-pitampura": "pitampura", "dentist-patel-nagar-rajinder-nagar": "karol-bagh",
}


def area_links_html(skip=""):
    items = "".join(f'<li><a href="/{a["slug"]}.html">Patients from {e(a["area"])}</a></li>' for a in AREAS if a["slug"] != skip)
    return f'<ul>{items}<li><a href="/dentist-west-delhi.html">Dentist in West Delhi: all areas</a></li></ul>'


def why_cards():
    return f"""<div class="grid g3">
  <article class="card"><h3>Implants planned in 3D</h3><p>Dr Pushkar Sobti has placed more than 5,000 implants since 2009. Every case is planned on the clinic's own CBCT scan, with guided surgery. <a href="{IMPLANTS}/">Dental implants in Delhi →</a></p></article>
  <article class="card"><h3>Smile design</h3><p>Dr Parul Sharma Sobti plans veneers, whitening and bonding digitally first, so you see the result before treatment. <a href="{SMILE}/">Smile design →</a></p></article>
  <article class="card"><h3>Our own lab</h3><p>Crowns, veneers and implant teeth are made in <a href="/lab.html">our in-house lab</a> on the same floor, which saves visits and waiting time.</p></article>
</div>"""


def page_area(a):
    route = "".join(f"<div class=\"card\"><h3>{e(t)}</h3><p>{e(d)}</p></div>" for t, d in a["route"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(ans)}</p></details>" for q, ans in a["faq"])
    implant_note = (f'<p style="margin-top:14px">Planning dental implants? See <a href="{IMPLANTS}/dental-implants-{IMPLANT_AREA[a['slug']]}/">dental implants for patients from {e(a['area'])}</a>: route, visits and questions, on Dr Pushkar Sobti&#39;s implant site.</p>'
                    if a["slug"] in IMPLANT_AREA else "")
    drive = (f'<p class="muted" style="margin-top:18px">It takes {e(a["drive"])} (Google Maps, checked on a weekday late morning). Allow more time in the evening rush.</p>'
             if a.get("drive") else "")
    guide = ""
    if a.get("guide"):
        cards = "".join(f"<div class=\"card\"><h3>{e(t)}</h3><p>{d}</p></div>" for t, d in a["guide"])
        guide = f"""
<section class="tint"><div class="wrap">
  <div class="section-head"><h2>Choosing a dentist when you live in {e(a['area'])}</h2><p class="lead">{e(a.get('guide_lead', ''))}</p></div>
  <div class="grid g2">{cards}</div>
</div></section>"""
    doctors = ""
    if a.get("doctors"):
        doctors = f"""
<section><div class="wrap">
  <div class="section-head"><h2>The dentists {e(a['area'])} patients see</h2><p class="lead">Two dentists work at the Rajouri Garden clinic. Both see patients by appointment, so call or WhatsApp to book.</p></div>
  {doctors_html()}
</div></section>"""
    h1 = a.get("h1") or f"{e(a['keyword'])}: Dr Sobti's Dental Care, Rajouri Garden"
    return pagehead(h1, f"Patients from {a['area']}",
                    e(a["intro"])) + guide + doctors + f"""
<section><div class="wrap">
  <div class="section-head"><h2>Getting here from {e(a['area'])}</h2><p class="lead">Our <a href="/">dental clinic in Rajouri Garden</a> is {a['distance']} from {e(a['area'])}. It is open every day, 10 am to 7 pm, by appointment.</p></div>
  <div class="grid g2">{route}</div>
  {drive}
</div></section>
<section><div class="wrap" style="max-width:860px">
  <div class="section-head"><h2>What people from {e(a['area'])} come to us for</h2></div>
  {AREA_TREATMENTS}
  {implant_note}
</div></section>
<section class="tint"><div class="wrap">
  <div class="section-head"><h2>Why patients from {e(a['area'])} choose us</h2></div>
  {why_cards()}
  <p style="margin-top:22px"><span class="stars">★★★★★</span> Rated {CLINIC['rating']} from {CLINIC['review_count']} Google reviews. <a href="/reviews.html">Read the reviews →</a></p>
</div></section>
<section><div class="wrap">{visit_html()}</div></section>
<section class="tint"><div class="wrap" style="max-width:860px">
  <div class="section-head"><h2>Questions from {e(a['area'])} patients</h2></div>
  {faq}
  <h3 style="margin-top:28px">Patients from other areas</h3>
  {area_links_html(a['slug'])}
</div></section>
{cta_band()}"""


WEST_DELHI_CHOOSE = [
    ("A proper examination before any quote", "A good dentist looks, x-rays or scans first and then talks about cost. At our clinic every plan comes in writing after the examination, with the options explained."),
    ("The right equipment in the clinic", "For implants and difficult root canals, a CBCT 3D scan and a microscope matter. Both are in our Rajouri Garden clinic, so you are not sent across town for a scan."),
    ("Experience in what you need", "Ask how many cases of your kind the dentist has done. Dr Pushkar Sobti has placed more than 5,000 implants since 2009; Dr Parul Sharma Sobti focuses on smile design and everyday dentistry."),
    ("Clean, safe instruments", "Instruments are sterilised in a Class B autoclave and single-use items are used once. You are welcome to ask to see how it is done."),
    ("Real, steady reviews", "Read what patients say about the treatment you need. Our Rajouri Garden clinic is rated %s from %s Google reviews." % (CLINIC['rating'], CLINIC['review_count'])),
    ("Easy to reach, easy to come back to", "Most treatments take more than one visit. We are at Rajouri Garden metro, open all seven days, with a lift and parking close by."),
]


def page_west_delhi():
    areas = "".join(
        f'<div class="card"><h3><a href="/{a["slug"]}.html">{e(a["area"])}</a></h3><p>{e(a["route"][0][1] if a["route"][0][0] == "By metro" else a["route"][1][1])}</p></div>'
        for a in AREAS)
    near = "".join(f"<li><strong>{e(n)}</strong>: {e(d)}</li>" for n, d in WEST_DELHI_NEARBY)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(ans)}</p></details>" for q, ans in WEST_DELHI_FAQ)
    choose = "".join(f'<article class="card"><h3>{e(t)}</h3><p>{e(d)}</p></article>' for t, d in WEST_DELHI_CHOOSE)
    reviews = review_cards([r for r in REVIEWS if r[3] == "rg"][:6])
    return pagehead("Dentist in West Delhi, at Rajouri Garden metro", "West Delhi",
                    "Dr Sobti's Dental Care is a family dental practice in the middle of West Delhi: implants, root canals, fillings, cleanings, children's dentistry and smile design under one roof, with our own 3D scanner and lab. Open all seven days, 10 am to 7 pm.") + f"""
<section><div class="wrap" style="max-width:860px">
  <div class="prose">
  <p>People searching for the best dentist in West Delhi usually want three things: a dentist who explains before treating, treatment that doesn't hurt more than it has to, and a clinic they can reach easily. Our clinic at J 12/26, Rajouri Garden sits where the Blue and Pink metro lines meet, so patients come to us from Punjabi Bagh, Tilak Nagar, Janakpuri, Vikaspuri, Paschim Vihar and the colonies in between.</p>
  <p>The Sobti family has looked after teeth in West Delhi since 1982, when our first clinic opened in Vishnu Garden. The Rajouri Garden clinic opened in 2024 and is rated {CLINIC['rating']} from {CLINIC['review_count']} Google reviews.</p>
  </div>
</div></section>
<section class="tint"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Our dentists</div><h2>Who will treat you</h2></div>
  {doctors_html()}
</div></section>
<section><div class="wrap">
  <div class="section-head"><div class="eyebrow">A short guide</div><h2>How to choose the best dentist in West Delhi for you</h2><p class="lead">"Best" depends on what you need. These are the things worth checking at any clinic, and how we handle each one.</p></div>
  <div class="grid g3">{choose}</div>
</div></section>
<section class="tint"><div class="wrap" style="max-width:860px">
  <div class="section-head"><div class="eyebrow">Treatments</div><h2>Everyday and specialist dentistry in one place</h2></div>
  {AREA_TREATMENTS}
  <p style="margin-top:14px">For smile design, veneers and whitening, see <a href="{SMILE}/">Dr Parul Sharma Sobti's smile design site</a>. For implants, see <a href="{IMPLANTS}/dental-implants-west-delhi/">dental implants for West Delhi patients</a>.</p>
</div></section>
<section><div class="wrap">
  <div class="section-head"><div class="eyebrow">Equipment</div><h2>A 3D scanner, a microscope and our own lab</h2>
  <p class="lead">A CBCT 3D scanner and a dental microscope are in the treatment rooms. Crowns, bridges, veneers and implant teeth are made at <a href="/lab.html">Titanium Arts Dental Studio, our in-house lab</a>, on the same floor. Cleanings use air polishing, which few clinics nearby offer.</p></div>
  {machine_grid(LAB_MACHINES)}
</div></section>
<section class="tint"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Reviews</div><h2>What West Delhi patients say</h2><p class="lead">In their own words, from Google. <a href="/reviews.html">Read more reviews</a>.</p></div>
  <div class="grid g3">{reviews}</div>
</div></section>
<section><div class="wrap">
  <div class="section-head"><h2>Getting here from your area</h2><p class="lead">Implant patients: see <a href="{IMPLANTS}/dental-implants-west-delhi/">travel times to our implant clinic from each area</a>.</p></div>
  <div class="grid g2">{areas}</div>
</div></section>
<section class="tint"><div class="wrap" style="max-width:860px">
  <div class="section-head"><h2>Close by</h2><p class="lead">Rajouri Garden station is where the Blue and Pink lines meet, so these colonies are only a stop or two away.</p></div>
  <ul>{near}</ul>
</div></section>
<section><div class="wrap">{visit_html()}</div></section>
<section class="tint"><div class="wrap" style="max-width:860px">
  <div class="section-head"><h2>Questions</h2></div>
  {faq}
</div></section>
{cta_band()}"""


def page_treatment(t):
    """Hub treatment page (local intent); the in-depth guide is on the doctor's site."""
    secs = "".join(f"<h2>{h}</h2>{body}" for h, body in t["sections"])
    facts = "".join(f"<li><strong>{e(k)}</strong>: {e(v)}</li>" for k, v in t["facts"])
    steps = "".join(f"<li><h3>{e(a)}</h3><p class=\"muted\">{e(b)}</p></li>" for a, b in t["steps"])
    hero_f, hero_c = t["hero"]
    photos = (f"""<section class="tint"><div class="wrap">
  <div class="section-head"><div class="eyebrow">Our work</div><h2>{e(t['photos_title'])}</h2>
  <p class="lead">Made at Titanium Arts Dental Studio, our in-house lab, for patients of the clinic.</p></div>
  {photo_grid(t['photos'])}
</div></section>""" if t["photos"] else "")
    machines = (f"""<section><div class="wrap">
  <div class="section-head"><div class="eyebrow">Equipment</div><h2>The machines in our lab</h2>
  <p class="lead">Three milling machines and two furnaces, on the same floor as the treatment rooms. <a href="/lab.html">See the lab</a>.</p></div>
  {machine_grid(LAB_MACHINES)}
</div></section>""" if t["machines"] else "")
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    g_url, g_label, g_text = t["guide"]
    return pagehead(e(t["h1"]), t["crumb"], e(t["lead"])) + f"""
<section><div class="wrap grid g2">
  <div class="prose">{secs}</div>
  <div>
    <figure style="margin:0 0 22px"><img src="/assets/img/{hero_f}" alt="{e(hero_c)}" width="1200" height="900" loading="lazy" style="width:100%;height:auto;border-radius:16px"><figcaption class="muted">{e(hero_c)}</figcaption></figure>
    <div class="pricebox"><h3>At a glance</h3><ul>{facts}<li><strong>Patients from</strong>: Rajouri Garden and <a href="/dentist-west-delhi.html">across West Delhi</a></li></ul>
    <p class="muted" style="margin:12px 0 0">Every plan comes with a written estimate after your examination.</p></div>
  </div>
</div></section>
<section class="tint"><div class="wrap">
  <div class="section-head"><div class="eyebrow">At our clinic</div><h2>How it works, step by step</h2></div>
  <ol class="steps">{steps}</ol>
</div></section>
{photos}
{machines}
<section class="tint"><div class="wrap">
  <div class="section-head"><div class="eyebrow">On video</div><h2>Watch it explained</h2></div>
  {video_grid(t['videos'])}
</div></section>
<section><div class="wrap grid g2">
  <article class="card"><h3>{e(g_label)}</h3><p class="muted">{e(g_text)}</p><p><a href="{g_url}" rel="noopener">Open the full guide →</a></p></article>
  <article class="card"><h3>Ask before you visit</h3><p class="muted">Message us on WhatsApp or call the clinic with your questions, and book a visit when you are ready.</p><p><a href="{wa('I would like to ask about ' + t['crumb'].lower() + '.')}" data-track="whatsapp">WhatsApp {CLINIC['wa_display']} →</a></p></article>
</div></section>
<section class="tint"><div class="wrap">{visit_html()}</div></section>
<section><div class="wrap" style="max-width:860px">
  <div class="section-head"><h2>Questions</h2></div>
  {faq}
</div></section>
{VIDEO_JS}
{cta_band()}"""


def treatment_ld(t):
    name, alt, price = t["procedure"]
    proc = {"@type": "MedicalProcedure", "name": name, "alternateName": alt, "url": f"{SITE}/{t['slug']}",
            "image": [f"{SITE}/assets/img/{t['hero'][0]}"] + [f"{SITE}/assets/img/{f}" for f, _ in t["photos"]],
            "offers": {"@type": "Offer", "priceCurrency": "INR", "price": str(price), "offeredBy": {"@id": f"{SITE}/#clinic"}}}
    return [crumbs_schema(t["slug"], t["crumb"]), faq_schema(t["faq"]), proc] + video_ld(t["videos"], t["slug"])


# ---------------- General dentistry pages (moved from drparulssobti.com, 22 Nov 2026) ----------------

GENERAL_WHY = [
    ("Our own lab", "Crowns, bridges and appliances are made at Titanium Arts Dental Studio, our lab on the same floor."),
    ("CBCT on site", "3D scans are taken in the clinic, so you don't have to go to a scan centre."),
    ("Dental microscope", "Root canals and fine surgical work are done under magnification."),
    ("Laughing gas", "Nitrous oxide sedation for nervous adults and children."),
    ("Sterilisation", "Instruments go through a Class B autoclave, following ADA infection-control guidelines."),
    ("Same-day work", "Many crowns, root canals and whitening visits finish in one sitting."),
]


def wa_topic(topic):
    """WhatsApp link whose first line names the page, so the desk sees which ad page a chat came from."""
    from urllib.parse import quote
    return f'{CLINIC["wa_link"]}?text={quote(f"Hi, I found you on Google – {topic}")}'


def _paras(blocks):
    return "".join("<ul>" + "".join(f"<li>{x}</li>" for x in b) + "</ul>" if isinstance(b, list) else f"<p>{b}</p>"
                   for b in blocks)


def _plain(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def page_general(g):
    link = wa_topic(g["wa"])
    secs = "".join(f"<h2>{h}</h2>{_paras(b)}" for h, b in g["sections"])
    facts = "".join(f"<li><strong>{k}</strong>: {v}</li>" for k, v in g["facts"])
    why = "".join(f'<article class="card"><h3>{e(t)}</h3><p class="muted">{e(d)}</p></article>' for t, d in GENERAL_WHY)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in g["faq"])
    vids = GENERAL_VIDEOS.get(g["slug"], [])
    videos = (f"""<section class="tint"><div class="wrap">
  <div class="section-head"><div class="eyebrow">On video</div><h2>Watch it explained</h2></div>
  {video_grid(vids)}
</div></section>
{VIDEO_JS}""" if vids else "")
    # Call first (Dr, 6 Dec 2026: someone in pain should call straight away to tell the problem and book).
    buttons = (f'</p><p class="actions" style="margin-top:22px"><a class="btn" href="tel:{CLINIC["phone_tel"]}" data-track="call">Call now: {CLINIC["phone_display"]}</a>'
               f'<a class="btn ghost" href="{link}" data-track="whatsapp">WhatsApp {CLINIC["wa_display"]}</a></p>'
               f'<p class="muted" style="margin-top:10px">Tell us the problem on the phone and the front desk books your visit. Open 7 days, 10 am to 7 pm.')
    if g.get("prices"):  # starting prices only, never exact costs (Dr, 22 Nov 2026)
        rows = "".join(f"<li><strong>{e(i)}</strong>: {e(v)}</li>" for i, v in g["prices"])
        price_box = f"""<div class="pricebox"><h3>Starting prices</h3><ul>{rows}</ul>
    <p class="muted" style="margin:12px 0 0">These are starting prices. The exact cost depends on your teeth and is given in writing after the doctor examines you. Ask on <a href="{link}">WhatsApp {CLINIC['wa_display']}</a> or call <a href="tel:{CLINIC['phone_tel']}">{CLINIC['phone_display']}</a>.</p></div>"""
    else:
        price_box = f"""<div class="pricebox"><h3>Cost</h3><p>Every mouth is different, so we don't list prices here. Send a message on <a href="{link}">WhatsApp {CLINIC['wa_display']}</a> or call <a href="tel:{CLINIC['phone_tel']}">{CLINIC['phone_display']}</a>. Tell us what you need, and a photo or X-ray helps if you have one. The front desk checks with the doctor and gets back to you with the cost.</p>
    <p class="muted" style="margin:12px 0 0">After your check-up you get the full cost in writing, before anything is done.</p></div>"""
    return pagehead(e(g["h1"]), g["name"], e(g["intro"]) + buttons) + f"""
<section><div class="wrap grid g2">
  <div class="prose">{secs}</div>
  <div>
    {price_box}
    <div class="pricebox" style="margin-top:18px"><h3>At a glance</h3><ul>{facts}
      <li><strong>Where</strong>: {e(ADDRESS_LINE)}, above Rajmandir</li>
      <li><strong>Timings</strong>: open 7 days, 10 am to 7 pm</li>
      <li><strong>Patients from</strong>: Rajouri Garden and <a href="/dentist-west-delhi.html">across West Delhi</a></li></ul></div>
  </div>
</div></section>
<section class="tint"><div class="wrap">
  <div class="section-head"><div class="eyebrow">At our clinic</div><h2>What you get at Dr Sobti's Dental Care</h2></div>
  <div class="grid g3">{why}</div>
</div></section>
{videos}
<section><div class="wrap" style="max-width:860px">
  <div class="section-head"><h2>Questions</h2><p class="muted">Ask anything else on <a href="{link}">WhatsApp</a>.</p></div>
  {faq}
  <p class="actions" style="margin-top:24px"><a class="btn" href="tel:{CLINIC['phone_tel']}" data-track="call">Call {CLINIC['phone_display']}</a><a class="btn ghost" href="{link}" data-track="whatsapp">{e(g["cta"])} on WhatsApp</a></p>
</div></section>"""


def general_ld(g):
    return ([crumbs_schema(g["slug"], g["name"]), faq_schema([(q, _plain(a)) for q, a in g["faq"]]),
             {"@type": "MedicalProcedure", "name": g["name"], "url": f"{SITE}/{g['slug']}"}]
            + video_ld(GENERAL_VIDEOS.get(g["slug"], []), g["slug"]))


def page_privacy():
    return pagehead("Privacy policy", "Privacy policy",
                    "How Dr Sobti's Dental Care uses the details you share with us.") + f"""<section><div class="wrap prose">
<p>This policy covers this website, our WhatsApp numbers and the enquiry forms in our Facebook and Instagram ads. Last updated 25 November 2026.</p>
<h2>What we collect</h2>
<p>When you message us, call us or fill in one of our enquiry forms, we receive the details you give us: usually your name, phone number, the area you live in, and the dental problem you want help with.</p>
<h2>How we use it</h2>
<p>We use these details only to reply to you, to call you back, to book and remind you about appointments, and to plan your treatment. We do not sell or rent your details to anyone, and we do not share them with other clinics.</p>
<h2>Who sees it</h2>
<p>Only our doctors and front desk team. Your details are kept in our clinic records and lead sheets, which only the clinic team can open. Facebook, Instagram, WhatsApp and Google handle the messages and forms you send through them under their own privacy policies.</p>
<h2>Visit statistics</h2>
<p>This website uses Google Analytics to count visits and see which pages are read, so we can improve the site. It records things like the page, the time and the type of device, not your name or phone number. You can block it with your browser's privacy settings.</p>
<h2>Health information</h2>
<p>Anything you tell us about your teeth or health is kept confidential and is used only for your care.</p>
<h2>Your choices</h2>
<p>You can ask us at any time to stop contacting you, or to delete the details you sent us. Message us on WhatsApp at {CLINIC['wa_display']}, call {CLINIC['phone_display']} or email <a href="mailto:{CLINIC['email']}">{CLINIC['email']}</a>.</p>
<h2>Contact</h2>
<p>{e(CLINIC['name'])}, {e(CLINIC['street'])}, {e(CLINIC['locality'])}, {e(CLINIC['region'])} {CLINIC['postcode']}.</p>
</div></section>"""


def page_404():
    return f"""<section class="pagehead"><div class="wrap"><h1>Page not found</h1>
<p class="lead">The page you were looking for is not here. Try the <a href="/">home page</a>, our <a href="/treatments.html">treatments</a> or <a href="/contact.html">contact details</a>.</p></div></section>"""


PAGES = [
    ("index.html", "Dentist in Rajouri Garden, West Delhi: Dental Clinic Open 7 Days | Dr Sobti's Dental Care",
     "Dentist in Rajouri Garden: Dr Sobti's Dental Care, J 12/26, above Rajmandir. Tooth pain, root canals, fillings, cleaning, children's dentistry, implants and smile design. Open 7 days, 10 am to 7 pm. Call 87449 85976.",
     page_home, "index.html", [faq_schema(HOME_FAQ)], 1.0),
    ("about.html", "About Us and Our Dentists | Dr Sobti's Dental Care, Rajouri Garden",
     "Meet Dr Pushkar Sobti (implantologist) and Dr Parul Sharma Sobti (aesthetic dentist), and see inside the clinic in Rajouri Garden: CBCT, dental microscope and in-house lab.",
     page_about, "about.html", [crumbs_schema("about.html", "About us")], 0.8),
    ("treatments.html", "Dental Treatments in Rajouri Garden | Dr Sobti's Dental Care",
     "Implants, full mouth implants, veneers, teeth whitening, aligners, braces, root canal, crowns, cleaning and children's dentistry at Dr Sobti's Dental Care, Rajouri Garden.",
     page_treatments, "treatments.html", [crumbs_schema("treatments.html", "Treatments")], 0.9),
    ("lab.html", "In-House Dental Lab in Rajouri Garden: Titanium Arts Dental Studio | Dr Sobti's",
     "Crowns, veneers and implant teeth made on site at Titanium Arts Dental Studio, the in-house digital lab of Dr Sobti's Dental Care, Rajouri Garden. Same-day crowns for many patients.",
     page_lab, "about.html", [crumbs_schema("lab.html", "Our lab")] + video_ld(LAB_VIDEOS, "lab.html"), 0.6),
    ("reviews.html", "Patient Reviews | Dr Sobti's Dental Care, Rajouri Garden",
     f"Rated {CLINIC['rating']} by {CLINIC['review_count']} patients on Google. Read what patients say about implants, root canals, cleanings and smile work at Dr Sobti's Dental Care, Rajouri Garden.",
     page_reviews, "reviews.html", [crumbs_schema("reviews.html", "Reviews")], 0.6),
    ("videos.html", "Videos: Clinic Tour, Patient Stories and Our Lab | Dr Sobti's Dental Care",
     "Watch a tour of Dr Sobti's Dental Care, Rajouri Garden, patient testimonials, and crowns and bridges made in our in-house lab, plus implant and smile makeover videos.",
     page_videos, "about.html", [crumbs_schema("videos.html", "Videos")] + video_ld([i for _, _, l in CLINIC_VIDEOS for i in l], "videos.html"), 0.6),
    ("contact.html", "Contact, Timings and Directions | Dr Sobti's Dental Care, Rajouri Garden",
     "J 12/26, First Floor, Rajouri Garden, New Delhi 110027, above Rajmandir. Open 7 days, 10 am to 7 pm. Call +91 87449 85976 or WhatsApp +91 80767 77307.",
     page_contact, "contact.html", [crumbs_schema("contact.html", "Contact"), faq_schema(CONTACT_FAQ)], 0.8),
    ("booking.html", "Book an Appointment | Dr Sobti's Dental Care, Rajouri Garden",
     "Book a dental appointment at Dr Sobti's Dental Care, Rajouri Garden, on WhatsApp or by phone. In-clinic consultation ₹700.",
     page_booking, "booking.html", [crumbs_schema("booking.html", "Book")], 0.7),
    ("faq.html", "Clinic Facts, Prices and FAQ | Dr Sobti's Dental Care, Rajouri Garden",
     "Timings, address, doctors, implant and treatment prices, and answers to common questions about Dr Sobti's Dental Care, J 12/26 Rajouri Garden, New Delhi. Open 7 days.",
     page_faq, "contact.html", [crumbs_schema("faq.html", "FAQ"), faq_schema(FAQ_ALL)], 0.8),
    ("privacy-policy.html", "Privacy Policy | Dr Sobti's Dental Care, Rajouri Garden",
     "How Dr Sobti's Dental Care, Rajouri Garden uses the name, phone number and details you share by WhatsApp, phone or our ad enquiry forms.",
     page_privacy, "contact.html", [crumbs_schema("privacy-policy.html", "Privacy policy")], 0.2),
]


PAGES.append(("dentist-west-delhi.html", "Best Dentist in West Delhi | Dr Sobti's Dental Care",
              f"Looking for the best dentist in West Delhi? Dr Pushkar Sobti and Dr Parul Sharma Sobti at Rajouri Garden metro: root canals, fillings, implants, kids and smile design. Rated {CLINIC['rating']} from {CLINIC['review_count']} Google reviews. Open 7 days.",
              page_west_delhi, "contact.html", [crumbs_schema("dentist-west-delhi.html", "West Delhi"), faq_schema(WEST_DELHI_FAQ)], 0.8))
for _a in AREAS:
    PAGES.append((f"{_a['slug']}.html", _a.get("title") or f"{_a['keyword']} | Dr Sobti's Dental Care, Rajouri Garden",
                  _a.get("desc") or f"Dentist for {_a['area']} patients: Dr Sobti's Dental Care, J 12/26 Rajouri Garden, {_a['distance']} away. Implants, smile design, root canals. Open 7 days, 10 am to 7 pm.",
                  (lambda a=_a: page_area(a)), "contact.html",
                  [crumbs_schema(f"{_a['slug']}.html", f"Patients from {_a['area']}"), faq_schema(_a["faq"])], 0.6))

for _t in TREATMENT_PAGES:
    PAGES.append((_t["slug"], _t["title"], _t["desc"], (lambda t=_t: page_treatment(t)), "treatments.html", treatment_ld(_t), 0.8))
for _g in GENERAL_PAGES:
    PAGES.append((_g["slug"], _g["title"], _g["desc"], (lambda g=_g: page_general(g)), "treatments.html", general_ld(_g), 0.8))


if LIVE_BRANCHES:
    PAGES.append(("clinics.html", "Our Clinics in Rajouri Garden and West Delhi | Dr Sobti's Dental Care",
                  f"{BRAND['story']} Addresses, phone numbers and timings for every Dr Sobti's clinic.",
                  page_clinics, "about.html", [crumbs_schema("clinics.html", "Our clinics")], 0.6))
    for _b in LIVE_BRANCHES:
        PAGES.append((f"{_b['slug']}.html", f"{_b['name']}, {_b['area']}, New Delhi: Timings and Directions",
                      f"{_b['name']}, {_b['street']}, New Delhi {_b['postcode']}. Call {_b['phone_display']}. A branch of {BRAND['name']}.",
                      (lambda b=_b: page_branch(b)), "about.html",
                      [branch_schema(_b), crumbs_schema(f"{_b['slug']}.html", _b["area"])], 0.5))


REDIRECTS = {
    "home": "/", "index": "/",
    "about-us": "/about.html", "our-team": "/about.html#doctors", "team": "/about.html#doctors", "doctors": "/about.html#doctors",
    "services": "/treatments.html", "our-services": "/treatments.html", "treatment": "/treatments.html",
    "testimonials": "/reviews.html", "gallery": "/about.html#clinic",
    "contact-us": "/contact.html", "appointment": "/booking.html", "book-appointment": "/booking.html", "book": "/booking.html",
    # Old-site pages Google still lists (site: search, 5 Nov 2026); they 404 without these.
    "our-doctors.html": "/about.html#doctors", "Pushkar-Sobti.html": "/about.html#doctors",
    "services.html": "/treatments.html", "impaction.html": "/treatments.html",
    "cosmetic-dental-fillings.html": "/treatments.html", "gallery.html": "/about.html#clinic",
    "Careers.html": "/contact.html",
    # Old-site blog page Google crawled in Jul 2026 (Search Console, 9 Nov 2026).
    "blog.html": "/blog/",  # /blog/ is now the clinic blog (Dr, 22 Nov 2026)
}


# From the clinic blog (clinic_blog.py, content/blog/): general-treatment posts, date-gated.
PAGES.extend(clinic_blog.pages(SITE, (pagehead, wa, crumbs_schema, faq_schema)))
if not clinic_blog.posts():  # until the first post is due, keep the old blog addresses pointing somewhere useful
    REDIRECTS.update({"blog.html": "/treatments.html", "blog": "/treatments.html"})


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "assets", OUT / "assets")
    for path, title, desc, fn, current, ld, _ in PAGES:
        (OUT / path).parent.mkdir(parents=True, exist_ok=True)
        (OUT / path).write_text(layout(path, title, desc, fn(), current, ld), encoding="utf-8")
    (OUT / "404.html").write_text(
        layout("404.html", "Page not found | Dr Sobti's Dental Care", "Page not found.", page_404(), "")
        .replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"'), encoding="utf-8")
    urls = "".join(
        f"<url><loc>{SITE}/{'' if p == 'index.html' else (p[:-10] if p.endswith('/index.html') else p)}</loc><lastmod>{UPDATED}</lastmod><priority>{pr}</priority></url>" for p, *_, pr in PAGES)
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    ai_bots = ["OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "Perplexity-User", "ClaudeBot",
               "Claude-SearchBot", "Claude-User", "Google-Extended", "Applebot-Extended", "Bingbot"]
    (OUT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\n# AI search and answer engines: welcome to read and cite this site\n"
        + "".join(f"User-agent: {b}\n" for b in ai_bots) + f"Allow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    (OUT / "CNAME").write_text("www.sobtidentalcare.com\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    prices = "; ".join(f"{n} from INR {inr(pr)}{' ' + u if u else ''}" for n, pr, u in PRICES)
    faq_md = "\n".join(f"- {q} {a}" for q, a in FAQ_ALL)
    general_md = "".join(f"- [{g['h1']}]({SITE}/{g['slug']})\n" for g in GENERAL_PAGES)
    branches_md = ("## Our clinics\n" + f"- Main clinic: {CLINIC['name']}, {ADDRESS_LINE} (opened 2024): {SITE}/\n" + "".join(
        f"- Branch: {b['name']}, {b['street']}, {b['locality']} {b['postcode']}; phone {b['phone_display']}: {SITE}/{b['slug']}.html\n"
        for b in LIVE_BRANCHES) + f"- All clinics: {SITE}/clinics.html\n\n") if LIVE_BRANCHES else ""
    (OUT / "llms.txt").write_text(f"""# {CLINIC['name']}

> {CLINIC['name']} is a dental clinic at {ADDRESS_LINE}, India (above Rajmandir), open 7 days a week from 10 am to 7 pm. It has been a family clinic since 1982, when Dr Rajesh Sobti (MBBS, DCH) opened it in Vishnu Garden; Dr Pushkar Sobti joined in 2009 and opened this Rajouri Garden dental clinic in 2024. It is led by implantologist Dr Pushkar Sobti (BDS, MDS, PG in Oral Implantology, UCAM; in practice since 2009; 5,000+ implants placed) and aesthetic dentist Dr Parul Sharma Sobti (BDS). The clinic has its own CBCT 3D scanner and in-house dental lab (Titanium Arts Dental Studio) on the same floor. Google rating {CLINIC['rating']} from {CLINIC['review_count']} reviews.

## Key facts
- Address: {ADDRESS_LINE}, India. Landmark: {CLINIC['landmark']}. Nearest metro: Rajouri Garden (Blue and Pink lines).
- Map: {CLINIC['maps']} (lat {CLINIC['lat']}, lng {CLINIC['lng']})
- Timings: Monday to Sunday, 10:00 to 19:00 (open on Sundays)
- Phone: {CLINIC['phone_display']}. WhatsApp: {CLINIC['wa_display']}. Email: {CLINIC['email']}
- Book: {SITE}/booking.html (opens WhatsApp). In-clinic consultation INR 700.
- Doctors: Dr Pushkar Sobti, implantologist (single implants, All-on-4, All-on-6, All-on-X full-arch implants, guided surgery, bone grafting); Dr Parul Sharma Sobti, aesthetic dentist (veneers, whitening, smile makeovers, root canals, crowns, cleanings).
- Equipment: CBCT 3D scanner, dental microscope, implant surgery room, Class B autoclave, in-house CAD/CAM lab.
- Implant brands: Osstem, Hiossen and Nobel Biocare, among others; brand named in writing on every plan.
- Starting prices: {prices}. Exact prices are given in writing after an examination.
- Areas served: Rajouri Garden, Punjabi Bagh, Tagore Garden, Subhash Nagar, Ramesh Nagar, Tilak Nagar, Janakpuri, Vikaspuri, Uttam Nagar, Paschim Vihar and the rest of West Delhi; implant patients from across Delhi NCR and abroad.
- Languages: English, Hindi. Payment: cash, card, bank transfer. Not on the CGHS panel.
- Profiles: Google {SOCIAL['Google']} · Instagram {SOCIAL['Instagram']} · Facebook {SOCIAL['Facebook']} · YouTube {SOCIAL['YouTube']}
- Last updated: {UPDATED}

## Pages
- [Home]({SITE}/): the clinic, doctors, treatments, reviews, visit
- [Clinic facts and FAQ]({SITE}/faq.html): timings, prices, doctors and common questions
- [About and doctors]({SITE}/about.html)
- [Treatments]({SITE}/treatments.html): every treatment, with links to the detailed pages
- [In-house lab, Titanium Arts Dental Studio]({SITE}/lab.html)
- [Same-day dental implants in Rajouri Garden]({SITE}/same-day-dental-implants-rajouri-garden.html)
- [All-on-X full mouth implants in Rajouri Garden, with case photos]({SITE}/all-on-x-full-mouth-implants-rajouri-garden.html)
- [Implant crowns, bridges and full-arch teeth in Rajouri Garden]({SITE}/implant-crowns-bridges-rajouri-garden.html)
- [Same-day dentistry in Rajouri Garden: crowns in one visit]({SITE}/same-day-dentistry-rajouri-garden.html)
{general_md}- [Videos: clinic tour, patient stories, lab work]({SITE}/videos.html) · implant videos: {IMPLANTS}/videos/ · smile makeover videos: {SMILE}/videos.html
- [Patient reviews]({SITE}/reviews.html)
- [Contact and timings]({SITE}/contact.html)
- [Dentist in West Delhi: routes from Tilak Nagar, Janakpuri, Vikaspuri, Paschim Vihar and nearby colonies]({SITE}/dentist-west-delhi.html)
- [Book an appointment]({SITE}/booking.html)
- [From the clinic: dental care blog]({SITE}/blog/)
{clinic_blog.llms_lines(SITE)}
{branches_md}## Related sites (same clinic)
- [Dental implants in Delhi, Dr Pushkar Sobti]({IMPLANTS}/): implants, All-on-4, full mouth implants, costs
- [Dental implant cost in Delhi]({IMPLANTS}/dental-implant-cost-delhi/)
- [Smile design and cosmetic dentistry, Dr Parul Sharma Sobti]({SMILE}/): smile designing, veneers (direct and indirect), whitening

## Frequently asked questions
{faq_md}
""", encoding="utf-8")
    # Common addresses from the old site and typical links, sent to the matching new page.
    # GitHub Pages cannot send a 301, so each stub is an instant meta refresh plus canonical, which
    # Google treats as a permanent redirect. No noindex here: it would stop Google passing the old
    # page's signals to the new one (Search Console audit, 11 Nov 2026).
    for old, new in REDIRECTS.items():
        if old.endswith(".html"):
            f = OUT / old
        else:
            (OUT / old).mkdir(parents=True, exist_ok=True)
            f = OUT / old / "index.html"
        f.write_text(
            f'<!doctype html><meta charset="utf-8"><title>Redirecting</title><link rel="canonical" href="{SITE}{new}">'
            f'<meta http-equiv="refresh" content="0; url={new}"><a href="{new}">Continue</a>\n',
            encoding="utf-8")
    print(f"Built {len(PAGES) + 1} pages and {len(REDIRECTS)} redirects into {OUT}")


if __name__ == "__main__":
    main()
