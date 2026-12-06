#!/usr/bin/env python3
"""
Flowsmart Electrical — static site generator.
Edit config/copy here and in content.py, then:  python3 build.py
Never hand-edit the generated HTML: the next build wipes it.
"""
import os, re, json, html
from pathlib import Path

ROOT = Path(__file__).parent

def minify_assets():
    """Write site.min.css / site.min.js next to the sources. Pages load the
    minified copies; the readable files stay the ones you edit."""
    try:
        import rcssmin, rjsmin
    except ImportError:  # no minifier installed: ship the readable files
        for src, dst in (("assets/css/site.css", "assets/css/site.min.css"),
                         ("assets/js/site.js", "assets/js/site.min.js")):
            (ROOT / dst).write_bytes((ROOT / src).read_bytes())
        return
    css = (ROOT / "assets/css/site.css").read_text(encoding="utf-8")
    js = (ROOT / "assets/js/site.js").read_text(encoding="utf-8")
    (ROOT / "assets/css/site.min.css").write_text(rcssmin.cssmin(css), encoding="utf-8")
    (ROOT / "assets/js/site.min.js").write_text(rjsmin.jsmin(js), encoding="utf-8")

minify_assets()

def asset_version():
    """Short hash of the shared CSS+JS, appended to their URLs so a deploy can
    never be masked by a stale browser cache."""
    import hashlib
    h = hashlib.md5()
    for f in ("assets/css/site.css", "assets/js/site.js"):
        p = ROOT / f
        if p.exists():
            h.update(p.read_bytes())
    return h.hexdigest()[:8]

ASSET_V = asset_version()
SITEMAP_LASTMOD = "2026-12-07"   # bump when page content changes

# ---------------------------------------------------------------- config ---
SITE = {
    "name":        "Flowsmart Electrical",
    "legal":       "Flowsmart Electrical Pty Ltd",
    "domain":      "https://flowsmartelec.com.au",   # canonical origin, no trailing slash
    "owner":       "Anthony Vella",
    "owner_first": "Anthony",
    "phone":       "0468 057 479",
    "phone_tel":   "+61468057479",
    "email":       "anthony@flowsmartelec.com.au",
    "street":      "32 Adriana Ct",
    "locality":    "Rowsley",
    "region":      "VIC",
    "postcode":    "3340",
    "lat":         -37.7290,
    "lng":         144.3760,
    "founded":     "2013",
    "rec":         "REC 20672",
    "licence":     "A Class Licence A44962",
    "insurance":   "$20M public liability",
    "ga":          "G-P18HNWECWE",            # GA4 measurement id (live)
    "aw":          "AW-18506051568",          # Google Ads tag (Flowsmart CID 419-011-0895)
    "aw_lead":     "AW-18506051568/UVArCPPJ0rodEPDfr_hE",  # conversion: Lead form submit - website and landing pages
    "aw_call":     "AW-18506051568/Ev5pCPDJ0rodEPDfr_hE",  # conversion: Phone number click - website and landing pages
    "gsc":         "lYJ4xY5yOkRVsYia_2qcDnOOr3vom4SuJlbe9sTxFf8",  # Search Console verification (live)
    # GoHighLevel form: leave "" to render the styled native form (redirects to
    # /thank-you). Paste the GHL form id to embed the real inline form.
    "ghl_form_id": "2kexV7DvSR7t6gwNMNaH",
    "ghl_tracking": "tk_c1dbb7f184af42dd8c86c3605f248bb9",
    "linkedin":    "https://www.linkedin.com/in/anthony-vella-6346238a/",
    "gbp":         "https://www.google.com/maps/search/?api=1&query=Flowsmart+Electrical+Rowsley+VIC",
    "promise":     "Calls answered or returned within two business hours, seven days a week.",
    "hours_line":  "Mon–Fri 7:00am–8:00pm · Sat–Sun 8:30am–8:00pm",
}
DEFAULT_KEYWORDS = ("electrician Bacchus Marsh, electrician Melton, electrician Rowsley, electrician Maddingley, "
    "electrician Darley, electrician Melbourne west, "
    "licensed electrician, switchboard upgrade, EV charger installation, safety switch, "
    "emergency electrician, commercial electrician, residential electrician Victoria")

AREAS = ["Bacchus Marsh", "Maddingley", "Darley", "Rowsley", "Hopetoun Park", "Parwan",
         "Ballan", "Melton", "Melton South", "Cobblebank", "Thornhill Park", "Rockbank",
         "Caroline Springs", "Sunshine", "Braybrook", "Werribee", "Point Cook",
         "Hoppers Crossing", "Tarneit", "Truganina", "Deer Park"]

# Images. Keys used in content.py as %%IMG:key%%. If localise-assets.sh has
# pulled a copy into assets/img/remote/, the local file is used instead.
IMAGES = {
    # real photos from the existing site (Anthony's own jobs + originals)
    "kaiser_1":       ("https://flowsmartelec.com.au/wp-content/uploads/2023/05/IMG_1861-640w.jpg", "kaiser_1.jpg"),
    "kaiser_2":       ("https://flowsmartelec.com.au/wp-content/uploads/2023/05/IMG_1864-480w.jpg", "kaiser_2.jpg"),
    "vogue_1":        ("https://flowsmartelec.com.au/wp-content/uploads/2023/05/IMG_1856-e1683691260556.jpg", "vogue_1.jpg"),
    "vogue_2":        ("https://flowsmartelec.com.au/wp-content/uploads/2023/05/IMG_1855.jpg", "vogue_2.jpg"),
    "vogue_3":        ("https://flowsmartelec.com.au/wp-content/uploads/2023/05/IMG_1848-e1683691266133.jpg", "vogue_3.jpg"),
    "vogue_4":        ("https://flowsmartelec.com.au/wp-content/uploads/2023/05/IMG_1850.jpg", "vogue_4.jpg"),
    "vogue_5":        ("https://flowsmartelec.com.au/wp-content/uploads/2023/05/IMG_1851-e1683691273313.jpg", "vogue_5.jpg"),
    "vogue_6":        ("https://flowsmartelec.com.au/wp-content/uploads/2023/05/IMG_1852.jpg", "vogue_6.jpg"),
    "vogue_7":        ("https://flowsmartelec.com.au/wp-content/uploads/2023/05/IMG_1854-e1683691281340.jpg", "vogue_7.jpg"),
    "vogue_8":        ("https://flowsmartelec.com.au/wp-content/uploads/2023/05/IMG_1847.jpg", "vogue_8.jpg"),
    "logo_svg":       ("https://flowsmartelec.com.au/wp-content/uploads/2023/05/FSE_SVG.svg", "fse-logo.svg"),
    "logo_svg_rev":   ("https://flowsmartelec.com.au/wp-content/uploads/2023/05/FSE_SVG_Reversed-03.svg", "fse-logo-reversed.svg"),
}

# Real job photos from Anthony (sent by text, Nov 2026). No stock or AI images
# anywhere on the site: every photo is Flowsmart's own work. Each has a 1400px
# and a 700px WebP; render() adds the srcset so phones fetch the small one.
JOBS = {
    "j_van":     "flowsmart-electrical-van-commercial-job",
    "j_team":    "flowsmart-electricians-switchboard-install",
    "j_roughin": "electrician-rough-in-wiring-renovation",
    "j_mains":   "commercial-main-switchboard-metering",
    "j_kitchen_led":     "kitchen-led-strip-lighting-cooktop",
    "j_kitchen_pendant": "kitchen-pendant-downlight-installation",
}
HERO_IMG = "flowsmart-electrical-van-commercial-job-hero"   # square crop, 600/900 WebP
OG_IMG = "assets/img/jobs/flowsmart-electrical-og.jpg"       # 1200x630 share image

def img_src(key, depth=0):
    """Prefer a local WebP (smallest), then a local JPEG, else the remote URL."""
    if key == "j_hero":
        return rel_prefix(depth) + f"assets/img/jobs/{HERO_IMG}-900.webp"
    if key in JOBS:
        return rel_prefix(depth) + f"assets/img/jobs/{JOBS[key]}-1400.webp"
    url, local = IMAGES[key]
    webp = local.rsplit(".", 1)[0] + ".webp"
    for candidate in (webp, local):
        if (ROOT / "assets" / "img" / "remote" / candidate).exists():
            return rel_prefix(depth) + f"assets/img/remote/{candidate}"
    return url

def rel_prefix(depth):
    return "../" * depth

def clean_urls(doc):
    """Serve every page without its .html suffix (/services, /areas/electrician-melton).
    Files stay as .html on disk; vercel.json cleanUrls maps them and 308-redirects
    the old .html URLs, so nothing that was already linked or indexed breaks."""
    # home link (index.html at any depth) -> site root
    doc = re.sub(r'href="(?:\.\./)*index\.html"', 'href="/"', doc)
    doc = re.sub(r"href='(?:\.\./)*index\.html'", 'href="/"', doc)
    # every other href, keeping any #fragment (page copy uses both quote styles)
    doc = re.sub(r'(href="[^"]*?)\.html(?=["#])', r'\1', doc)
    doc = re.sub(r"(href='[^']*?)\.html(?=['#])", r"\1", doc)
    # og:url / twitter:* absolute URLs
    doc = re.sub(r'(content="https://[^"]*?)\.html(?=")', r'\1', doc)
    # absolute URLs inside JSON-LD
    doc = re.sub(r'(https://flowsmartelec\.com\.au/[^"\s]*?)\.html(?=")', r'\1', doc)
    return doc

def clean_path(path):
    """index.html -> '' ; services.html -> services ; blog/x.html -> blog/x"""
    if path == "index.html":
        return ""
    return re.sub(r"\.html$", "", path)

# ---------------------------------------------------------------- chrome ---
def wordmark(depth, reversed_=False):
    """Evolved two-tone wordmark derived from the extracted FSE logo
    (lowercase bold, ink + volt green, spark glyph)."""
    tone = "wm-rev" if reversed_ else ""
    return f'''<a class="wordmark {tone}" href="{rel_prefix(depth)}index.html">
  <svg class="wm-spark" viewBox="0 0 24 24" aria-hidden="true"><path d="M13.4 1.5 4.2 13.7h5.3L9 22.5l9.8-13h-5.6l.2-8z"/></svg>
  <span class="wm-text"><b>flowsmart</b> <i>electrical</i></span>
</a>'''

def quote_href(page, depth):
    """Where every 'Get a Free Quote' button points.

    The GHL form renders in exactly two places — the landing page's final CTA
    and the contact page — both anchored #quote. On either of those pages the
    button is a same-page jump to the form; everywhere else it deep-links to
    contact#quote so the visitor lands ON the form, not at the top of the page
    with a scroll still ahead of them. (clean_urls drops the .html but keeps
    the fragment, and html{scroll-padding-top} offsets the sticky header.)"""
    if page["path"] == "get-a-free-quote.html":
        return "#quote"
    return rel_prefix(depth) + "get-a-free-quote.html#quote"

def header(page, depth):
    p = rel_prefix(depth)
    links = [(p + "services.html", "Services"), (p + "areas.html", "Areas"),
             (p + "about.html", "About"), (p + "testimonials.html", "Reviews"),
             (p + "blog.html", "Blog"), (p + "contact.html", "Contact")]
    nav = "".join(f'<a class="nav-link" href="{h}">{t}</a>' for h, t in links)
    cta_href = quote_href(page, depth)
    return f'''<header class="site-header" id="top">
  <div class="header-inner">
    {wordmark(depth)}
    <nav class="main-nav" aria-label="Main">{nav}</nav>
    <div class="header-actions">
      <a class="header-phone" href="tel:{SITE['phone_tel']}" aria-label="Call {SITE['phone']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.7 15.7 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.7.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.7.1.3 0 .7-.2 1l-2.2 2.1Z"/></svg><span>{SITE['phone']}</span></a>
      <a class="btn btn-volt btn-header" href="{cta_href}">Get a Free Quote</a>
      <button class="nav-burger" type="button" aria-label="Open menu" aria-controls="mobile-nav" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
<!-- The mobile panel lives OUTSIDE <header> on purpose. The scrolled header
     sets backdrop-filter, which makes it a containing block for fixed-position
     descendants — a panel nested inside would be clipped to the 72px header
     and render as an empty sliver. It also keeps the dark-header colour
     overrides from cascading into the panel's links. -->
<div class="mobile-nav" id="mobile-nav" hidden>
  <nav aria-label="Mobile">{nav}
    <a class="nav-link mn-call" href="tel:{SITE['phone_tel']}">Call {SITE['phone']}</a>
    <a class="btn btn-volt" href="{cta_href}">Get a Free Quote</a>
  </nav>
</div>'''

def sticky_cta(page, depth):
    href = quote_href(page, depth)
    return f'''<div class="sticky-cta" role="complementary" aria-label="Quick contact">
  <a class="sc-call" href="tel:{SITE['phone_tel']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.7 15.7 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.7.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.7.1.3 0 .7-.2 1l-2.2 2.1Z"/></svg>Call {SITE['owner_first']}</a>
  <a class="sc-quote" href="{href}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h14v16H5z"/><path d="M9 9h6M9 13h6M9 17h3"/></svg>Free Quote</a>
</div>'''

AREA_PAGES = []   # filled from content.AREA_DATA in main(), closest suburbs first

def footer(page, depth):
    p = rel_prefix(depth)
    areas = " · ".join(f'<a href="{p}{path}">{name.replace(" & ", " &amp; ")}</a>' for name, path in AREA_PAGES)
    return f'''<footer class="site-footer">
  <div class="footer-inner">
    <div class="f-brand">
      {wordmark(depth, reversed_=True)}
      <p class="f-tag">For every bright start.</p>
      <p class="f-meta"><span class="tip" data-tip="Registered Electrical Contractor. Check it on the Energy Safe Victoria register.">{SITE['rec']}</span> · <span class="tip" data-tip="Victorian A Class electrician licence">{SITE['licence']}</span><br>{SITE['insurance']} · Serving Melbourne&rsquo;s west since {SITE['founded']}</p>
    </div>
    <div class="f-col">
      <h3>Explore</h3>
      <a href="{p}services.html">Services</a>
      <a href="{p}areas.html">Areas we cover</a>
      <a href="{p}case-studies.html">Our Work</a>
      <a href="{p}testimonials.html">Reviews</a>
      <a href="{p}faq.html">FAQ</a>
      <a href="{p}about.html">About Anthony</a>
      <a href="{p}blog.html">Blog</a>
      <a href="{p}contact.html">Contact &amp; directions</a>
    </div>
    <div class="f-col">
      <h3>Services</h3>
      <a href="{p}services/residential-electrician.html">Residential electrical</a>
      <a href="{p}services/switchboard-upgrades.html">Switchboard upgrades</a>
      <a href="{p}services/ev-charger-installation.html">EV charger installation</a>
      <a href="{p}services/commercial-electrical-fitouts.html">Commercial &amp; fitouts</a>
    </div>
    <div class="f-col">
      <h3>Talk to us</h3>
      <a href="tel:{SITE['phone_tel']}">{SITE['phone']}</a>
      <a href="mailto:{SITE['email']}">{SITE['email']}</a>
      <p class="f-hours">{SITE['hours_line']}</p>
      <p class="f-pay">Payment: tap-to-pay card on site, bank transfer or invoice.</p>
      <div class="f-social">
        <a href="{SITE['linkedin']}" rel="noopener" target="_blank" aria-label="Anthony Vella on LinkedIn"><svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9h4v12H3V9Zm7 0h3.8v1.7h.1c.5-1 1.8-2 3.7-2 4 0 4.7 2.6 4.7 6V21h-4v-5.6c0-1.3 0-3-1.9-3s-2.2 1.4-2.2 2.9V21h-4V9Z"/></svg></a>
        <a href="{SITE['gbp']}" rel="noopener" target="_blank" aria-label="Flowsmart Electrical on Google Maps"><svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5Z"/></svg></a>
      </div>
    </div>
  </div>
  <div class="footer-fine">
    <p>Servicing {areas} and Melbourne&rsquo;s western suburbs.</p>
    <p>&copy; 2026 {SITE['legal']} · <a href="{p}privacy-policy.html">Privacy</a> · <a href="{p}terms-of-service.html">Terms</a> · ABN on request</p>
  </div>
</footer>
<div class="cookie-bar" hidden role="dialog" aria-label="Cookies">
  <p>We use cookies to see which pages help people and which ad or search sent you. No selling your data, ever.</p>
  <div><button class="btn btn-ghost" data-cookie="decline">No thanks</button>
  <button class="btn btn-volt" data-cookie="accept">That&rsquo;s fine</button></div>
</div>'''

# ---------------------------------------------------------------- schema ---
PERSON_ID = SITE["domain"] + "/about#anthony"

def person_node():
    """Anthony as a named, credentialled person: the author of the guides and
    the licence holder. Search engines and AI answers weigh who wrote a page."""
    return {
        "@type": "Person", "@id": PERSON_ID, "name": SITE["owner"],
        "jobTitle": "Owner and licensed electrician (A Class)",
        "worksFor": {"@id": SITE["domain"] + "/#business"},
        "url": SITE["domain"] + "/about",
        "sameAs": [SITE["linkedin"]],
        "knowsAbout": ["Switchboard upgrades", "Safety switches (RCDs)", "EV charger installation",
                       "House rewiring", "Three-phase power", "Commercial electrical maintenance"],
        "hasCredential": [
            {"@type": "EducationalOccupationalCredential", "name": "Victorian A Class electrician licence A44962",
             "credentialCategory": "licence", "recognizedBy": {"@type": "Organization", "name": "Energy Safe Victoria"}},
            {"@type": "EducationalOccupationalCredential", "name": "Registered Electrical Contractor REC 20672",
             "credentialCategory": "licence", "recognizedBy": {"@type": "Organization", "name": "Energy Safe Victoria"}}],
    }

def business_node():
    return {
        "@type": "Electrician",
        "@id": SITE["domain"] + "/#business",
        "name": SITE["name"],
        "legalName": SITE["legal"],
        "url": SITE["domain"] + "/",
        "logo": SITE["domain"] + "/assets/img/og-share.png",
        "image": [SITE["domain"] + "/" + OG_IMG] +
                 [SITE["domain"] + f"/assets/img/jobs/{v}-1400.webp" for v in JOBS.values()],
        "hasMap": SITE["gbp"],
        "knowsAbout": ["Switchboard upgrades", "Safety switches (RCDs)", "EV charger installation",
                       "House rewiring", "LED lighting", "Three-phase power", "Commercial fitouts",
                       "Certificate of Electrical Safety"],
        "telephone": SITE["phone_tel"],
        "email": SITE["email"],
        "foundingDate": SITE["founded"],
        "founder": {"@id": PERSON_ID},
        "employee": {"@id": PERSON_ID},
        "currenciesAccepted": "AUD",
        "knowsLanguage": "en-AU",
        "slogan": "For every bright start",
        "priceRange": "$$",
        "paymentAccepted": "Credit card (tap-to-pay on site), EFTPOS, bank transfer, invoice",
        "address": {"@type": "PostalAddress", "streetAddress": SITE["street"],
                    "addressLocality": SITE["locality"], "addressRegion": SITE["region"],
                    "postalCode": SITE["postcode"], "addressCountry": "AU"},
        "geo": {"@type": "GeoCoordinates", "latitude": SITE["lat"], "longitude": SITE["lng"]},
        "areaServed": [{"@type": "City", "name": a + ", VIC"} for a in AREAS] +
                      [{"@type": "AdministrativeArea", "name": "Western Melbourne, VIC"},
                       {"@type": "AdministrativeArea", "name": "Moorabool Shire, VIC"},
                       {"@type": "GeoCircle", "geoMidpoint": {"@type": "GeoCoordinates",
                        "latitude": SITE["lat"], "longitude": SITE["lng"]}, "geoRadius": "60000"}],
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification",
             "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
             "opens": "07:00", "closes": "20:00"},
            {"@type": "OpeningHoursSpecification",
             "dayOfWeek": ["Saturday", "Sunday"], "opens": "08:30", "closes": "20:00"}],
        "sameAs": [SITE["linkedin"]],
        "contactPoint": {"@type": "ContactPoint", "telephone": SITE["phone_tel"], "email": SITE["email"],
                         "contactType": "customer service", "areaServed": "AU-VIC", "availableLanguage": "en-AU"},
        "hasCredential": [SITE["rec"], SITE["licence"], "White Card 22302",
                          "ACRS Master Cabler A032422", "EWPA 355176"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Electrical services",
            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s}}
                for s in ["Switchboard upgrades", "EV charger installation",
                          "Safety switches and RCD testing", "Powerpoints and rewiring",
                          "Lighting, fans and downlights", "Smoke alarm installation",
                          "Commercial fitouts", "Factory and warehouse maintenance",
                          "Rental electrical safety checks"]]},
    }

def breadcrumb_schema(page, depth):
    if page.get("landing") or page.get("noindex"):
        return None
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE["domain"] + "/"}]
    pos = 2
    for name, path in page.get("crumbs", []):
        node = {"@type": "ListItem", "position": pos, "name": name}
        if path:
            node["item"] = SITE["domain"] + "/" + path
        items.append(node)
        pos += 1
    items.append({"@type": "ListItem", "position": pos, "name": page["crumb"]})
    return {"@type": "BreadcrumbList", "itemListElement": items}

def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
        for q, a in faqs]}

def breadcrumb_html(page, depth):
    if page.get("landing") or page.get("no_breadcrumb"):
        return ""
    p = rel_prefix(depth)
    parts = [f'<a href="{p}index.html">Home</a>']
    for name, path in page.get("crumbs", []):
        parts.append(f'<a href="{p}{path}">{name}</a>' if path else f"<span>{name}</span>")
    parts.append(f"<span aria-current='page'>{page['crumb']}</span>")
    sep = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>'
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb">{sep.join(parts)}</nav>'

# ------------------------------------------------------------------ shell ---
def render(page):
    # Titles and descriptions may be written with HTML entities (&amp;, &rsquo;).
    # Decode once here so the <title>, meta tags and JSON-LD each get exactly
    # one level of escaping (before 7 Dec 2026 "&amp;" showed in search results).
    page = dict(page, title=html.unescape(page["title"]), desc=html.unescape(page["desc"]))
    depth = page["path"].count("/")
    p = rel_prefix(depth)
    canonical = SITE["domain"] + "/" + clean_path(page["path"])
    robots = '<meta name="robots" content="noindex,nofollow">' if page.get("noindex") else ""
    og_img = SITE["domain"] + "/" + OG_IMG
    site_node = {
        "@type": "WebSite", "@id": SITE["domain"] + "/#website",
        "url": SITE["domain"] + "/", "name": SITE["name"],
        "publisher": {"@id": SITE["domain"] + "/#business"},
        "inLanguage": "en-AU",
    }
    page_node = {
        "@type": "WebPage", "@id": canonical + "#webpage", "url": canonical,
        "name": page["title"], "description": page["desc"],
        "isPartOf": {"@id": SITE["domain"] + "/#website"},
        "about": {"@id": SITE["domain"] + "/#business"},
        "inLanguage": "en-AU",
        "primaryImageOfPage": {"@type": "ImageObject", "url": og_img, "width": 1200, "height": 630},
        "dateModified": page.get("modified", SITEMAP_LASTMOD),
    }
    if page.get("speakable"):
        page_node["speakable"] = {"@type": "SpeakableSpecification", "cssSelector": page["speakable"]}
    schema = {"@context": "https://schema.org", "@graph": [business_node(), person_node(), site_node, page_node]}
    bc = breadcrumb_schema(page, depth)
    if bc:
        bc["@id"] = canonical + "#breadcrumb"
        page_node["breadcrumb"] = {"@id": bc["@id"]}
        schema["@graph"].append(bc)
    if page.get("faqs"): schema["@graph"].append(faq_schema(page["faqs"]))
    for extra in page.get("schema_extra", []):
        schema["@graph"].append(extra)
    # Pages with the GHL quote form open connections to the form's servers early.
    form_hints = ""
    if SITE["ghl_form_id"] and "%%QUOTE_FORM%%" in page["body"]:
        form_hints = ('<link rel="preconnect" href="https://api.leadconnectorhq.com">\n'
                      '<link rel="preconnect" href="https://link.msgsndr.com">\n'
                      '<link rel="preconnect" href="https://stcdn.leadconnectorhq.com" crossorigin>\n')
    # The landing hero photo is the LCP element on phones: fetch it first.
    hero_preload = ""
    if page.get("landing"):
        hj = f"{p}assets/img/jobs/{HERO_IMG}"
        hero_preload = (f'<link rel="preload" as="image" href="{hj}-900.webp" '
                        f'imagesrcset="{hj}-600.webp 600w, {hj}-900.webp 900w" '
                        f'imagesizes="(max-width: 900px) 84vw, 450px" fetchpriority="high">\n')
    body_class = "landing" if page.get("landing") else "subpage"
    body = page["body"]
    doc = f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(page["title"])}</title>
<meta name="description" content="{html.escape(page["desc"])}">
<link rel="canonical" href="{canonical}">
{robots}
<meta name="google-site-verification" content="{SITE['gsc']}">
<meta name="author" content="{SITE['owner']}, {SITE['name']}">
<meta name="robots" content="max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="geo.region" content="AU-VIC">
<meta name="geo.placename" content="{SITE['locality']}, Melbourne, Victoria">
<meta name="geo.position" content="{SITE['lat']};{SITE['lng']}">
<meta name="ICBM" content="{SITE['lat']}, {SITE['lng']}">
<meta name="keywords" content="{page.get('keywords', DEFAULT_KEYWORDS)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE['name']}">
<meta property="og:title" content="{html.escape(page["title"])}">
<meta property="og:description" content="{html.escape(page["desc"])}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Anthony from Flowsmart Electrical beside the Flowsmart van on a job">
<meta property="og:locale" content="en_AU">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(page["title"])}">
<meta name="twitter:description" content="{html.escape(page["desc"])}">
<meta name="twitter:image" content="{og_img}">
<meta name="theme-color" content="#10160F">
<link rel="icon" href="{p}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/img/apple-touch-icon.png">
{form_hints}<link rel="preload" href="{p}assets/fonts/space-grotesk-var-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}assets/fonts/inter-var-latin.woff2" as="font" type="font/woff2" crossorigin>
{hero_preload}<link rel="stylesheet" href="{p}assets/css/site.min.css?v={ASSET_V}">
<script defer src="{p}assets/js/site.min.js?v={ASSET_V}"></script>
<!-- Google tag (Google Ads + GA4) with Consent Mode v2: no cookies until the
     visitor accepts the banner; site.js grants consent and fires conversions. -->
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
var fseC=null;try{{fseC=localStorage.getItem("fse-consent");}}catch(e){{}}var fseG=fseC==="yes"?"granted":"denied";
gtag("consent","default",{{ad_storage:fseG,analytics_storage:fseG,ad_user_data:fseG,ad_personalization:fseG,wait_for_update:500}});
gtag("set","ads_data_redaction",fseG==="denied");gtag("set","url_passthrough",true);
gtag("js",new Date());gtag("config","{SITE['ga']}",{{anonymize_ip:true}});gtag("config","{SITE['aw']}");
window.FSE_GA="{SITE['ga']}";window.FSE_AW_LEAD="{SITE['aw_lead']}";window.FSE_AW_CALL="{SITE['aw_call']}";window.FSE_GHL_TRACK="{SITE['ghl_tracking']}";</script>
<script>(function(){{var d=false;function g(){{if(d)return;d=true;var s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id={SITE['aw']}";document.head.appendChild(s);}}
if(document.readyState==="complete")setTimeout(g,1);else window.addEventListener("load",function(){{setTimeout(g,1);}});setTimeout(g,3500);
["pointerdown","keydown","touchstart","scroll"].forEach(function(e){{window.addEventListener(e,g,{{once:true,passive:true}});}});}})();</script>
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body class="{body_class}" data-page="{page['path']}">
<a class="skip-link" href="#main">Skip to content</a>
{header(page, depth)}
<main id="main">
{"" if "%%BREADCRUMBS%%" in body else breadcrumb_html(page, depth)}
{body}
</main>
{footer(page, depth)}
{sticky_cta(page, depth)}
<!-- GoHighLevel external tracking — injected by assets/js/site.js once the
     visitor accepts cookies, so the consent banner tells the truth. -->
</body>
</html>'''
    # token substitution
    doc = doc.replace("%%QUOTE_FORM%%", quote_form(page["path"].replace("/", "-")))
    doc = doc.replace("%%BREADCRUMBS%%", breadcrumb_html(page, depth))
    doc = (doc.replace("%%PHONE%%", SITE["phone"])
              .replace("%%TEL%%", SITE["phone_tel"])
              .replace("%%EMAIL%%", SITE["email"])
              .replace("%%OWNER%%", SITE["owner_first"])
              .replace("%%PROMISE%%", SITE["promise"])
              .replace("%%HOURS%%", SITE["hours_line"])
              .replace("%%REL%%", p))
    doc = re.sub(r"%%IMG:([a-z0-9_]+)%%", lambda m: img_src(m.group(1), depth), doc)
    # an <img> may carry its own sizes="" for small slots (collage, tiles)
    doc = re.sub(r'<img ([^>]*?)src="([^"]*assets/img/jobs/[a-z0-9-]+?)-1400\.webp"([^>]*)>',
                 lambda m: (f'<img {m.group(1)}src="{m.group(2)}-1400.webp" srcset="{m.group(2)}-400.webp 400w, '
                            f'{m.group(2)}-700.webp 700w, {m.group(2)}-1400.webp 1400w"'
                            + ('' if 'sizes=' in m.group(1) + m.group(3) else ' sizes="(max-width: 900px) 100vw, 50vw"')
                            + m.group(3) + '>'), doc)
    doc = re.sub(r'<img src="([^"]*assets/img/jobs/[a-z0-9-]+?-hero)-900\.webp"',
                 lambda m: (f'<img src="{m.group(1)}-900.webp" srcset="{m.group(1)}-600.webp 600w, '
                            f'{m.group(1)}-900.webp 900w" sizes="(max-width: 900px) 84vw, 450px"'), doc)
    doc = clean_urls(doc)
    out = ROOT / page["path"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    return out

# ------------------------------------------------- GHL form / native form ---
LAZY_JS = 'if("IntersectionObserver" in window){var io=new IntersectionObserver(function(x){if(x[0].isIntersecting){io.disconnect();go();}},{rootMargin:"1500px 0px"});io.observe(f);document.addEventListener("click",function(ev){var l=ev.target.closest&&ev.target.closest("a[href$=\'#quote\']");if(l)go();});}else go();'


def quote_form(variant="landing"):
    """Inline GHL embed when a form id is set; styled native form otherwise.
    The native form validates client-side and redirects to /thank-you,
    where the generate_lead conversion event fires."""
    if SITE["ghl_form_id"]:
        # GoHighLevel inline embed, exactly as supplied by GHL. form_embed.js
        # auto-resizes the iframe, so the inline height is only the starting size.
        # The inline script passes ad click IDs and UTMs into the form's hidden fields.
        # 9 Nov 2026 (Pav): load the form as fast as possible and show "Please wait while
        # the form loads." above it. The iframe has no src in the HTML; the inline script
        # sets it exactly once (with click IDs and UTMs already on it), so ad clicks no longer
        # load the form twice. The wait line hides when the iframe finishes loading.
        # 14 Nov 2026: the iframe's parent div carries the id "inline-<form id>-wrapper", so
        # form_embed.js leaves the iframe in place. Without it the script moves the iframe into
        # a wrapper of its own, which reloads the form and shifts the page on phones.
        fid = SITE["ghl_form_id"]
        base = f"https://api.leadconnectorhq.com/widget/form/{fid}"
        # 16 Nov 2026: on the home page the form sits at the very bottom, and loading
        # it eagerly cost ~5 MB and 400 ms of main-thread time before anyone scrolled.
        # There it starts loading when the visitor is within ~1.5 screens of it (or
        # on any tap/scroll toward #quote), so it is ready on arrival. The quote,
        # contact and ad landing pages keep the eager load.
        lazy = variant == "index.html"
        return f'''<div class="ghl-wrap" id="quote-form">
<p class="ghl-wait" id="ghl-wait-{fid}" role="status"><span class="ghl-spin" aria-hidden="true"></span>Please wait while the form loads.</p>
<div class="ghl-frame" id="inline-{fid}-wrapper"><iframe
    style="width:100%;height:100%;border:none;border-radius:8px"
    id="inline-{fid}"
    loading="{'lazy' if lazy else 'eager'}"
    {'' if lazy else 'fetchpriority="high"'}
    data-layout="{{'id':'INLINE'}}"
    data-trigger-type="alwaysShow"
    data-trigger-value=""
    data-activation-type="alwaysActivated"
    data-activation-value=""
    data-deactivation-type="neverDeactivate"
    data-deactivation-value=""
    data-form-name="Flowsmart Electrical EMBED Form"
    data-height="1515"
    data-layout-iframe-id="inline-{fid}"
    data-form-id="{fid}"
    data-cookie-consent="true"
    data-cookie-consent-provider="auto"
    title="Flowsmart Electrical EMBED Form">
</iframe>
<script>(function(){{var K=['gclid','gbraid','wbraid','utm_source','utm_medium','utm_campaign','utm_term','utm_content'],q=new URLSearchParams(location.search),a={{}};
try{{a=JSON.parse(sessionStorage.getItem('fs_attr')||'{{}}')}}catch(e){{}}
K.forEach(function(k){{var v=q.get(k);if(v)a[k]=v}});try{{sessionStorage.setItem('fs_attr',JSON.stringify(a))}}catch(e){{}}
var f=document.getElementById('inline-{fid}'),w=document.getElementById('ghl-wait-{fid}'),u=new URL('{base}');K.forEach(function(k){{if(a[k])u.searchParams.set(k,a[k])}});
f.addEventListener('load',function(){{if(f.getAttribute('src'))setTimeout(function(){{w.className+=' is-done'}},300)}});
if(window.MutationObserver)new MutationObserver(function(){{if(/^[0-9]{{3,}}px$/.test(f.style.height))f.parentNode.style.minHeight='0'}}).observe(f,{{attributes:true,attributeFilter:['style']}});
function go(){{if(f.getAttribute('src'))return;f.src=u.toString();var e=document.createElement('script');e.async=true;e.src='https://link.msgsndr.com/js/form_embed.js';document.body.appendChild(e);}}
{LAZY_JS if lazy else 'go();'}}})();</script></div>
<noscript><iframe src="{base}" style="width:100%;height:1164px;border:none" title="Flowsmart Electrical EMBED Form"></iframe></noscript>
</div>'''
    return f'''<form class="quote-form" novalidate data-redirect="/thank-you" aria-label="Request a free quote">
  <div class="qf-field">
    <label for="qf-name-{variant}">Your name</label>
    <input id="qf-name-{variant}" name="name" type="text" autocomplete="name" required minlength="2" placeholder="Jane Citizen">
    <p class="qf-error">Add your name so %%OWNER%% knows who to ask for.</p>
  </div>
  <div class="qf-field">
    <label for="qf-phone-{variant}">Mobile number</label>
    <input id="qf-phone-{variant}" name="phone" type="tel" inputmode="tel" autocomplete="tel" required pattern="^[\\d\\s()+-]{{8,}}$" placeholder="04xx xxx xxx">
    <p class="qf-error">That number doesn&rsquo;t look right — check the digits.</p>
  </div>
  <div class="qf-field">
    <label for="qf-email-{variant}">Email</label>
    <input id="qf-email-{variant}" name="email" type="email" autocomplete="email" required placeholder="you@email.com.au">
    <p class="qf-error">That email doesn&rsquo;t look complete — check for typos.</p>
  </div>
  <div class="qf-field qf-wide">
    <label for="qf-job-{variant}">What needs doing? <span>(optional)</span></label>
    <textarea id="qf-job-{variant}" name="job" rows="3" placeholder="e.g. Switchboard keeps tripping in Melton — two bedrooms lose power"></textarea>
  </div>
  <button class="btn btn-volt btn-lg qf-submit" type="submit">Get My Free Quote</button>
  <p class="qf-note">%%PROMISE%%</p>
</form>'''

# ------------------------------------------------------------------- main ---
def main():
    import content

    pages = []
    A = pages.append

    A(dict(path="index.html", landing=True,
        title="Electrician Bacchus Marsh & Melton | Flowsmart Electrical",
        desc="Licensed electrician based in Rowsley for Bacchus Marsh, Maddingley, Darley, Melton and Melbourne's west since 2013. Switchboards, EV chargers. Call 0468 057 479.",
        speakable=[".hero h1", ".home-areas-lede"],
        faqs=content.LANDING_FAQS,
        schema_extra=content.review_schema(),
        body=content.landing_body()))

    A(dict(path="services.html", crumb="Services",
        title="Electrical Services Melton & Bacchus Marsh | Flowsmart",
        desc="Residential electrical, switchboard upgrades, EV charger installation and commercial fitouts across Melton, Bacchus Marsh and Melbourne's western suburbs.",
        body=content.page_services_hub()))

    def service_node(name, desc):
        return [{"@type": "Service", "serviceType": name, "name": name, "description": desc,
                 "provider": {"@id": SITE["domain"] + "/#business"},
                 "areaServed": [{"@type": "City", "name": a} for a in AREAS]}]

    A(dict(schema_extra=service_node("Residential electrical services",
            "Powerpoints, rewires, lighting, fans, smoke alarms and fault-finding for homes across Melbourne's west."),
        keywords="residential electrician Melton, home electrician Melbourne west, powerpoint installation, house rewiring Melbourne, smoke alarm installation Victoria, ceiling fan installation, downlight installation, electrical fault finding", path="services/residential-electrician.html", crumb="Residential",
        crumbs=[("Services", "services.html")],
        title="Residential Electrician Melton & Bacchus Marsh | Flowsmart",
        desc="Home electrical done clean and certified: powerpoints, rewires, lighting, fans, smoke alarms and fault-finding across Melton, Bacchus Marsh and the west.",
        faqs=content.RES_FAQS, body=content.page_residential()))

    A(dict(schema_extra=service_node("Switchboard upgrades",
            "Replacement of old fuse boards with modern switchboards and RCD safety switches, tested and certified."),
        keywords="switchboard upgrade Melbourne, fuse box replacement, safety switch installation, RCD installation Victoria, switchboard cost Melbourne, ceramic fuse replacement, consumer mains upgrade", path="services/switchboard-upgrades.html", crumb="Switchboard upgrades",
        crumbs=[("Services", "services.html")],
        title="Switchboard Upgrades Melbourne – Melton & Bacchus Marsh",
        desc="Switchboard upgrades in Melbourne's west: fuse boards replaced, safety switches on every circuit, fixed written quotes, certified same day. Melton, Bacchus Marsh.",
        faqs=content.SB_FAQS, body=content.page_switchboards()))

    A(dict(schema_extra=service_node("EV charger installation",
            "Home electric vehicle charger supply and installation, including switchboard capacity assessment."),
        keywords="EV charger installation Melbourne, home EV charger, 7kW charger install, Tesla charger installation Victoria, electric car charger Point Cook, solar EV charging", path="services/ev-charger-installation.html", crumb="EV charger installation",
        crumbs=[("Services", "services.html")],
        title="EV Charger Installation Bacchus Marsh, Melton & Point Cook",
        desc="Home EV charger installation in Bacchus Marsh, Melton, Point Cook and Melbourne's west. Switchboard capacity checked first, clean installs, solar-aware. Free quote.",
        faqs=content.EV_FAQS, body=content.page_ev()))

    A(dict(schema_extra=service_node("Commercial electrical and fitouts",
            "Shop and office fitouts, factory and warehouse maintenance, three-phase power, test and tag."),
        keywords="commercial electrician Melbourne west, shop fitout electrician, factory maintenance electrician, warehouse lighting, three phase electrician, test and tag Melbourne", path="services/commercial-electrical-fitouts.html", crumb="Commercial & fitouts",
        crumbs=[("Services", "services.html")],
        title="Commercial Electrician Melbourne West | Fitouts | Flowsmart",
        desc="Shop fitouts, factory maintenance, three-phase and test & tag across Melbourne's west — scheduled around your trading hours. REC 20672, $20M insured.",
        faqs=content.COM_FAQS, body=content.page_commercial()))

    A(dict(path="get-a-free-quote.html", crumb="Free quote",
        keywords="free electrician quote Melbourne, electrician quote Melton, free quote electrician Bacchus Marsh, electrical quote Melbourne west, licensed electrician quote Victoria, emergency electrician quote",
        title="Get a Free Electrical Quote | Flowsmart Electrical, Melbourne",
        desc="Free, no-obligation quotes from a licensed electrician in Melbourne's west. Fixed written pricing, answered within two business hours, seven days a week.",
        faqs=content.QUOTE_FAQS, body=content.page_quote()))

    A(dict(path="about.html", crumb="About",
        title="About Anthony Vella & Flowsmart Electrical | Since 2013",
        desc="The story behind Flowsmart Electrical: 13 years on the tools, a crew of nine at peak, and a deliberate return to one accountable electrician per job.",
        body=content.page_about()))

    A(dict(path="case-studies.html", crumb="Our Work",
        title="Case Studies: Kaisercraft, Vogue Hair Bar & More | Flowsmart",
        desc="Real electrical jobs with photos and the reviews customers wrote afterwards — warehouse fitouts, salon fitouts and residential upgrades in Melbourne's west.",
        schema_extra=content.review_schema(),
        body=content.page_case_studies()))

    A(dict(path="blog.html", crumb="Blog",
        title="Electrical Guides & Straight Answers | Flowsmart Blog",
        desc="Plain-English guides on switchboard costs, EV chargers, safety switches and rental compliance from a licensed Melbourne's-west electrician.",
        body=content.page_blog_hub()))

    for p in content.BLOG_POSTS:
        A(dict(path=f"blog/{p['slug']}.html", crumb=p["h1"],
            crumbs=[("Blog", "blog.html")],
            title=p["title"], desc=p["desc"],
            schema_extra=[{
                "@type": "Article", "headline": p["h1"], "datePublished": p["date"],
                "dateModified": p["date"],
                "author": {"@id": PERSON_ID},
                "publisher": {"@id": SITE["domain"] + "/#business"},
                "mainEntityOfPage": SITE["domain"] + f"/blog/{p['slug']}.html",
                "image": SITE["domain"] + "/" + OG_IMG}],
            body=content.blog_post_body(p)))

    global AREA_PAGES
    AREA_PAGES = [(a["name"], f"areas/{a['slug']}.html") for a in content.AREA_DATA]
    A(dict(keywords="electrician Bacchus Marsh, electrician Melton, electrician Rowsley, electrician Maddingley, electrician Darley, electrician Ballan, electrician Cobblebank, electrician Caroline Springs, electrician Werribee, electrician Point Cook, electrician Sunshine", path="areas.html", crumb="Areas",
        title="Service Areas: Bacchus Marsh, Melton &amp; the West | Flowsmart",
        desc="Local electrician pages for Bacchus Marsh, Maddingley, Darley, Rowsley, Ballan, Melton, Cobblebank, Caroline Springs, Werribee, Point Cook and Sunshine.",
        schema_extra=[{"@type": "ItemList", "name": "Flowsmart Electrical service areas",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"Electrician {a['name']}",
                                 "url": SITE["domain"] + f"/areas/{a['slug']}"} for i, a in enumerate(content.AREA_DATA)]}],
        body=content.page_areas_hub()))

    for a in content.AREA_DATA:
        place_names = [x for x in a.get("suburbs", []) if "estate" not in x.lower()] or [a["name"]]
        A(dict(keywords=f"electrician {a['name']}, {a['name']} electrician, electrician near me {a['name']}, licensed electrician {a['name']}, "
                        f"switchboard upgrade {a['name']}, emergency electrician {a['name']}, EV charger installation {a['name']}",
            path=f"areas/{a['slug']}.html", crumb=a["name"],
            crumbs=[("Areas", "areas.html")],
            title=a["title"], desc=a["desc"], speakable=[".glance-lead", ".page-hero h1"],
            schema_extra=[{"@type": "Service", "@id": SITE["domain"] + f"/areas/{a['slug']}#service",
                "name": f"Electrician in {a['name']}",
                "serviceType": "Electrician", "provider": {"@id": SITE["domain"] + "/#business"},
                "description": re.sub(r"<[^>]+>", "", html.unescape(a["lede"])),
                "areaServed": [{"@type": "Place", "name": f"{x}, VIC",
                                "containedInPlace": {"@type": "State", "name": "Victoria"}} for x in place_names],
                "hasOfferCatalog": {"@type": "OfferCatalog", "name": f"Electrical services in {a['name']}",
                    "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": j}}
                                        for j in a.get("common", [])]},
                "url": SITE["domain"] + f"/areas/{a['slug']}"}],
            faqs=a["faqs"], body=content.area_page(a)))

    A(dict(keywords="Flowsmart Electrical reviews, electrician reviews Melbourne west, trusted electrician Melton", path="testimonials.html", crumb="Reviews",
        title="Reviews of Flowsmart Electrical | Verbatim & Verified",
        desc="Real reviews from Flowsmart Electrical customers across Melbourne's west — on time, clean, properly quoted, certified. Every word verbatim.",
        schema_extra=content.review_schema(),
        body=content.page_testimonials()))

    A(dict(keywords="electrician questions, do I need a switchboard upgrade, why does my safety switch trip, electrician call out fee Melbourne, certificate of electrical safety", path="faq.html", crumb="FAQ",
        title="FAQ: Quotes, Licensing & Common Problems | Flowsmart",
        desc="Every fair question answered straight: response times, free quotes, licences and insurance, certificates, safety switches, switchboards and EV chargers.",
        faqs=content.FAQ_HUB_FLAT,
        body=content.page_faq_hub()))

    A(dict(keywords="electrician near me, free electrical quote Melbourne, emergency electrician Melton, electrician Bacchus Marsh contact, book an electrician", path="contact.html", crumb="Contact",
        title="Free Quotes: Contact Flowsmart Electrical | 0468 057 479",
        desc="Get a free electrical quote answered within two business hours. Call 0468 057 479, email, or use the 60-second form. Melton, Bacchus Marsh & Melbourne's west.",
        body=content.page_contact()))

    A(dict(path="thank-you.html", crumb="Thank you", noindex=True, no_breadcrumb=True,
        title="Request Received | Flowsmart Electrical",
        desc="Your quote request has landed with Anthony. Expect a call or reply within two business hours, seven days a week, anywhere in Melbourne's west.",
        body=content.page_thank_you()))

    A(dict(path="404.html", crumb="Page not found", noindex=True, no_breadcrumb=True,
        title="Page Not Found | Flowsmart Electrical",
        desc="That page isn't wired in. Jump straight to services, switchboard upgrades, EV chargers, case studies or a free quote from Flowsmart Electrical.",
        body=content.page_404()))

    A(dict(path="privacy-policy.html", crumb="Privacy Policy",
        title="Privacy Policy | Flowsmart Electrical",
        desc="How Flowsmart Electrical collects, uses and protects your personal information — quote details, job records and analytics, under the Australian Privacy Principles.",
        body=content.page_privacy()))

    A(dict(path="terms-of-service.html", crumb="Terms of Service",
        title="Terms of Service | Flowsmart Electrical",
        desc="Plain-English service terms: fixed written quotes, certified work, a 12-month workmanship guarantee and payment by card, transfer or invoice.",
        body=content.page_terms()))

    for page in pages:
        render(page)

    # robots.txt
    blocked = "Disallow: /thank-you\nDisallow: /thank-you.html\nDisallow: /404\nDisallow: /404.html\n"
    ai_bots = ["Googlebot", "Bingbot", "Google-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User",
               "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Applebot", "Applebot-Extended"]
    named = "".join(f"User-agent: {b}\n" for b in ai_bots)
    (ROOT / "robots.txt").write_text(f"""# Search engines and AI answer engines are welcome to read and cite this site.
{named}Allow: /
{blocked}
User-agent: *
Allow: /
{blocked}
Sitemap: {SITE['domain']}/sitemap.xml
""", encoding="utf-8")

    # sitemap.xml
    urls = ""
    for page in pages:
        if page.get("noindex"):
            continue
        loc = SITE["domain"] + "/" + clean_path(page["path"])
        top = ("contact.html", "services.html", "get-a-free-quote.html",
               "areas/electrician-melton.html", "areas/electrician-bacchus-marsh.html")
        pr = "1.0" if page["path"] == "index.html" else ("0.9" if page["path"] in top else "0.7")
        # image sitemap: the real job photos each page shows (helps Google Images)
        built = (ROOT / page["path"]).read_text(encoding="utf-8")
        imgs = []
        for src in re.findall(r'<img src="(?:\.\./)*(assets/img/(?:jobs|remote)/[^"]+)"', built):
            if src not in imgs:
                imgs.append(src)
        img_xml = "".join(f"<image:image><image:loc>{SITE['domain']}/{x}</image:loc></image:image>" for x in imgs[:10])
        urls += f"  <url><loc>{loc}</loc><lastmod>{SITEMAP_LASTMOD}</lastmod><priority>{pr}</priority>{img_xml}</url>\n"
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + urls + "</urlset>\n",
        encoding="utf-8")

    # llms.txt — a plain-text map for AI answer engines (ChatGPT, Perplexity,
    # Google AI Overviews, Claude). Facts first, then every page worth citing.
    def plain(x):
        return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html.unescape(x))).strip()
    area_lines = "\n".join(
        f"- [Electrician {a['name']}]({SITE['domain']}/areas/{a['slug']}): {plain(a['lede'])}"
        + (f" Distance from base: {a['drive'].lower()}." if a.get("drive") and a["drive"] != "Home base" else "")
        for a in content.AREA_DATA)
    blog_lines = "\n".join(f"- [{plain(b['h1'])}]({SITE['domain']}/blog/{b['slug']}): {plain(b['desc'])}"
                           for b in content.BLOG_POSTS)
    faq_lines = "\n".join(f"- **{plain(q)}** {plain(a)}" for q, a in content.LANDING_FAQS)
    (ROOT / "llms.txt").write_text(f"""# {SITE['name']}

> Licensed electrical contractor based in {SITE['locality']}, Victoria (5 minutes from Bacchus Marsh,
> 15 from Melton), serving Bacchus Marsh, Maddingley, Darley, Rowsley, Ballan, Melton, Cobblebank,
> Caroline Springs, Werribee, Point Cook, Sunshine and the rest of Melbourne's west since {SITE['founded']}.
> Owner-operated by {SITE['owner']}.

## Key facts
- Business: {SITE['legal']}, Registered Electrical Contractor {SITE['rec'].replace('REC ', '')} (Energy Safe Victoria register)
- Owner: {SITE['owner']}, {SITE['licence']}
- Insurance: {SITE['insurance']}
- Base: {SITE['street']}, {SITE['locality']} {SITE['region']} {SITE['postcode']}
- Phone: {SITE['phone']} · Email: {SITE['email']}
- Hours: {SITE['hours_line']}
- Response: calls answered or returned within two business hours, seven days a week
- Quotes: free, fixed and in writing before work starts
- Every notifiable job is closed out with a Certificate of Electrical Safety
- Payment: tap-to-pay card on site, bank transfer or invoice

## Services
- [Residential electrical]({SITE['domain']}/services/residential-electrician): powerpoints, rewires, lighting, fans, smoke alarms, fault-finding
- [Switchboard upgrades]({SITE['domain']}/services/switchboard-upgrades): old fuse boards replaced, safety switches (RCDs) on every circuit, certified same day
- [EV charger installation]({SITE['domain']}/services/ev-charger-installation): 7-22kW home chargers, switchboard capacity checked first, solar-aware setups
- [Commercial & fitouts]({SITE['domain']}/services/commercial-electrical-fitouts): shop fitouts, factory maintenance, three-phase, test and tag

## Service areas
{area_lines}

## Common questions
{faq_lines}

## Guides
{blog_lines}

## Other pages
- [Free quote]({SITE['domain']}/get-a-free-quote)
- [Contact and directions]({SITE['domain']}/contact)
- [About Anthony Vella]({SITE['domain']}/about)
- [Case studies]({SITE['domain']}/case-studies): Kaisercraft warehouse, Vogue Hair Bar
- [Reviews]({SITE['domain']}/testimonials)
- [FAQ]({SITE['domain']}/faq)
""", encoding="utf-8")

    print(f"Built {len(pages)} pages + robots.txt, sitemap.xml, llms.txt")

if __name__ == "__main__":
    main()
