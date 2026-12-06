# Flowsmart Electrical — all page copy. Rebuild with: python3 build.py
# Tokens: %%PHONE%% %%TEL%% %%EMAIL%% %%OWNER%% %%PROMISE%% %%HOURS%% %%REL%% %%IMG:key%%

# ----------------------------------------------------------------- reviews --
# Verbatim from the current flowsmartelec.com.au testimonials page. Real names.
REVIEWS = [
    ("Colomba", "Anthony was great. I would highly recommend him to anyone. He quoted the job, came on time, was very clean (even removed his shoes) and did some other odd jobs around the house at no extra cost. He was a very pleasant and honest young man. I would use him again without hesitation.", True),
    ("Katrina", "They came and spent 45 minutes quoting, ensuring that all was covered as it was a big job. The workmanship was excellent. I highly recommend that others use this electrician.", False),
    ("Peter", "Excellent service. They made contact several times prior to the job being done and always returned calls promptly. They did a great job and cleaned up any mess. I'm very satisfied.", False),
    ("Vince", "Great guy and professional service. I would recommend them to everyone. Thank you very much, Anthony.", False),
    ("James", "The job was done very well and I'm very happy. Thanks again.", False),
    ("David S.", "Awesome service! Highly recommended.", False),
    ("Dawid K.", "The best!", False),
]

def review_schema():
    return [{
        "@type": "Review",
        "itemReviewed": {"@id": "https://flowsmartelec.com.au/#business"},
        "author": {"@type": "Person", "name": n},
        "reviewBody": b,
    } for n, b, _ in REVIEWS]

def marquee_cards():
    cards = ""
    for name, body, _ in REVIEWS:
        short = body if len(body) < 190 else body[:187].rsplit(" ", 1)[0] + "…"
        cards += f'''<figure class="review-card">
  <div class="stars" aria-label="Five star review">★★★★★</div>
  <blockquote>{short}</blockquote>
  <figcaption><span class="rv-av" aria-hidden="true">{name[0]}</span><span class="rv-who"><b>{name}</b><span>Verified customer · Melbourne&rsquo;s west</span></span></figcaption>
</figure>'''
    return cards

def suburb_ticker():
    subs = ["Bacchus Marsh", "Melton", "Rowsley", "Maddingley", "Darley", "Ballan", "Cobblebank",
            "Thornhill Park", "Caroline Springs", "Sunshine", "Braybrook", "Werribee", "Point Cook",
            "Hoppers Crossing", "Tarneit", "Deer Park"]
    bolt = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/></svg>'
    one = "".join(f'<span class="tk-item">{bolt}{x}</span>' for x in subs)
    # second copy is purely visual (seamless loop) — hide it from assistive tech
    return f'<div class="tk-set">{one}</div><div class="tk-set" aria-hidden="true">{one}</div>'

# ------------------------------------------------------------------ landing --
LANDING_FAQS = [
    ("Which suburbs do you cover?",
     "Anthony is based in Rowsley, just outside Bacchus Marsh, and works across Melbourne&rsquo;s west: Bacchus Marsh, Maddingley, Darley, Ballan, Melton, Cobblebank, Caroline Springs, Sunshine, Braybrook, Werribee, Point Cook, Tarneit and everywhere between. <a href='areas.html'>See every service area</a>. If you&rsquo;re nearby but not on that list, <a href='contact.html'>ask</a> — the answer is usually yes."),
    ("How fast will you get back to me?",
     "Within two business hours, seven days a week. If the call lands while Anthony is up a ladder, you&rsquo;ll get a call back the moment he&rsquo;s down — not Thursday week."),
    ("Do you charge a call-out fee?",
     "Quotes are free. For fault-finding and small repairs there&rsquo;s a standard call-out that&rsquo;s confirmed with you on the phone before anyone drives anywhere — you&rsquo;ll never discover a fee on the invoice."),
    ("Are you licensed and insured?",
     "Yes. Flowsmart Electrical is a Registered Electrical Contractor (REC 20672), Anthony holds a Victorian A Class licence (A44962), and the business carries $20&nbsp;million public liability insurance. Every job is closed out with a Certificate of Electrical Safety."),
    ("Can you install an EV charger at my house?",
     "Yes — home EV charging is one of our most requested jobs. Anthony checks your switchboard capacity first, recommends the right charger for your car and tariff, and installs it to standard. <a href='services/ev-charger-installation.html'>More on EV chargers</a>."),
    ("How do I know if my switchboard needs upgrading?",
     "Ceramic fuses, no safety switches, lights that flicker when the kettle&rsquo;s on, or breakers that trip weekly — any of these means it&rsquo;s worth a look. An old board isn&rsquo;t just annoying, it&rsquo;s the main fire risk in older homes. <a href='blog/switchboard-upgrade-cost-melbourne.html'>What an upgrade costs</a>."),
    ("Do you do commercial and factory work?",
     "All the time — shop fitouts, offices, warehouses and factories, plus ongoing maintenance contracts. See the <a href='case-studies.html'>Kaisercraft warehouse and Vogue Hair Bar fitout</a> for recent examples."),
]

def landing_body():
    faq_items = ""
    for i, (q, a) in enumerate(LANDING_FAQS):
        faq_items += f'''<div class="faq-item rv">
  <button class="faq-q" aria-expanded="false" aria-controls="faq-a{i}">
    <span>{q}</span>
    <svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>
  </button>
  <div class="faq-a" id="faq-a{i}"><p>{a}</p></div>
</div>'''

    rows = [
        ("Residential electrical",
         "Your home, sorted end to end",
         "Powerpoints, rewires, fans, downlights and feature lighting, smoke alarms, oven and stove installs, fault-finding — plus the safety checks that catch problems before they cost you. Anthony treats your place like his own. Shoes off at the door is standard, not a favour.",
         ["Powerpoints, rewiring &amp; fault-finding", "Lighting, fans &amp; downlights", "Smoke alarms &amp; safety checks"],
         "services/residential-electrician.html", "See residential work", "%%IMG:j_kitchen_pendant%%",
         "Kitchen with a linear pendant light and LED downlights installed by Flowsmart Electrical"),
        ("Switchboard upgrades &amp; safety",
         "The upgrade that protects everything else",
         "Old boards with ceramic fuses are the biggest electrical fire risk in western-suburbs homes. Flowsmart replaces them with modern boards and safety switches on every circuit — tested, tagged and certified the same day.",
         ["Full board replacements", "Safety switches (RCDs) on every circuit", "Underground mains &amp; metering"],
         "services/switchboard-upgrades.html", "See switchboard work", "%%IMG:j_team%%",
         "Two Flowsmart electricians in front of a newly installed switchboard"),
        ("EV charger installation",
         "Charge overnight, drive on sunlight prices",
         "A proper home charger turns an EV from a compromise into a no-brainer. Anthony sizes your switchboard, recommends the right unit for your car and tariff, and installs it clean — cable runs you don&rsquo;t notice, on a circuit that won&rsquo;t trip the house.",
         ["7kW home chargers, single or three phase", "Switchboard capacity assessment", "Off-peak &amp; solar-aware setups"],
         "services/ev-charger-installation.html", "See EV charger installs", None,
         ""),
        ("Commercial &amp; factories",
         "Fitouts and maintenance that don&rsquo;t stop trade",
         "From a 40-factory industrial estate to a hair salon fitout finished for opening day, Flowsmart runs commercial jobs around your trading hours, not ours. Cabling, lighting, three-phase power, test-and-tag and scheduled maintenance.",
         ["Shop &amp; office fitouts", "Warehouse &amp; factory maintenance", "Test &amp; tag, compliance, emergency work"],
         "services/commercial-electrical-fitouts.html", "See commercial work", "%%IMG:j_mains%%",
         "A new main switchboard and metering cabinet installed by Flowsmart on a commercial site"),
    ]
    rows_html = ""
    for i, (kicker, h, body, feats, link, linktext, img, alt) in enumerate(rows):
        feats_html = "".join(f'<li>{f}</li>' for f in feats)
        if img:
            media = f'''<a class="svc-media rv-clip" href="{link}" tabindex="-1" aria-hidden="true"><img src="{img}" alt="{alt}" loading="lazy" width="1400" height="1050"><span class="svc-chip"><svg viewBox="0 0 24 24"><path d="m5 13 4 4L19 7"/></svg>{feats[0]}</span></a>'''
        else:  # drawn panel — no stock photography on this site
            media = f'''<a class="svc-media svc-illus rv-clip" href="{link}" tabindex="-1" aria-hidden="true">
  <svg class="ev-art" viewBox="0 0 400 300"><rect x="150" y="40" width="100" height="160" rx="18" class="ev-unit"/><rect x="170" y="64" width="60" height="34" rx="6" class="ev-screen"/><path d="M196 116l-12 22h14l-6 20 18-28h-14l8-14z" class="ev-bolt"/><path d="M200 200v24c0 18 14 30 32 30h70" class="ev-cable"/><rect x="300" y="240" width="34" height="28" rx="6" class="ev-plug"/></svg>
  <span class="ev-spec"><b>7&nbsp;kW</b> single phase<br><b>22&nbsp;kW</b> three phase</span>
  <span class="svc-chip"><svg viewBox="0 0 24 24"><path d="m5 13 4 4L19 7"/></svg>{feats[0]}</span></a>'''
        rows_html += f'''<div class="svc-row {'svc-flip' if i % 2 else ''}">
  {media}
  <div class="svc-copy rv">
    <p class="svc-idx" aria-hidden="true">0{i + 1}<span>/04</span></p>
    <p class="eyebrow">{kicker}</p>
    <h3>{h}</h3>
    <p>{body}</p>
    <ul class="ticks">{feats_html}</ul>
    <a class="text-link" href="{link}">{linktext}<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg></a>
  </div>
</div>'''

    return f'''
<!-- 1 · HERO -->
<section class="hero" aria-label="Introduction">
  <div class="hero-bg" aria-hidden="true">
    <span class="hero-mesh"></span>
    <span class="hero-grain"></span>
    <span class="hero-grid"></span>
    <svg class="hero-circuit" viewBox="0 0 1440 760" preserveAspectRatio="xMidYMid slice">
      <g class="hc-traces">
        <path d="M-20 610 H300 l60 -60 H620 l40 40 H900"/>
        <path d="M1460 140 H1180 l-50 50 H940 l-30 -30 H760"/>
        <path d="M1460 700 H1240 l-40 -40 H1010"/>
        <path d="M80 -20 V120 l50 50 V300"/>
      </g>
      <g class="hc-pulses">
        <path pathLength="100" d="M-20 610 H300 l60 -60 H620 l40 40 H900"/>
        <path pathLength="100" d="M1460 140 H1180 l-50 50 H940 l-30 -30 H760"/>
        <path pathLength="100" d="M1460 700 H1240 l-40 -40 H1010"/>
        <path pathLength="100" d="M80 -20 V120 l50 50 V300"/>
      </g>
      <g class="hc-nodes"><circle cx="900" cy="590" r="4"/><circle cx="760" cy="160" r="4"/><circle cx="1010" cy="660" r="4"/><circle cx="130" cy="300" r="4"/></g>
    </svg>
  </div>
  <div class="hero-inner">
    <div class="hero-copy">
      <h1 data-hero><span class="hero-badge"><span class="hb-dot" aria-hidden="true"></span>Electrician · Bacchus Marsh &amp; Melton</span>
        <span class="h1-main">Power done properly.<br><em>Answered the first time.</em></span></h1>
      <p class="hero-sub" data-hero>Thirteen years on the tools across Melton, Bacchus Marsh and Melbourne&rsquo;s west. One electrician who picks up the phone, turns up when he said he would, and leaves your place cleaner than he found it.</p>
      <div class="hero-cta" data-hero>
        <a class="btn btn-volt btn-lg" href="#quote">Get a Free Quote</a>
        <a class="hero-call" href="tel:%%TEL%%">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.7 15.7 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.7.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.7.1.3 0 .7-.2 1l-2.2 2.1Z"/></svg>
          <span>or call %%OWNER%% — <b>%%PHONE%%</b></span>
        </a>
      </div>
      <ul class="trust-row" data-hero aria-label="Why Flowsmart">
        <li><span class="tr-val stars" aria-label="Five stars">★★★★★</span><span class="tr-lab">20+ Google reviews</span></li>
        <li><span class="tr-val">13 yrs</span><span class="tr-lab">On the tools since 2013</span></li>
        <li><span class="tr-val"><span class="tip" data-tip="Registered Electrical Contractor 20672. Check it on the Energy Safe Victoria register.">REC 20672</span></span><span class="tr-lab">Licensed contractor</span></li>
        <li><span class="tr-val">$20M</span><span class="tr-lab">Public liability</span></li>
      </ul>
    </div>

    <div class="hero-visual" data-hero>
      <span class="hv-ring" aria-hidden="true"></span>
      <figure class="hv-main">
        <img src="%%IMG:j_hero%%" alt="Anthony from Flowsmart Electrical beside the Flowsmart van on a commercial job" width="900" height="900" fetchpriority="high">
      </figure>
      <div class="hv-card hv-card-1">
        <span class="hvc-num">2 hrs</span>
        <span class="hvc-label">Answered or called back,<br>seven days a week</span>
      </div>
      <div class="hv-card hv-card-2">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg>
        <span class="hvc-label">Certificate of Electrical<br>Safety on every job</span>
      </div>
      <figure class="hv-review">
        <span class="stars" aria-label="Five star review">★★★★★</span>
        <blockquote>&ldquo;Came on time, was very clean &mdash; even removed his shoes.&rdquo;</blockquote>
        <figcaption><span class="hvr-av" aria-hidden="true">C</span>Colomba &middot; verified customer</figcaption>
      </figure>
    </div>
  </div>
  <a class="hero-scroll" href="#problem" aria-label="Scroll to content">
    <span></span>
  </a>
</section>

<!-- 1b · SUBURB TICKER -->
<div class="ticker" aria-label="Suburbs we cover">
  <div class="ticker-track">{suburb_ticker()}</div>
</div>

<!-- 2 · THE PROBLEM -->
<section class="problem" id="problem">
  <div class="wrap problem-grid">
    <div class="problem-copy">
      <p class="problem-line rv">You call three electricians. One rings back — Thursday week, maybe.</p>
      <p class="problem-line rv">Meanwhile the safety switch keeps tripping, the quote never lands, and a weekend job eats a month.</p>
      <p class="problem-line problem-punch rv">Finding a sparky isn&rsquo;t hard. Finding one who <em>answers, quotes and finishes</em> is.</p>
    </div>
    <div class="call-log rv" aria-hidden="true">
      <p class="cl-head"><span>Recents</span><span>Today</span></p>
      <div class="cl-item cl-miss" style="--d:0ms">
        <span class="cl-ico"><svg viewBox="0 0 24 24"><path d="M6.6 10.8a15.7 15.7 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.7.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.7.1.3 0 .7-.2 1l-2.2 2.1Z"/></svg></span>
        <span class="cl-txt"><b>Sparky #1</b><small>No answer &middot; left a voicemail</small></span><span class="cl-time">8:05</span>
      </div>
      <div class="cl-item cl-miss" style="--d:140ms">
        <span class="cl-ico"><svg viewBox="0 0 24 24"><path d="M6.6 10.8a15.7 15.7 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.7.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.7.1.3 0 .7-.2 1l-2.2 2.1Z"/></svg></span>
        <span class="cl-txt"><b>Sparky #2</b><small>&ldquo;We&rsquo;ll get back to you&rdquo;</small></span><span class="cl-time">8:12</span>
      </div>
      <div class="cl-item cl-ok" style="--d:280ms">
        <span class="cl-ico"><svg viewBox="0 0 24 24"><path d="m5 13 4 4L19 7"/></svg></span>
        <span class="cl-txt"><b>Flowsmart Electrical</b><small>Called back &middot; quote booked</small></span><span class="cl-time">9:40</span>
      </div>
    </div>
  </div>
</section>

<!-- 3 · THE SHIFT -->
<section class="shift" id="shift">
  <div class="wrap shift-grid">
    <div class="shift-copy rv">
      <p class="eyebrow">What changes with Flowsmart</p>
      <h2>One number. One bloke who owns the job.</h2>
      <p>No call centres, no subcontractor roulette. You deal with %%OWNER%% from first call to final test — and the little things say the most: he confirms before he drives, covers your floors, takes his shoes off at the door, and doesn&rsquo;t leave until the board is tested and the mess is gone.</p>
      <ul class="shift-list">
        <li class="rv"><b>Answered in hours, not days.</b> %%PROMISE%%</li>
        <li class="rv"><b>Quoted properly.</b> Anthony once spent 45 minutes quoting one job so nothing was missed. The customer wrote a review about it.</li>
        <li class="rv"><b>Certified, every time.</b> A Certificate of Electrical Safety with every job — your proof it&rsquo;s done to standard.</li>
      </ul>
      <a class="btn btn-volt" href="#quote">Get a Free Quote</a>
    </div>
    <div class="shift-media">
      <figure class="shift-img si-1 rv-clip"><img sizes="(max-width: 900px) 80vw, 480px" src="%%IMG:j_roughin%%" alt="A Flowsmart electrician running new wiring through a wall frame during a renovation" loading="lazy" width="1400" height="1266"></figure>
      <figure class="shift-img si-2 rv-clip"><img sizes="(max-width: 900px) 45vw, 260px" src="%%IMG:j_team%%" alt="Two Flowsmart electricians in front of a newly installed switchboard" loading="lazy" width="1050" height="1400"></figure>
      <figure class="shift-img si-3 rv-clip"><img sizes="(max-width: 900px) 45vw, 260px" src="%%IMG:j_kitchen_led%%" alt="Kitchen with LED strip lighting under the cabinets, wired by Flowsmart" loading="lazy" width="1400" height="1050"></figure>
      <p class="shift-badge rv" style="--d:300ms"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg>Floors covered &middot; shoes off &middot; mess gone</p>
    </div>
  </div>
</section>

<!-- 3b · NUMBERS -->
<section class="stats" aria-label="Flowsmart in numbers">
  <div class="wrap stats-grid">
    <div class="stat rv"><span class="stat-n"><span data-count="13">13</span>+</span><span class="stat-l">Years on the tools across Melbourne&rsquo;s west</span></div>
    <div class="stat rv" style="--d:100ms"><span class="stat-n"><span data-count="2">2</span> hr</span><span class="stat-l">Response promise, seven days a week</span></div>
    <div class="stat rv" style="--d:200ms"><span class="stat-n"><span data-count="100">100</span>%</span><span class="stat-l">Of jobs closed out with a safety certificate</span></div>
    <div class="stat rv" style="--d:300ms"><span class="stat-n">$<span data-count="20">20</span>M</span><span class="stat-l">Public liability cover on every job</span></div>
  </div>
</section>

<!-- 4 · HOW IT WORKS -->
<section class="how" id="how">
  <div class="wrap">
    <p class="eyebrow rv">How it works</p>
    <h2 class="rv">Three steps between you and done</h2>
    <div class="steps">
      <article class="step-card rv" style="--d:0ms">
        <span class="step-num" aria-hidden="true">01</span>
        <svg class="step-ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.7 15.7 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.7.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.7.1.3 0 .7-.2 1l-2.2 2.1Z"/></svg>
        <h3>Tell us the job</h3>
        <p>Sixty seconds on the <a href="#quote">quote form</a>, or call %%PHONE%%. Either way you hear back within two business hours — with real questions, not a script.</p>
      </article>
      <article class="step-card rv" style="--d:120ms">
        <span class="step-num" aria-hidden="true">02</span>
        <svg class="step-ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 12h6m-6 4h6M9 8h2m8-5H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V7l-4-4Z"/></svg>
        <h3>Get a real quote</h3>
        <p>Big jobs get a proper on-site look, not a guess over the phone. You get one written price with everything included — and it doesn&rsquo;t move on the invoice.</p>
      </article>
      <article class="step-card rv" style="--d:240ms">
        <span class="step-num" aria-hidden="true">03</span>
        <svg class="step-ico" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg>
        <h3>Done &amp; certified</h3>
        <p>On time, floors covered, every circuit tested. You get a <span class="tip" data-tip="Certificate of Electrical Safety: the legal record that the work meets Australian standards">COES certificate</span>, a tidy site, and tap-to-pay on the spot if you want it squared away.</p>
      </article>
    </div>
    <div class="center rv"><a class="btn btn-volt btn-lg" href="#quote">Start with a Free Quote</a></div>
  </div>
</section>

<!-- 5 · SOCIAL PROOF -->
<section class="reviews" id="reviews">
  <div class="wrap rev-head">
    <div>
      <p class="eyebrow rv">Word of mouth, in writing</p>
      <h2 class="rv">The reviews read like this because the jobs go like this</h2>
    </div>
    <a class="rating-card rv" href="testimonials.html">
      <span class="rc-score">★★★★★</span>
      <span class="rc-txt"><b>20+ five-star reviews</b><small>From homes and businesses across the west</small></span>
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>
    </a>
  </div>
  <figure class="pull-quote rv">
    <blockquote>&ldquo;He quoted the job, came on time, was very clean — even removed his shoes — and did some other odd jobs around the house at no extra cost.&rdquo;</blockquote>
    <figcaption><b>Colomba</b> · Verified customer</figcaption>
  </figure>
  <div class="marquee" data-marquee>
    <div class="marquee-track">{marquee_cards()}</div>
  </div>
  <p class="reviews-foot rv">Verbatim reviews from Flowsmart customers · <a href="case-studies.html">see the jobs behind them</a></p>
</section>

<!-- 6 · SERVICE DEEP-DIVE -->
<section class="services" id="services">
  <div class="wrap">
    <div class="sec-head">
      <div>
        <p class="eyebrow rv">What we do</p>
        <h2 class="rv">Four things, done properly</h2>
      </div>
      <a class="text-link rv" href="services.html">All services<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg></a>
    </div>
    {rows_html}
  </div>
</section>

<!-- 6b · RECENT WORK -->
<section class="work" id="work">
  <div class="wrap">
    <div class="sec-head">
      <div>
        <p class="eyebrow rv">Recent work</p>
        <h2 class="rv">Finished properly, photographed after</h2>
      </div>
      <a class="text-link rv" href="case-studies.html">See the case studies<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg></a>
    </div>
    <div class="work-grid">
      <a class="work-tile wt-a rv-clip" href="services/residential-electrician.html">
        <img sizes="(max-width: 900px) 100vw, 600px" src="%%IMG:j_kitchen_pendant%%" alt="Kitchen with a linear pendant light and LED downlights installed by Flowsmart Electrical" loading="lazy" width="1400" height="1050">
        <span class="wt-cap"><small>Residential</small><b>Kitchen pendant &amp; downlights</b></span>
      </a>
      <a class="work-tile wt-b rv-clip" href="case-studies.html" style="--d:100ms">
        <img src="%%IMG:vogue_3%%" alt="Vogue Hair Bar shopfront with interior lighting by Flowsmart Electrical" loading="lazy" width="427" height="640">
        <span class="wt-cap"><small>Salon fitout</small><b>Vogue Hair Bar</b></span>
      </a>
      <a class="work-tile wt-c rv-clip" href="case-studies.html" style="--d:200ms">
        <img src="%%IMG:kaiser_1%%" alt="Kaisercraft shopfront with illuminated signage and store lighting installed by Flowsmart Electrical" loading="lazy" width="640" height="414">
        <span class="wt-cap"><small>Commercial fitout</small><b>Kaisercraft store</b></span>
      </a>
      <a class="work-tile wt-d rv-clip" href="services/switchboard-upgrades.html" style="--d:300ms">
        <img sizes="(max-width: 900px) 50vw, 300px" src="%%IMG:j_mains%%" alt="A new main switchboard and metering cabinet installed by Flowsmart on a commercial site" loading="lazy" width="1050" height="1400">
        <span class="wt-cap"><small>Commercial</small><b>Main switchboard &amp; metering</b></span>
      </a>
    </div>
  </div>
</section>

<!-- 7 · BENEFITS GRID -->
<section class="benefits" id="promise-grid">
  <div class="wrap">
    <p class="eyebrow rv">Why people stay</p>
    <h2 class="rv">The boring stuff, guaranteed in writing</h2>
    <div class="bene-grid">
      <article class="bene-card bene-hero rv">
        <span class="bene-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3 5 6v5c0 4.6 3 8.3 7 10 4-1.7 7-5.4 7-10V6l-7-3Z"/><path d="m9 12 2 2 4-4"/></svg></span>
        <h3>The Flowsmart Guarantee</h3>
        <p>If something&rsquo;s not right, %%OWNER%% comes back and makes it right — no charge, no argument. Every job is closed out with a Certificate of Electrical Safety and backed by $20M public liability insurance.</p>
        <a class="btn btn-volt" href="#quote">Get a Free Quote</a>
      </article>
      <article class="bene-card rv"><span class="bene-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><h3>Two-hour response</h3><p>%%PROMISE%% Missed calls get returned the moment %%OWNER%% is off the tools.</p></article>
      <article class="bene-card rv"><span class="bene-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5Z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg></span><h3>Written quotes that hold</h3><p>The price you approve is the price you pay. Variations only ever happen with your say-so, in writing, before the work.</p></article>
      <article class="bene-card rv"><span class="bene-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="9" r="5"/><path d="m8.5 13.5-1.5 7 5-2.5 5 2.5-1.5-7"/></svg></span><h3>Licensed &amp; checkable</h3><p><span class="tip" data-tip="Search 'Flowsmart' on the Energy Safe Victoria contractor register to verify">REC 20672</span> · A Class Licence A44962 · ACRS Master Cabler. Look us up before you let anyone near your board — you should do that with every trade.</p></article>
      <article class="bene-card rv"><span class="bene-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/></svg></span><h3>Clean-site habit</h3><p>Floors covered, shoes off, mess gone. It&rsquo;s in the reviews because it happens on every job, not just the ones being watched.</p></article>
      <article class="bene-card rv"><span class="bene-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h3"/></svg></span><h3>Easy payment</h3><p>Tap-to-pay card on site, bank transfer or invoice — whatever suits. No deposit for standard residential work.</p></article>
    </div>
  </div>
</section>

<!-- 7b · AREAS -->
<section class="home-areas" id="areas">
  <div class="wrap">
    <div class="sec-head">
      <div>
        <p class="eyebrow rv">Local to the west</p>
        <h2 class="rv">Your local electrician in Bacchus Marsh, Melton and beyond</h2>
      </div>
      <a class="text-link rv" href="areas.html">All service areas<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg></a>
    </div>
    <p class="home-areas-lede rv">Flowsmart is based in Rowsley: about five minutes from Maddingley and Bacchus Marsh, ten from Darley and fifteen from Melton, so the van is close when something trips. Pick your suburb for local jobs and answers.</p>
    <div class="area-links rv">{home_area_cards()}
    </div>
  </div>
</section>

<!-- 8 · FAQ -->
<section class="faq faq-split-sec" id="faq">
  <div class="wrap faq-split">
    <div class="faq-aside">
      <p class="eyebrow rv">Fair questions</p>
      <h2 class="rv">Things people ask before they book</h2>
      <div class="ask-card rv">
        <span class="ask-av" aria-hidden="true">A</span>
        <div>
          <b>Still got a question?</b>
          <p>Ask %%OWNER%% directly &mdash; he&rsquo;ll give you a straight answer, not a sales pitch.</p>
          <a class="ask-tel" href="tel:%%TEL%%"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.7 15.7 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.7.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.7.1.3 0 .7-.2 1l-2.2 2.1Z"/></svg>%%PHONE%%</a>
        </div>
      </div>
    </div>
    <div class="faq-list">
      {faq_items}
    </div>
  </div>
</section>

<!-- 9 · FINAL CTA + INQUIRY -->
<section class="final-cta">
  <div class="glow-ring" aria-hidden="true"></div>
  <div class="wrap final-grid">
    <div class="final-copy rv">
      <p class="eyebrow eyebrow-light">Free quote · No obligation</p>
      <h2>One call. One quote.<br>Done properly.</h2>
      <p>Tell %%OWNER%% what needs doing and he&rsquo;ll come back to you within two business hours — seven days a week, %%HOURS%%.</p>
      <ul class="final-ticks">
        <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg>Free, no-obligation written quote</li>
        <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg>Reply within two business hours</li>
        <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg>Licensed REC 20672 &middot; $20M insured</li>
      </ul>
      <a class="final-phone" href="tel:%%TEL%%"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.7 15.7 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.7.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.7.1.3 0 .7-.2 1l-2.2 2.1Z"/></svg>%%PHONE%%</a>
      <p class="final-fine">Prefer email? <a href="mailto:%%EMAIL%%">%%EMAIL%%</a></p>
    </div>
    <div class="final-form rv" id="quote">%%QUOTE_FORM%%</div>
  </div>
</section>'''

# ================================================================ subpages ==

def page_hero(eyebrow, h1, lede, cta_label="Get a Free Quote", cta_href="%%REL%%contact.html#quote",
              image=None, alt="", tone="dark"):
    """Each page gets its own hero: dark band, its own photo, breadcrumbs inside.
    Falls back to a clean text-only band when no image suits the page."""
    visual = ""
    if image:
        visual = f'''<div class="ph-visual"><figure><img src="{image}" alt="{alt}" width="640" height="427" fetchpriority="high"></figure></div>'''

    # The secondary link must never repeat the primary. When the button is
    # already a tel: link (the contact page), offering "or call <same number>"
    # beside it is two identical CTAs — so the secondary points at the form
    # instead. Keeps the pair to two genuinely different actions.
    if cta_href.startswith("tel:"):
        secondary = '''<a class="hero-call" href="#quote">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h16v16H4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M8 9h8M8 13h8M8 17h4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
          <span>or <b>send the quote form</b></span>
        </a>'''
    else:
        secondary = '''<a class="hero-call" href="tel:%%TEL%%">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.7 15.7 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.7.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.7.1.3 0 .7-.2 1l-2.2 2.1Z"/></svg>
          <span>or call <b>%%PHONE%%</b></span>
        </a>'''

    return f'''<section class="page-hero ph-{tone} {"ph-has-img" if image else "ph-no-img"}">
  <div class="ph-bg" aria-hidden="true"><span class="ph-mesh"></span><span class="ph-grain"></span><span class="hero-grid"></span></div>
  <div class="wrap ph-inner">
    <div class="ph-copy">
      %%BREADCRUMBS%%
      <p class="eyebrow eyebrow-light">{eyebrow}</p>
      <h1>{h1}</h1>
      <p class="lede">{lede}</p>
      <div class="hero-cta">
        <a class="btn btn-volt btn-lg" href="{cta_href}">{cta_label}</a>
        {secondary}
      </div>
      <ul class="ph-trust" aria-label="Why Flowsmart">
        <li><span class="stars" aria-hidden="true">★★★★★</span> 20+ reviews</li>
        <li>REC 20672</li>
        <li>$20M insured</li>
        <li>2-hr response</li>
      </ul>
    </div>
    {visual}
  </div>
</section>'''

def faq_block(faqs, title="Fair questions"):
    items = ""
    for i, (q, a) in enumerate(faqs):
        items += f'''<div class="faq-item rv">
  <button class="faq-q" aria-expanded="false" aria-controls="pfaq-{i}">
    <span>{q}</span>
    <svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>
  </button>
  <div class="faq-a" id="pfaq-{i}"><p>{a}</p></div>
</div>'''
    return f'''<section class="faq">
  <div class="wrap-narrow">
    <p class="eyebrow rv">{title}</p>
    <h2 class="rv">Before you book</h2>
    {items}
  </div>
</section>'''

def gallery(items, caption):
    figs = "".join(
        f'''<figure class="g-item rv-clip"><img sizes="(max-width: 640px) 100vw, (max-width: 1080px) 50vw, 400px" src="{src}" alt="{alt}" loading="lazy" width="640" height="427"><figcaption>{cap}</figcaption></figure>'''
        for src, alt, cap in items)
    return f'''<section class="gallery-sec">
  <div class="wrap">
    <p class="eyebrow rv">On the tools</p>
    <h2 class="rv">{caption}</h2>
    <div class="gallery-grid">{figs}</div>
  </div>
</section>'''

def cta_band(h="Ready when you are.", sub="Free quote, answered within two business hours."):
    return f'''<section class="cta-band">
  <div class="wrap cta-band-inner">
    <div><h2>{h}</h2><p>{sub}</p></div>
    <div class="cta-band-actions">
      <a class="btn btn-volt btn-lg" href="%%REL%%contact.html#quote">Get a Free Quote</a>
      <a class="hero-call" href="tel:%%TEL%%">%%PHONE%%</a>
    </div>
  </div>
</section>'''

def svc_body(h1, eyebrow, lede, intro_h, intro, ticks, gal_items, gal_caption, faqs, related, hero_img=None, hero_alt=''):
    ticks_html = "".join(f"<li>{t}</li>" for t in ticks)
    rel_html = "".join(f'<a class="chip" href="{h}">{t}</a>' for t, h in related)
    return f'''{page_hero(eyebrow, h1, lede, image=hero_img, alt=hero_alt)}
<section class="svc-detail">
  <div class="wrap svc-detail-grid">
    <div class="rv">
      <h2>{intro_h}</h2>
      {intro}
    </div>
    <aside class="svc-side rv">
      <h3>What&rsquo;s included</h3>
      <ul class="ticks">{ticks_html}</ul>
      <p class="side-promise">%%PROMISE%%</p>
    </aside>
  </div>
</section>
{gallery(gal_items, gal_caption)}
{faq_block(faqs)}
<section class="related"><div class="wrap"><p class="eyebrow">Keep reading</p><div class="chips">{rel_html}</div></div></section>
{cta_band()}'''

# ---- residential ----
RES_FAQS = [
    ("Do you do small jobs, or only big ones?",
     "Both. A single powerpoint gets the same booking, the same care and the same certificate as a full rewire. Small jobs are often bundled — customers regularly have Anthony knock over three or four little things in one visit."),
    ("Will you actually turn up on time?",
     "Yes — and you get a confirmation before Anthony drives, so you&rsquo;re never waiting on a maybe. If a job before yours runs long, you hear about it early, not at 5pm."),
    ("Can you find why my safety switch keeps tripping?",
     "That&rsquo;s bread-and-butter fault-finding. It&rsquo;s usually one appliance, one circuit or moisture in a fitting — Anthony isolates it methodically instead of guessing and swapping parts. <a href='../blog/safety-switch-tripping.html'>Why safety switches trip</a>."),
    ("Do I get a certificate for the work?",
     "Every job that requires one gets a Certificate of Electrical Safety (COES). Keep it — it matters for insurance and when you sell."),
    ("Which areas do you cover for home jobs?",
     "Bacchus Marsh, Maddingley, Darley, Rowsley, Ballan, Melton, Cobblebank, Caroline Springs, Sunshine, Werribee, Point Cook, Tarneit and the suburbs between. Based in Rowsley, just outside Bacchus Marsh, so the western suburbs are the home patch."),
]
def page_residential():
    return svc_body(
        "Residential electrician in Melbourne&rsquo;s west",
        "Residential electrical",
        "Powerpoints to full rewires across Melton, Bacchus Marsh, Caroline Springs and the western suburbs — done clean, done once, certified every time.",
        "Your home, treated like his own",
        '''<p>Most electrical bad experiences aren&rsquo;t about wiring — they&rsquo;re about behaviour. Not answering. Not turning up. Leaving dust in every room. Flowsmart is built on the opposite habits: confirmed bookings, covered floors, shoes off at the door, and a vacuum before the van leaves.</p>
<p>On the technical side, Anthony has thirteen years across every corner of home electrical: rewires in weatherboard originals, new builds and multi-unit developments, fault-finding in homes where three other sparkies gave up, smoke alarm compliance, and the lighting work — fans, downlights, pendants, feature lighting — that changes how a room feels.</p>
<p>If your home still runs on an old board with ceramic fuses, start with the <a href="switchboard-upgrades.html">switchboard page</a> — it&rsquo;s the single upgrade that protects everything else.</p>''',
        ["Powerpoints, USB points &amp; rewiring", "Fans, downlights &amp; feature lighting",
         "Oven, stove &amp; appliance circuits", "Smoke alarms to AS 3786",
         "Safety checks &amp; fault-finding", "New builds &amp; multi-unit developments"],
        [("%%IMG:j_kitchen_pendant%%", "Kitchen with a linear pendant light and LED downlights installed by Flowsmart", "Kitchen pendant &amp; downlights"),
         ("%%IMG:j_kitchen_led%%", "LED strip lighting under kitchen cabinets above a gas cooktop", "LED strip lighting &amp; appliance circuits"),
         ("%%IMG:j_roughin%%", "A Flowsmart electrician running new wiring through a wall frame during a renovation", "Rough-in wiring during a renovation"),
         ("%%IMG:j_team%%", "Two Flowsmart electricians in front of a newly installed switchboard", "New switchboard, installed and signed off")],
        "Recent residential work",
        RES_FAQS,
        [("Switchboard upgrades", "switchboard-upgrades.html"),
         ("EV charger installation", "ev-charger-installation.html"),
         ("What a switchboard upgrade costs", "../blog/switchboard-upgrade-cost-melbourne.html"),
         ("Rental safety checks in Victoria", "../blog/rental-electrical-safety-checks-victoria.html")],
        hero_img="%%IMG:j_kitchen_pendant%%", hero_alt="Kitchen with a linear pendant light and LED downlights installed by Flowsmart")

# ---- switchboards ----
SB_FAQS = [
    ("How do I know my board needs upgrading?",
     "Ceramic fuses, no safety switches, a board that&rsquo;s warm to touch, breakers tripping weekly, or flickering when big appliances start — any one of these is enough to book an inspection. Two or more means don&rsquo;t wait."),
    ("How long does a switchboard upgrade take?",
     "Most single-home upgrades are done in a day, power back on the same evening. Underground mains or metering changes can add time — you&rsquo;ll know from the quote, not on the day."),
    ("Will my power be off the whole time?",
     "Off for the working hours of the swap, yes — that&rsquo;s unavoidable. Anthony schedules around what matters (medical equipment, freezers, work-from-home days) and confirms the outage window before booking."),
    ("Is an old board actually dangerous?",
     "Old rewireable fuse boards don&rsquo;t have RCD protection — the technology that cuts power in milliseconds when current leaks through a person. They&rsquo;re also the most common origin point for house fires in older suburbs. It&rsquo;s the one upgrade Anthony recommends without hesitation."),
    ("What does it cost?",
     "Depends on circuits, mains and metering — see the honest breakdown in <a href='../blog/switchboard-upgrade-cost-melbourne.html'>our switchboard cost guide</a>. You get a fixed written quote before anything is touched."),
]
def page_switchboards():
    return svc_body(
        "Switchboard upgrades in Melbourne&rsquo;s west",
        "Switchboards &amp; safety",
        "Replace the old fuse board before it fails you. Modern boards, safety switches on every circuit, tested and certified the same day.",
        "The upgrade that protects everything else",
        '''<p>Everything electrical in your home passes through one grey box. If that box is thirty years old, running ceramic fuses with no safety switches, then every other job — the new oven, the EV charger, the extra powerpoints — is building on a weak foundation.</p>
<p>A Flowsmart upgrade replaces the lot: modern circuit breakers, <span class="tip" data-tip="Residual Current Devices: safety switches that cut power in under 30 milliseconds when current leaks">RCD protection</span> on every circuit, clear labelling, and surge protection where it earns its keep. Underground mains and metering upgrades are handled in the same visit where needed.</p>
<p>Every board is load-tested circuit by circuit before handover, and you get the Certificate of Electrical Safety on the spot.</p>''',
        ["Full board replacement &amp; relabelling", "Safety switches (RCDs) on every circuit",
         "Surge protection", "Underground mains &amp; consumer mains",
         "Meter isolation &amp; coordination", "Same-day test, tag &amp; certificate"],
        [("%%IMG:j_team%%", "Two Flowsmart electricians in front of a newly installed switchboard", "New switchboard, installed and labelled"),
         ("%%IMG:j_mains%%", "A new main switchboard and metering cabinet on a commercial site", "Main switchboard &amp; metering"),
         ("%%IMG:j_roughin%%", "New circuits being run through a wall frame back to the board", "Circuits run back to the new board")],
        "Board upgrades, before and after",
        SB_FAQS,
        [("What upgrades cost in 2026", "../blog/switchboard-upgrade-cost-melbourne.html"),
         ("Why safety switches trip", "../blog/safety-switch-tripping.html"),
         ("Residential electrical", "residential-electrician.html"),
         ("EV chargers need board capacity", "ev-charger-installation.html")],
        hero_img="%%IMG:j_team%%", hero_alt="Two Flowsmart electricians in front of a newly installed switchboard")

# ---- EV ----
EV_FAQS = [
    ("Can my switchboard handle an EV charger?",
     "That&rsquo;s the first thing Anthony checks — for free, as part of the quote. Many western-suburbs homes need a minor board tidy-up or a dedicated circuit; some need nothing at all. You&rsquo;ll know before you buy a charger."),
    ("Single phase or three phase?",
     "Most homes are single phase, which supports a 7kW charger — a full overnight charge for almost any EV. If you have three phase (or want it), 11–22kW is possible. Anthony sizes it to your car, your driving and your tariff, not to the dearest unit on the shelf."),
    ("Can it charge from my solar?",
     "Yes — several chargers can follow your solar output so you&rsquo;re charging on sunlight instead of the grid. If you have panels, say so in the quote form; it changes the recommendation."),
    ("How long does installation take?",
     "A straightforward install with the board nearby is half a day. Long cable runs or board upgrades extend that — the written quote states the time as well as the price."),
    ("Do you supply the charger or just install it?",
     "Either. Anthony can supply proven units at trade pricing or install one you&rsquo;ve bought — after checking it&rsquo;s compliant and right for your setup."),
]
def page_ev():
    return svc_body(
        "EV charger installation, Melbourne&rsquo;s west",
        "EV charging at home",
        "Wake up to a full battery. Home chargers sized to your car, your board and your tariff — installed clean and certified.",
        "Charge overnight, skip the queue",
        '''<p>Public charging works until it doesn&rsquo;t — the queue, the app, the bay that&rsquo;s ICE&rsquo;d. A home charger ends all of it: plug in at night, leave full every morning, and pay off-peak (or solar) rates instead of public fast-charge prices.</p>
<p>The install matters more than the brand. A charger is a big continuous load — the biggest single appliance most homes will ever add — so Anthony starts at the switchboard: capacity, protection, and a dedicated circuit run cleanly to where the car actually parks. No daisy-chained powerpoints, no cable draped across a wall.</p>
<p>Flowsmart installs across Melton, Caroline Springs, Point Cook, Werribee, Tarneit and the growth suburbs where EVs are landing fastest — read the <a href="../blog/ev-charger-installation-home-guide.html">home charging guide</a> if you&rsquo;re still weighing it up.</p>''',
        ["7kW single-phase &amp; 11–22kW three-phase installs", "Switchboard capacity assessment first",
         "Dedicated protected circuit", "Solar-aware &amp; off-peak configurations",
         "Supply &amp; install or install-only", "COES certificate with every install"],
        [("%%IMG:j_team%%", "Two Flowsmart electricians in front of a newly installed switchboard", "Board capacity checked before any charger goes in"),
         ("%%IMG:j_mains%%", "A main switchboard and metering cabinet on site", "Supply and metering checked for the extra load"),
         ("%%IMG:j_van%%", "Anthony from Flowsmart Electrical beside the Flowsmart van", "Quoted, installed and certified by Flowsmart")],
        "EV charging installs",
        EV_FAQS,
        [("The home EV charging guide", "../blog/ev-charger-installation-home-guide.html"),
         ("Switchboard upgrades", "switchboard-upgrades.html"),
         ("What upgrades cost", "../blog/switchboard-upgrade-cost-melbourne.html"),
         ("Residential electrical", "residential-electrician.html")],
        hero_img="%%IMG:j_van%%", hero_alt="Anthony from Flowsmart Electrical beside the Flowsmart van on a job")

# ---- commercial ----
COM_FAQS = [
    ("Do you work around trading hours?",
     "Yes — that&rsquo;s the point. Salon fitouts happen between close and open; factory work slots into planned downtime. The Vogue Hair Bar fitout was finished without costing the owner a single trading day."),
    ("Can you handle three-phase and machinery?",
     "Yes. Factories and warehouses are a big part of the week — three-phase supply, machine circuits, high-bay lighting and the maintenance schedules that keep WorkSafe and your insurer satisfied."),
    ("Do you do test and tag?",
     "Yes — scheduled test-and-tag, RCD trip testing, exit and emergency light checks, all documented so an audit is a formality instead of a scramble."),
    ("Can we put you on a maintenance contract?",
     "That&rsquo;s how most commercial clients use Flowsmart — a schedule that suits the site, priority response between visits, and one contact who already knows your board. Flowsmart currently maintains sites from single shops to a 40-factory estate."),
    ("Are you insured for commercial sites?",
     "$20M public liability, White Card, EWPA licence for elevated work platforms, and ACRS Master Cabler registration for structured cabling. Paperwork available before you ask."),
]
def page_commercial():
    return svc_body(
        "Commercial electricians &amp; fitouts, Melbourne&rsquo;s west",
        "Commercial &amp; industrial",
        "Fitouts, factories and maintenance contracts across the western suburbs — scheduled around your trade, not ours.",
        "Downtime is the real cost. We plan around it.",
        '''<p>Commercial electrical isn&rsquo;t harder than residential — it&rsquo;s less forgiving. A tripped circuit at home is an annoyance; in a salon on a Saturday it&rsquo;s a day of refunds. So Flowsmart plans commercial work backwards from your trading calendar: fitouts staged between close and open, factory work in planned windows, and everything tested before handback.</p>
<p>Anthony has run electrical for shop fitouts, offices, dental practices, restaurants and warehouses — including the full electrical fitout of the Kaisercraft warehouse and ongoing maintenance across a 40-factory industrial estate in Braybrook. See both in the <a href="../case-studies.html">case studies</a>.</p>
<p>For ongoing sites, a maintenance contract gets you scheduled compliance work plus priority response — one sparky who already knows your board beats a stranger reading it cold at emergency rates.</p>''',
        ["Shop, office &amp; hospitality fitouts", "Factory &amp; warehouse maintenance",
         "Three-phase supply &amp; machine circuits", "High-bay &amp; emergency lighting",
         "Test &amp; tag, RCD testing, compliance", "Structured cabling (ACRS Master Cabler)"],
        [("%%IMG:kaiser_1%%", "Warehouse electrical fitout at Kaisercraft by Flowsmart Electrical", "Kaisercraft warehouse fitout"),
         ("%%IMG:kaiser_2%%", "Completed commercial electrical installation inside the Kaisercraft site", "Kaisercraft — completed install"),
         ("%%IMG:vogue_4%%", "Salon lighting and power installed at Vogue Hair Bar", "Vogue Hair Bar fitout"),
         ("%%IMG:vogue_2%%", "Feature lighting at the Vogue Hair Bar salon fitout", "Feature lighting, salon floor"),
         ("%%IMG:j_mains%%", "A new main switchboard and metering cabinet on a commercial site", "Main switchboard &amp; metering"),
         ("%%IMG:j_van%%", "Anthony from Flowsmart Electrical beside the Flowsmart van at a commercial job", "On site at a commercial build")],
        "Commercial jobs on the board",
        COM_FAQS,
        [("Kaisercraft &amp; Vogue case studies", "../case-studies.html"),
         ("Switchboard upgrades", "switchboard-upgrades.html"),
         ("About Anthony", "../about.html"),
         ("Talk through a fitout", "../contact.html")],
        hero_img="%%IMG:kaiser_2%%", hero_alt="Ceiling lighting across the Kaisercraft store floor, installed by Flowsmart Electrical")

# ---- services hub ----
def page_services_hub():
    cards = [
        ("Residential electrical", "Powerpoints to full rewires — clean, certified home electrical.", "services/residential-electrician.html", "%%IMG:j_kitchen_pendant%%", "Kitchen with a linear pendant light and LED downlights installed by Flowsmart"),
        ("Switchboard upgrades", "Replace the old fuse board before it fails you.", "services/switchboard-upgrades.html", "%%IMG:j_team%%", "Two Flowsmart electricians in front of a newly installed switchboard"),
        ("EV charger installation", "Wake up to a full battery, on off-peak or solar rates.", "services/ev-charger-installation.html", "%%IMG:j_van%%", "Anthony from Flowsmart Electrical beside the Flowsmart van"),
        ("Commercial &amp; factories", "Fitouts and maintenance scheduled around your trade.", "services/commercial-electrical-fitouts.html", "%%IMG:kaiser_1%%", "Commercial warehouse electrical fitout"),
    ]
    cards_html = "".join(f'''<a class="svc-card rv" href="{h}">
  <div class="svc-card-img"><img sizes="(max-width: 900px) 100vw, 600px" src="{img}" alt="{alt}" loading="lazy" width="640" height="420"></div>
  <div class="svc-card-body"><h2>{t}</h2><p>{d}</p><span class="text-link">View service &amp; gallery<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg></span></div>
</a>''' for t, d, h, img, alt in cards)
    return f'''{page_hero("Services", "Electrical services across Melbourne&rsquo;s west",
    "Four core services, one standard: answered fast, quoted in writing, finished certified. Every service page includes a gallery of real jobs.",
    image="%%IMG:j_roughin%%", alt="A Flowsmart electrician running new wiring through a wall frame during a renovation")}
<section class="svc-hub"><div class="wrap svc-hub-grid">{cards_html}</div></section>
{cta_band("Not sure which service you need?", "Describe the job in plain words — %%OWNER%% will tell you what it actually requires.")}'''

# ---- about ----
def page_about():
    return f'''{page_hero("About Flowsmart", "The sparky who answers his phone",
    "Flowsmart Electrical is %%OWNER%% — an A Class licensed electrician who has wired everything from weatherboard rewires to a 40-factory estate since 2013.",
    image="%%IMG:j_van%%", alt="Anthony Vella of Flowsmart Electrical beside the Flowsmart van on a commercial job")}
<section class="about-main">
  <div class="wrap about-grid">
    <div class="about-copy rv">
      <h2>The story</h2>
      <p>Anthony Vella started Flowsmart Electrical in 2013 with a simple observation: the trade wasn&rsquo;t short of good electricians, it was short of electricians who behaved like professionals off the tools. Who answered. Who confirmed. Who cleaned up.</p>
      <p>The name comes from the goal — power that just flows, smartly, without you thinking about it. The tagline, <em>for every bright start</em>, came from the first jobs: new builds and young families getting homes wired for the life ahead of them.</p>
      <p>Since then Flowsmart has grown, shrunk and rebuilt — at its peak running nine staff and six vehicles across Melbourne. Today Anthony has deliberately returned to what made the reviews glow in the first place: one accountable tradesman on your job from quote to certificate, backed by systems that mean no call, quote or invoice slips.</p>
      <p>The work spans both worlds. Weekdays might mean a switchboard in Melton in the morning and factory maintenance in Braybrook after lunch; the client list runs from single-room rewires to the Kaisercraft warehouse fitout and school maintenance contracts. That range is the point — commercial discipline on residential jobs, residential care on commercial ones.</p>
      <h2>Licences &amp; cover</h2>
      <ul class="ticks">
        <li><span class="tip" data-tip="Check it on the Energy Safe Victoria register">Registered Electrical Contractor: REC 20672</span></li>
        <li>A Class Electrical Licence A44962</li>
        <li>ACRS Master Cabler A032422 · EWPA 355176 · White Card 22302</li>
        <li>Refrigeration Handling Licence L126432</li>
        <li>$20M public liability insurance · COES with every job</li>
      </ul>
    </div>
    <aside class="about-side">
      <figure class="team-photo rv-clip">
        <img src="%%IMG:kaiser_1%%" alt="Kaisercraft shopfront and signage lighting installed by Flowsmart Electrical" loading="lazy" width="640" height="414">
        <figcaption>The Kaisercraft fitout — one of Anthony&rsquo;s. A photo of the man himself is still owed; he keeps promising to stand still for one.</figcaption>
      </figure>
      <div class="fact-card rv"><b>2013</b><span>on the tools under the Flowsmart name</span></div>
      <div class="fact-card rv"><b>9 &amp; 6</b><span>staff and vehicles at peak — he knows how to run jobs at scale</span></div>
      <div class="fact-card rv"><b>2 hrs</b><span>maximum response time, seven days a week</span></div>
    </aside>
  </div>
</section>
{faq_block([
 ("Is it really just Anthony?", "Day to day, yes — one accountable electrician, with trusted offsiders brought in for big installs. You always know exactly who was in your roof."),
 ("Why should the peak-years history matter to me?", "Because running nine staff and six vehicles teaches you scheduling, compliance and paperwork discipline that most sole traders never build. You get big-company process with one person&rsquo;s accountability."),
 ("Do you subcontract my job out?", "No. If Flowsmart quotes it, Anthony runs it. Extra hands on large jobs work alongside him, never instead of him."),
 ("What&rsquo;s the service area?", "Based at Rowsley, just west of Bacchus Marsh. The working patch is Melbourne&rsquo;s west — Melton to Point Cook, Ballan to Braybrook — with commercial contracts wider by arrangement."),
 ("How do I verify the licences?", "Search the Energy Safe Victoria public register for REC 20672. Every claim on this page is checkable, which is exactly how it should be."),
], "About the business")}
{cta_band("Talk to Anthony directly.", "No call centre, no sales layer — the person who answers is the person who does the work.")}'''

# ---- case studies ----
def page_case_studies():
    return f'''{page_hero("Our Work", "Case studies from Melbourne&rsquo;s west",
    "Real jobs with the photos to prove them — and the reviews customers wrote afterwards.",
    image="%%IMG:kaiser_1%%", alt="The Kaisercraft store lit by the ceiling lighting Flowsmart installed")}
<section class="cs-list">
  <div class="wrap">
    <article class="cs rv">
      <div class="cs-media rv-clip"><img src="%%IMG:kaiser_1%%" alt="Kaisercraft shopfront and signage lighting installed by Flowsmart Electrical" loading="lazy" width="640" height="414"></div>
      <div class="cs-body">
        <p class="eyebrow">Commercial · Warehouse</p>
        <h2>Kaisercraft warehouse fitout</h2>
        <p><b>The job:</b> full electrical fitout of a working distribution warehouse — power distribution, lighting layout and compliance — delivered without stopping the pick-and-pack floor.</p>
        <p><b>The approach:</b> staged circuits so racking aisles were never dark during shifts, with switching zoned so the site only lights the aisles in use.</p>
        <p><b>The result:</b> a compliant, energy-sane warehouse and a client that kept trading through the entire install.</p>
      </div>
    </article>
    <article class="cs cs-flip rv">
      <div class="cs-media rv-clip"><img src="%%IMG:vogue_4%%" alt="Mirror and feature lighting at the Vogue Hair Bar salon" loading="lazy" width="640" height="427"></div>
      <div class="cs-body">
        <p class="eyebrow">Commercial · Salon fitout</p>
        <h2>Vogue Hair Bar</h2>
        <p><b>The job:</b> complete electrical fitout for a new salon — station power, feature lighting that flatters (a salon lives or dies on its mirrors), three-phase for dryers and hot water.</p>
        <p><b>The approach:</b> lighting temperature tested at the chairs with the owner before final fix, and every install run outside fit-out trading deadlines.</p>
        <p><b>The result:</b> opened on schedule. Eight photos of this job live in the <a href="services/commercial-electrical-fitouts.html">commercial gallery</a>.</p>
      </div>
    </article>
    <article class="cs rv">
      <div class="cs-media rv-clip"><img src="%%IMG:j_mains%%" alt="A new main switchboard and metering cabinet on a commercial site" loading="lazy" width="1050" height="1400"></div>
      <div class="cs-body">
        <p class="eyebrow">Residential · Big job, quoted properly</p>
        <h2>The 45-minute quote</h2>
        <p><b>The job:</b> a large multi-part residential upgrade where a rushed quote would have guaranteed variations and arguments later.</p>
        <p><b>The approach:</b> Anthony spent 45 minutes on the walkthrough measuring everything into one fixed written price.</p>
        <p><b>The result:</b> in the customer&rsquo;s words: &ldquo;They came and spent 45 minutes quoting, ensuring that all was covered as it was a big job. The workmanship was excellent. I highly recommend that others use this electrician.&rdquo; — <b>Katrina</b>, verified review.</p>
      </div>
    </article>
  </div>
</section>
{cta_band("Want your job on this page?", "It starts with a free quote and ends with photos we&rsquo;re proud to publish.")}'''

# ---- blog ----
BLOG_POSTS = []  # (slug, title, meta_desc, h1, date, read_mins, teaser, body_html)

def _post(slug, title, desc, h1, date, mins, teaser, body):
    BLOG_POSTS.append(dict(slug=slug, title=title, desc=desc, h1=h1, date=date, mins=mins, teaser=teaser, body=body))

_post("switchboard-upgrade-cost-melbourne",
 "Switchboard Upgrade Cost in Melbourne (2026 Guide) | Flowsmart",
 "What a switchboard upgrade really costs in Melbourne's west in 2026, what moves the price, and the warning signs your old fuse board is due.",
 "What does a switchboard upgrade cost in Melbourne? (2026)",
 "2026-08-10", 6,
 "Real 2026 numbers, what moves the price up or down, and the signs your board is overdue.",
 '''<p>Short answer for Melbourne in 2026: most single-home switchboard upgrades land between <b>$1,500 and $4,000</b>. Where yours falls inside that band comes down to four things — and none of them is a mystery once you know what to look for.</p>
<h2>What moves the price</h2>
<p><b>Circuit count.</b> A two-bedroom unit with eight circuits is a smaller job than a five-bedroom home with ducted air, a pool and a shed. More circuits means more breakers, more safety switches and more testing time.</p>
<p><b>Mains and metering.</b> If your consumer mains are old or undersized — common in Melton and Bacchus Marsh homes built before the 90s — replacing them adds real cost but removes the biggest hidden constraint on everything you add later, including EV chargers.</p>
<p><b>Asbestos panels.</b> Some older boards are mounted on asbestos backing. Safe handling is regulated and priced in — anyone quoting suspiciously low on an old board hasn&rsquo;t looked or isn&rsquo;t telling you.</p>
<p><b>What&rsquo;s behind the board.</b> Occasionally an upgrade uncovers degraded wiring that must be fixed to certify the job. A proper quote includes a look first, which is exactly why <a href="../services/switchboard-upgrades.html">Flowsmart quotes on-site</a> rather than over the phone.</p>
<h2>Signs your board is due</h2>
<p>Ceramic fuses. No safety switches. Breakers that trip weekly. Flickering lights when the kettle or dryer starts. Any warmth or buzzing at the board. A house built before 1990 that&rsquo;s never had the board touched. Two or more of these — book an inspection this month, not this year.</p>
<h2>Why it&rsquo;s the first upgrade, not the last</h2>
<p>Everything else electrical you ever add — induction cooktop, air conditioning, <a href="ev-charger-installation-home-guide.html">EV charger</a>, solar — draws through this one box. Upgrading it first means every later job is smaller, safer and cheaper.</p>
<p>Flowsmart replaces boards across Melton, Caroline Springs, Werribee, Sunshine and Melbourne&rsquo;s west with fixed written quotes and a Certificate of Electrical Safety issued the same day.</p>''')

_post("ev-charger-installation-home-guide",
 "Home EV Charger Installation Guide — Melbourne's West | Flowsmart",
 "Thinking about a home EV charger in Melton, Point Cook or Werribee? Sizing, switchboard capacity, solar setups and what installation involves.",
 "The straight-talk guide to home EV charging in Melbourne's west",
 "2026-07-28", 7,
 "Charger sizing, switchboard capacity, solar smarts — what actually matters before you buy.",
 '''<p>EVs are landing fastest exactly where Flowsmart works — Point Cook, Tarneit, Truganina, Melton. New estates, long commutes, driveways with off-street parking: the western suburbs are built for home charging. Here&rsquo;s what matters before you spend a dollar.</p>
<h2>Start at the switchboard, not the charger</h2>
<p>A 7kW charger is the largest continuous load most homes will ever run — bigger than your oven, longer than your air con. Whether your board can take it depends on your supply capacity and what else runs at night. That assessment comes first; it&rsquo;s free as part of a <a href="../contact.html">Flowsmart quote</a>, and it occasionally saves people from buying a charger their <a href="../services/switchboard-upgrades.html">board can&rsquo;t support</a> yet.</p>
<h2>Charger sizing, honestly</h2>
<p>A standard powerpoint adds roughly 10–15km of range per hour — fine for a plug-in hybrid, painful for a full EV. A 7kW single-phase charger adds 40–50km per hour: empty-to-full overnight for nearly every EV sold in Australia. Three-phase 11–22kW units are quicker again, but for most households they&rsquo;re speed you&rsquo;ll never use — the car sits there all night anyway.</p>
<h2>The solar angle</h2>
<p>If you have panels, a solar-aware charger can throttle itself to match what your roof is exporting, charging the car on power that would otherwise earn you a few cents of feed-in tariff. Over a year that&rsquo;s the difference between charging at roughly free and charging at grid rates.</p>
<h2>What installation involves</h2>
<p>A dedicated circuit from the board to where the car parks, proper RCD protection, a wall-mounted unit fixed and sealed for weather, commissioning under load, and a Certificate of Electrical Safety. Straightforward installs take half a day. The <a href="../services/ev-charger-installation.html">EV charger service page</a> has photos and FAQs.</p>''')

_post("safety-switch-tripping",
 "Why Does My Safety Switch Keep Tripping? | Flowsmart Electrical",
 "A tripping safety switch is doing its job — the question is why. The four usual causes, what you can safely check yourself, and when to call.",
 "Why does my safety switch keep tripping?",
 "2026-07-14", 5,
 "It's protecting you from something. Here's how to work out what — and what to check safely yourself.",
 '''<p>First: a tripping safety switch isn&rsquo;t broken. It&rsquo;s working — cutting power in milliseconds because current is leaking somewhere it shouldn&rsquo;t. The question is what&rsquo;s leaking. In thirteen years of fault-finding across Melbourne&rsquo;s west, it&rsquo;s almost always one of four things.</p>
<h2>1. One faulty appliance</h2>
<p>The most common by far. Kettles, old fridges, cheap phone chargers, anything with a heating element. <b>The safe self-check:</b> unplug everything on the affected circuit, reset the switch, then plug things back one at a time. When it trips again, you&rsquo;ve found your culprit.</p>
<h2>2. Moisture</h2>
<p>Outdoor powerpoints after rain, bathroom fittings, a roof leak dripping onto a junction. If the tripping follows weather, tell your electrician — it shortcuts the diagnosis.</p>
<h2>3. An overloaded or degraded circuit</h2>
<p>Older homes in Melton, Sunshine and Braybrook often run modern appliance loads on circuits sized for 1975. Insulation breaks down, connections loosen, and the leak grows until the switch notices weekly instead of never.</p>
<h2>4. The switch itself</h2>
<p>Rarely, an aged RCD gets over-sensitive. This is a diagnosis of last resort — assume a real fault until testing proves otherwise.</p>
<h2>When to stop DIY-ing</h2>
<p>If the switch won&rsquo;t reset with everything unplugged, trips with no pattern, or any powerpoint is warm, discoloured or buzzing — stop there. That&rsquo;s methodical test-equipment territory, and it&rsquo;s exactly the fault-finding work <a href="../services/residential-electrician.html">Flowsmart does daily</a>. If your board has no safety switches at all, that&rsquo;s the more urgent conversation: <a href="switchboard-upgrade-cost-melbourne.html">start here</a>.</p>''')

_post("rental-electrical-safety-checks-victoria",
 "Rental Electrical Safety Checks in Victoria | Flowsmart",
 "Victorian rentals need an electrical safety check every two years. What the check covers, what it costs landlords in Melbourne's west, and the paperwork.",
 "Rental electrical safety checks in Victoria: what landlords must do",
 "2026-06-30", 6,
 "Every two years, by a licensed electrician, with records kept. What the check actually covers.",
 '''<p>If you own a rental in Victoria, an electrical safety check by a licensed electrician every two years isn&rsquo;t a nice-to-have — it&rsquo;s a compliance obligation under the state&rsquo;s rental minimum standards, and agents increasingly won&rsquo;t manage properties without the paperwork current.</p>
<h2>What the check covers</h2>
<p>A proper check works through the installation, not just the smoke alarms: the switchboard and its protection, safety switch operation (trip-tested, not just looked at), earthing, powerpoints and light fittings, visible wiring condition, and any obvious DIY sins left by previous owners or tenants.</p>
<h2>What you get</h2>
<p>A written record of the check — who did it, licence number, date, what was tested, what passed and anything that needs work. Keep it: you must be able to produce evidence of the most recent check, and it&rsquo;s your first exhibit if anything is ever disputed.</p>
<h2>The traps landlords hit</h2>
<p><b>The two-year clock runs from the last check, not the last tenancy.</b> Changing tenants doesn&rsquo;t reset anything. <b>Old boards fail checks.</b> If your rental still runs ceramic fuses without RCD protection, budget for a <a href="../services/switchboard-upgrades.html">switchboard upgrade</a> rather than paying for a failed check first. <b>Bundling saves money.</b> If you own several properties around Melton, Werribee or Tarneit, batching checks into one run costs less than four separate call-outs.</p>
<h2>What it costs</h2>
<p>For a standard home in Melbourne&rsquo;s west, a compliant check is a modest fixed fee — <a href="../contact.html">ask for the current price</a> — and Flowsmart schedules directly with tenants, provides the compliance record to you or your agent, and diary-flags the next due date so it never lapses.</p>''')

_post("how-to-choose-an-electrician-melbourne-west",
 "How to Choose an Electrician in Melbourne's West | Flowsmart",
 "Five checks that separate a professional electrician from an expensive lesson — licence lookups, quote red flags and the questions worth asking.",
 "How to choose an electrician in Melbourne's west (without getting burned)",
 "2026-06-12", 6,
 "Five checks before anyone touches your board — including the licence lookup that takes 60 seconds.",
 '''<p>Every suburb Facebook group has the thread: &ldquo;anyone know a good sparky?&rdquo; — followed by forty tags and no way to tell them apart. Here are the five checks that actually separate professionals, from someone who&rsquo;s spent thirteen years being compared to the cheapest quote.</p>
<h2>1. Look up the licence — really</h2>
<p>Victoria runs a public register through Energy Safe Victoria. Search the business (Flowsmart is REC 20672) and the individual&rsquo;s licence. Sixty seconds. Anyone cagey about their REC number has answered your question already.</p>
<h2>2. Written quote or no deal</h2>
<p>&ldquo;Should be around eight hundred&rdquo; is not a quote — it&rsquo;s an opening bid you&rsquo;ll renegotiate on the invoice. A professional puts the scope and the number in writing. On bigger jobs, be suspicious of anyone who quotes <em>fast</em>: one Flowsmart customer&rsquo;s review specifically praised a 45-minute quoting walkthrough, because that&rsquo;s what a real fixed price requires.</p>
<h2>3. Ask what certificate you&rsquo;ll get</h2>
<p>Notifiable electrical work in Victoria comes with a Certificate of Electrical Safety. The right answer to &ldquo;will I get a COES?&rdquo; is an unhesitating yes. It protects your insurance and your resale — and its absence protects the person who cut the corner.</p>
<h2>4. Insurance, in numbers</h2>
<p>Public liability should be stated without squirming — $5M is the floor for a serious operator, and anyone taking on commercial work should be carrying $20M. If they&rsquo;re on your roof or in your ceiling, this is not a detail.</p>
<h2>5. Watch the response, not the reviews</h2>
<p>Reviews matter — read <a href="../case-studies.html">ours</a> — but the strongest predictor of how your job will go is how the first 48 hours feel. Did they answer or call back fast? Confirm the visit? Show up when they said? An electrician who is sloppy while trying to win your work will not get sharper after you&rsquo;ve paid a deposit. (Flowsmart&rsquo;s standard: %%PROMISE%%)</p>''')

def page_blog_hub():
    cards = ""
    for p in BLOG_POSTS:
        cards += f'''<a class="post-card rv" href="blog/{p['slug']}.html">
  <p class="post-meta">{p['date']} · {p['mins']} min read</p>
  <h2>{p['h1']}</h2>
  <p>{p['teaser']}</p>
  <span class="text-link">Read the guide<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg></span>
</a>'''
    return f'''{page_hero("The Flowsmart blog", "Straight answers about home &amp; commercial electrical",
    "No filler, no scare tactics — the guides %%OWNER%% wishes every customer read before calling any electrician, including him.",
    image="%%IMG:j_kitchen_led%%", alt="Kitchen with LED strip lighting under the cabinets, wired by Flowsmart")}
<section class="post-list"><div class="wrap post-grid">{cards}</div></section>
{cta_band()}'''

def blog_post_body(p):
    return f'''<article class="post">
  <header class="post-header">
    <div class="wrap-narrow">
      <p class="post-meta">{p['date']} · {p['mins']} min read · By %%OWNER%% Vella, {('REC 20672')}</p>
      <h1>{p['h1']}</h1>
    </div>
  </header>
  <div class="wrap-narrow post-body">{p['body']}</div>
  <div class="wrap-narrow post-cta">
    <div class="post-cta-card">
      <h2>Got this exact problem?</h2>
      <p>%%PROMISE%% Free quotes across Melbourne&rsquo;s west.</p>
      <a class="btn btn-volt" href="../contact.html#quote">Get a Free Quote</a>
      <a class="hero-call" href="tel:%%TEL%%">%%PHONE%%</a>
    </div>
  </div>
</article>'''

# ---- contact ----
def page_contact():
    # 11 Nov 2026 (Pav): the form is the first thing on the page (it replaces the hero
    # photo and "Call" button). Mobile order: headline, form, then the trust points.
    return f'''<section class="page-hero ph-dark ph-form-hero">
  <div class="ph-bg" aria-hidden="true"><span class="ph-mesh"></span><span class="ph-grain"></span><span class="hero-grid"></span></div>
  <div class="wrap ph-inner">
    <div class="ph-copy">
      %%BREADCRUMBS%%
      <p class="eyebrow eyebrow-light">Contact · Free quotes</p>
      <h1>Tell %%OWNER%% what needs doing</h1>
    </div>
    <div class="ph-formcard" id="quote">
      %%QUOTE_FORM%%
    </div>
    <div class="ph-more">
      <p class="lede">Form, phone or email — whichever suits. Either way: %%PROMISE%%</p>
      <ul class="ph-trust" aria-label="Why Flowsmart">
        <li><span class="stars" aria-hidden="true">★★★★★</span> 20+ reviews</li>
        <li>REC 20672</li>
        <li>$20M insured</li>
        <li>2-hr response</li>
      </ul>
      <a class="hero-call ph-more-call" href="tel:%%TEL%%">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.7 15.7 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.7.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.7.1.3 0 .7-.2 1l-2.2 2.1Z"/></svg>
        <span>Rather talk? Call <b>%%PHONE%%</b></span>
      </a>
    </div>
  </div>
</section>
<section class="contact-main">
  <div class="wrap contact-side-grid">
      <div class="side-card rv">
        <h3>Direct lines</h3>
        <p class="big-tel"><a href="tel:%%TEL%%">%%PHONE%%</a></p>
        <p><a href="mailto:%%EMAIL%%">%%EMAIL%%</a></p>
        <p class="side-hours"><b>Hours:</b> %%HOURS%%</p>
        <p><b>Payment:</b> tap-to-pay card on site, bank transfer or invoice.</p>
      </div>
      <div class="side-card rv">
        <h3>Based at Rowsley, working everywhere west</h3>
        <p>32 Adriana Ct, Rowsley VIC 3340 — five minutes from Bacchus Marsh, thirty from the West Gate.</p>
        <p><a class="text-link" href="https://www.google.com/maps/dir/?api=1&amp;destination=32+Adriana+Ct+Rowsley+VIC+3340" target="_blank" rel="noopener">Get directions<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg></a></p>
      </div>
  </div>
  <div class="wrap map-wrap rv">
    <iframe title="Map showing the Flowsmart Electrical service base at Rowsley, Victoria" src="https://maps.google.com/maps?q=32%20Adriana%20Ct%2C%20Rowsley%20VIC%203340&z=11&output=embed" loading="lazy" allowfullscreen referrerpolicy="no-referrer-when-downgrade"></iframe>
  </div>
</section>
{faq_block([
 ("What happens after I submit the form?", "It lands directly with %%OWNER%% — not a call centre. You&rsquo;ll hear back within two business hours with either a price or the two or three questions needed to give you one."),
 ("Can I just text a photo of the problem?", "Absolutely — a photo of the board or the fault often answers half the quoting questions. Text it to %%PHONE%% with your suburb."),
 ("Do you quote over the phone?", "Small, well-defined jobs, yes. Anything structural — switchboards, rewires, fitouts — gets an on-site look so the written price actually holds."),
 ("How far will you travel?", "The core patch is Melbourne&rsquo;s west: Bacchus Marsh, Maddingley, Darley, Rowsley, Ballan, Melton, Cobblebank, Caroline Springs, Sunshine, Werribee, Point Cook and Tarneit. Further afield for commercial contracts, so ask. <a href='areas.html'>See every service area</a>."),
 ("Is the quote really free?", "Yes, including on-site quotes for larger jobs. You&rsquo;re paying for electrical work, not for finding out what it costs."),
])}'''

# ---- thank you ----
def page_thank_you():
    return '''<section class="ty">
  <div class="wrap-narrow ty-inner">
    <svg class="ty-tick" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg>
    <h1>Got it. %%OWNER%% is on it.</h1>
    <p class="lede">Your request just landed. Expect a call or reply <b>within two business hours</b> (%%HOURS%%).</p>
    <div class="ty-next">
      <h2>While you wait</h2>
      <ul>
        <li>Snap a photo of the switchboard or the problem area — it speeds up quoting enormously. Text it to <a href="tel:%%TEL%%">%%PHONE%%</a>.</li>
        <li>Urgent? Don&rsquo;t wait for the callback — <a href="tel:%%TEL%%">call now</a>.</li>
        <li>Curious what your job might involve? The <a href="blog.html">guides</a> cover switchboards, EV chargers and safety switches in plain English.</li>
      </ul>
    </div>
    <a class="btn btn-volt" href="index.html">Back to the site</a>
  </div>
</section>'''

# ---- 404 ----
def page_404():
    return '''<section class="e404">
  <div class="wrap-narrow e404-inner">
    <p class="e404-code" aria-hidden="true">4<svg viewBox="0 0 24 24"><path d="M13.4 1.5 4.2 13.7h5.3L9 22.5l9.8-13h-5.6l.2-8z"/></svg>4</p>
    <h1>This circuit&rsquo;s dead.</h1>
    <p class="lede">The page you&rsquo;re after has been moved, renamed or never wired in. Everything that matters is one click away:</p>
    <div class="chips">
      <a class="chip" href="index.html">Home</a>
      <a class="chip" href="services/residential-electrician.html">Residential</a>
      <a class="chip" href="services/switchboard-upgrades.html">Switchboards</a>
      <a class="chip" href="services/ev-charger-installation.html">EV chargers</a>
      <a class="chip" href="services/commercial-electrical-fitouts.html">Commercial</a>
      <a class="chip" href="case-studies.html">Our work</a>
      <a class="chip" href="blog.html">Blog</a>
      <a class="chip" href="contact.html">Contact</a>
    </div>
    <p>Or skip the clicking: <a href="tel:%%TEL%%">%%PHONE%%</a></p>
  </div>
</section>'''

# ---- privacy ----
def page_privacy():
    return '''<section class="legal"><div class="wrap-narrow">
<h1>Privacy Policy</h1>
<p class="post-meta">Flowsmart Electrical Pty Ltd · Last updated August 2026</p>
<p>Flowsmart Electrical collects only the personal information needed to quote, schedule and complete electrical work, and to stay in contact about it. In practice that means your name, phone number, email address, property address and a description of the job.</p>
<h2>What we collect and why</h2>
<p><b>Quote form and contact details.</b> When you submit the quote form, your details go into our customer management system (GoHighLevel) so your inquiry is tracked and answered rather than lost in a phone. They are used to contact you about your job — not for unrelated marketing lists, and never sold.</p>
<p><b>Job records.</b> We keep records of work performed, quotes, invoices and Certificates of Electrical Safety. Some of this we are required to retain for compliance purposes.</p>
<p><b>Website analytics.</b> With your consent (the cookie banner), the site uses Google Analytics 4 to understand which pages help people. Analytics data is aggregated; we don&rsquo;t use it to identify you. Decline the banner and no analytics cookie is set.</p>
<h2>How it&rsquo;s stored</h2>
<p>Customer records live in access-controlled systems (GoHighLevel CRM, accounting software). We take reasonable steps to protect information from misuse, loss and unauthorised access. Some providers store data outside Australia; we choose reputable providers with equivalent protections.</p>
<h2>Your rights</h2>
<p>Under the Australian Privacy Principles you can ask what personal information we hold about you, ask for it to be corrected, or ask for it to be deleted where the law doesn&rsquo;t require us to keep it. Email <a href="mailto:%%EMAIL%%">%%EMAIL%%</a> and we&rsquo;ll respond within 30 days.</p>
<h2>Contact</h2>
<p>Privacy questions or complaints: <a href="mailto:%%EMAIL%%">%%EMAIL%%</a> or %%PHONE%%. If you&rsquo;re not satisfied with our response, you can contact the Office of the Australian Information Commissioner (oaic.gov.au).</p>
</div></section>'''

# ---- terms ----
def page_terms():
    return '''<section class="legal"><div class="wrap-narrow">
<h1>Terms of Service</h1>
<p class="post-meta">Flowsmart Electrical Pty Ltd · Last updated August 2026</p>
<h2>Quotes</h2>
<p>Written quotes are fixed for the scope described and valid for 30 days. If something unforeseeable emerges once work begins (for example concealed wiring damage), any variation is put to you in writing, with a price, before the additional work proceeds. No verbal variations, in either direction.</p>
<h2>Doing the work</h2>
<p>All work is performed by or under the direct supervision of a licensed A Class electrician, in accordance with AS/NZS 3000 (the Wiring Rules). Notifiable work is certified with a Certificate of Electrical Safety supplied to you on completion. Flowsmart holds $20M public liability insurance; documentation is available on request.</p>
<h2>Payment</h2>
<p>Standard residential work is payable on completion — tap-to-pay card on site, bank transfer or invoice with 7-day terms. Commercial and contract work is invoiced per the agreed schedule. Materials for large jobs may require a deposit, stated on the quote.</p>
<h2>Workmanship guarantee</h2>
<p>If our workmanship is not right, we return and make it right at no charge. This guarantee covers workmanship for 12 months from completion and sits alongside — never instead of — your rights under the Australian Consumer Law, including consumer guarantees that cannot be excluded.</p>
<h2>Access &amp; safety</h2>
<p>You agree to provide safe access to the work area. Anthony may pause work if a site condition is unsafe (live hazards, asbestos disturbance, unrestrained dogs with opinions) until it&rsquo;s resolved together.</p>
<h2>Cancellations</h2>
<p>Life happens — reschedule with a day&rsquo;s notice at no cost. Repeated same-day cancellations may incur a call-out fee, which we&rsquo;ll tell you about before rebooking, not after.</p>
<h2>Questions</h2>
<p><a href="mailto:%%EMAIL%%">%%EMAIL%%</a> · %%PHONE%%</p>
</div></section>'''

# ================================================================ areas =====

AREA_DATA = [
    dict(img="%%IMG:j_kitchen_pendant%%", img_alt="Kitchen with a linear pendant light and LED downlights installed by Flowsmart", slug="electrician-melton", name="Melton",
        suburbs=['Melton', 'Melton South', 'Melton West', 'Kurunjang', 'Brookfield', 'Harkness', 'Weir Views', 'Thornhill Park', 'Cobblebank', 'Strathtulloh', 'Rockbank', 'Aintree', 'Toolern Vale', 'Exford', 'Eynesbury'],
        title="Electrician Melton – Local, Licensed &amp; Fast | Flowsmart",
        desc="Licensed electrician in Melton, Melton South, Kurunjang, Thornhill Park and Cobblebank. Switchboards, safety switches, EV chargers. Free quotes — call 0468 057 479.",
        h1="Electrician in Melton who answers the first time",
        lede="From 1970s brick veneers in Melton South to brand-new builds in Thornhill Park and Weir Views — Flowsmart has wired, fixed and certified homes across Melton for over a decade.",
        body='''<p>Melton is really two electrical jobs wearing one postcode. The established streets — Melton South, Kurunjang, parts of Melton West — carry housing stock from the 70s and 80s, which means original switchboards with ceramic fuses, circuits sized for one TV and a kettle, and safety switches that simply don&rsquo;t exist. It&rsquo;s the single suburb where Flowsmart replaces the most boards, and the <a href="../blog/switchboard-upgrade-cost-melbourne.html">upgrade cost guide</a> was written largely off Melton jobs.</p>
<p>Then there&rsquo;s the growth corridor: Thornhill Park, Weir Views, Harkness, Cobblebank. New homes, but builders wire to minimum spec — so the common calls are extra powerpoints where the plan put none, EV charger circuits the garage was never provisioned for, and shed power for the block that finally got its shed.</p>
<p>East toward Rockbank, the newest estates have <a href="electrician-cobblebank-thornhill-park.html">their own page for Cobblebank and Thornhill Park</a>.</p>
<p>Anthony has held a school maintenance contract in Melton for years, so the van is in the suburb most weeks — which is what makes the <a href="../contact.html">two-hour response promise</a> easy to keep here.</p>''',
        faqs=[
            ("Do you charge extra to come to Melton?", "No. Melton is core patch — Anthony is based fifteen minutes away at Rowsley and is in the suburb most weeks on contract work. Standard rates, free quotes."),
            ("My Melton South house still has ceramic fuses. Urgent?", "Treat it as this-month, not someday. No ceramic fuse board has safety switches, and that generation of Melton wiring is now 40+ years old. An inspection is quick and the quote is free."),
            ("Can you add circuits to a new build in Thornhill Park or Weir Views?", "Yes — extra powerpoints, garage and shed circuits, and EV charger provisioning are the most common new-estate jobs. Builder-spec boards usually have room; Anthony confirms before quoting."),
            ("Do you service Melton businesses?", "Yes — shops, offices and schools. Flowsmart has run scheduled school maintenance in Melton for years and takes on commercial maintenance contracts across the suburb."),
            ("Which nearby areas do you also cover?", "Everything around Melton: Bacchus Marsh, Caroline Springs, Rockbank, Cobblebank, Harkness, Kurunjang, Toolern Vale and out to Ballan."),
        ]),
    dict(img="%%IMG:j_van%%", img_alt="Anthony from Flowsmart Electrical beside the Flowsmart van on a commercial job", slug="electrician-bacchus-marsh", name="Bacchus Marsh",
        suburbs=['Bacchus Marsh', 'Darley', 'Maddingley', 'Hopetoun Park', 'Rowsley', 'Merrimu', 'Parwan', 'Long Forest', 'Coimadai', 'Pentland Hills', 'Ballan', 'Myrniong', 'Gordon', 'Balliang'],
        title="Electrician Bacchus Marsh – 5 Mins Away | Flowsmart",
        desc="Bacchus Marsh electrician five minutes away at Rowsley. Rewires, switchboards, shed and acreage power, EV chargers. Same-day urgent faults. Call 0468 057 479.",
        h1="Bacchus Marsh electrician, five minutes up the road",
        lede="Flowsmart is based at Rowsley, five minutes up the road — which makes Anthony about the closest licensed sparky Bacchus Marsh has.",
        body='''<p>Bacchus Marsh electrical work has a character of its own. The town centre and Darley carry genuinely old housing — weatherboards and period brick where a &ldquo;quick powerpoint&rdquo; can reveal cloth-insulated wiring that should have retired decades ago. Anthony quotes these jobs on-site, honestly: sometimes it&rsquo;s a simple add, sometimes the right answer is staged rewiring, and you&rsquo;ll know which before any work starts.</p>
<p>Out past the town grid it turns semi-rural — acreage on Gisborne Road, hobby farms toward Balliang, properties running pumps, sheds and machinery. That&rsquo;s three-phase territory: shed sub-boards, long underground runs, and power that has to survive a working property, not just a lounge room.</p>
<p>South of the river, <a href="electrician-maddingley.html">Maddingley</a> and the Stonehill estate are newer and mostly about add-ons, while <a href="electrician-darley.html">Darley</a>, north of the freeway, mixes 1970s homes with brand-new estates. Each has its own page.</p>
<p>Being five minutes away matters most when something actually breaks. If half the house drops out on a Sunday morning, you&rsquo;re not waiting for someone to cross the West Gate — <a href="tel:%%TEL%%">call</a>, and it&rsquo;s a short drive.</p>''',
        faqs=[
            ("How fast can you get to Bacchus Marsh?", "Fastest of anywhere — the Flowsmart base at Rowsley is about five minutes from the town centre. Same-day is normal for urgent faults."),
            ("Can you rewire an older Bacchus Marsh weatherboard?", "Yes, and it's a specialty by necessity — the town is full of them. Rewires are quoted room-by-room in writing, and can be staged so you're never living in a worksite."),
            ("Do you do shed and acreage power?", "All the time: three-phase supply, sub-boards, underground runs to sheds and pumps, and proper protection for machinery circuits."),
            ("Do you cover Darley, Maddingley and Hopetoun Park?", "Yes — all of greater Bacchus Marsh, plus Ballan, Gordon, Myrniong and the properties between."),
            ("Will I get a certificate for the work?", "Every notifiable job is closed out with a Certificate of Electrical Safety — it matters for insurance on older homes especially."),
        ]),
    dict(img="%%IMG:j_kitchen_led%%", img_alt="Kitchen with LED strip lighting under the cabinets and a gas cooktop, wired by Flowsmart", slug="electrician-caroline-springs", name="Caroline Springs",
        suburbs=['Caroline Springs', 'Burnside', 'Burnside Heights', 'Taylors Hill', 'Hillside', 'Deer Park', 'Ravenhall', 'Plumpton', 'Fraser Rise'],
        title="Electrician Caroline Springs – Local &amp; Licensed | Flowsmart",
        desc="Electrician for Caroline Springs, Burnside and Taylors Hill. EV chargers, extra circuits, fans and lighting for 2000s family homes. Free written quotes.",
        h1="Your electrician in Caroline Springs",
        lede="Caroline Springs homes are young enough to be safe and old enough to be outgrown. Most of what Flowsmart does here is making 2000s houses keep up with 2026 families.",
        body='''<p>The estates of Caroline Springs, Burnside and Taylors Hill mostly went up between the late 90s and 2010s. The wiring is sound and the boards have safety switches — so unlike Melton South or Sunshine, this isn&rsquo;t rescue work. It&rsquo;s capacity work.</p>
<p>A house built in 2004 was wired for one fridge, one TV and a desktop computer. The same house now runs two fridges, ducted refrigerated cooling, a home office in the fourth bedroom, and — increasingly — an EV in the garage. The common Flowsmart jobs here follow exactly that curve: dedicated appliance circuits, powerpoints where life actually happens, ceiling fans and lighting upgrades as the builder-basic fittings date, and <a href="../services/ev-charger-installation.html">EV charger installs</a>, where Caroline Springs is one of the busiest suburbs on the run sheet.</p>
<p>Load calculations matter in these homes — the board has spare ways, but the mains have a budget. Anthony checks capacity before quoting anything big, so the aircon, the oven and the car charger never end up fighting.</p>''',
        faqs=[
            ("Can my Caroline Springs house handle an EV charger?", "Usually yes, sometimes with a small board tidy-up. Anthony runs the capacity numbers as part of the free quote — you'll know before you buy the charger."),
            ("Why do my lights dim when the aircon starts?", "Classic capacity symptom in 2000s estates — big motor loads sharing circuits that were fine twenty years ago. Sometimes it's a cheap fix at the board; a proper look tells you which."),
            ("Do you replace builder-grade downlights?", "Constantly. Swapping dated halogen or first-gen LED fittings for modern LEDs cuts running costs and lifts the whole room. Quoted per-house, not per-fitting, so it stays sane."),
            ("Do you cover Burnside and Taylors Hill?", "Yes — Caroline Springs, Burnside, Burnside Heights, Taylors Hill, Ravenhall and Deer Park are all standard patch."),
            ("How quickly do you respond here?", "The standard promise applies: answered or called back within two business hours, seven days. Caroline Springs is twenty minutes from base."),
        ]),
    dict(img="%%IMG:j_team%%", img_alt="Two Flowsmart electricians in front of a newly installed switchboard", slug="electrician-werribee", name="Werribee",
        suburbs=['Werribee', 'Werribee South', 'Hoppers Crossing', 'Wyndham Vale', 'Manor Lakes', 'Tarneit', 'Truganina', 'Williams Landing'],
        title="Electrician Werribee – Local &amp; Licensed | Flowsmart",
        desc="Werribee and Wyndham electrician: rental safety checks, switchboards, fault-finding and commercial work from Hoppers Crossing to Werribee South.",
        h1="Your electrician in Werribee",
        lede="Half of Werribee&rsquo;s electrical work is keeping older homes safe; the other half is keeping Wyndham&rsquo;s rentals compliant. Flowsmart does both, in writing.",
        body='''<p>Werribee proper has real age in its housing — post-war streets near the station where boards, wiring and powerpoints are past their design life, alongside waves of newer estates from Wyndham Vale to Manor Lakes. The mix means Flowsmart&rsquo;s Werribee week runs from full switchboard rescues to warranty-fresh homes that just need the powerpoints the builder skipped.</p>
<p>What makes Werribee distinct is the rental market. Wyndham has one of the biggest rental pools in the state, and Victoria&rsquo;s rules require an electrical safety check every two years on every tenancy. Flowsmart runs these as a production line for local landlords and agents: scheduled directly with tenants, documented for the file, next-due date tracked so it never lapses. The <a href="../blog/rental-electrical-safety-checks-victoria.html">landlord guide</a> covers what the check involves.</p>
<p>There&rsquo;s commercial here too — shops along Watton Street, industrial toward Laverton North, and the market-garden properties of Werribee South with their pumps and coolrooms.</p>''',
        faqs=[
            ("Do you do rental electrical safety checks in Werribee?", "Yes — it's one of the biggest parts of the Werribee run. Fixed price, scheduled with the tenant, compliance record to you or your agent, and a diary flag for the next one."),
            ("Can you handle multiple rental properties at once?", "Yes, and batching saves you money — several Wyndham properties checked in one run costs less than separate call-outs. Agents welcome."),
            ("My older Werribee home trips constantly. Can you find why?", "That's methodical fault-finding, not guesswork — and post-war Werribee wiring is familiar territory. See how Anthony approaches it in the safety switch guide, or just book the inspection."),
            ("Do you cover Hoppers Crossing, Tarneit and Manor Lakes?", "All of Wyndham: Hoppers Crossing, Tarneit, Truganina, Wyndham Vale, Manor Lakes, Werribee South and Point Cook."),
            ("Do you do commercial work in Werribee?", "Yes — shopfronts, offices, and rural-commercial properties in Werribee South. Maintenance contracts available."),
        ]),
    dict(img="%%IMG:j_roughin%%", img_alt="A Flowsmart electrician running new wiring through a wall frame during a renovation", slug="electrician-point-cook", name="Point Cook",
        suburbs=['Point Cook', 'Williams Landing', 'Altona Meadows', 'Seabrook', 'Laverton', 'Sanctuary Lakes'],
        title="Electrician Point Cook – EV Chargers &amp; More | Flowsmart",
        desc="Point Cook electrician for EV chargers, solar-aware wiring, smart home circuits and new-estate electrical. Free quotes, two-hour response.",
        h1="Your electrician in Point Cook",
        lede="Point Cook is the newest patch Flowsmart covers — and the one moving fastest toward EVs, solar and smart homes. The wiring should keep up with the postcode.",
        body='''<p>Almost everything in Point Cook was built this century, so the suburb skips the rescue work older suburbs need. What it has instead is the highest density of forward-looking jobs on the Flowsmart run sheet: this is EV-charger and solar country.</p>
<p>Point Cook garages are filling with EVs faster than anywhere else in the west, and the houses — sold as complete — were rarely provisioned for a 7kW continuous load. A proper <a href="../services/ev-charger-installation.html">home charger install</a> here means a capacity check, a dedicated circuit, and increasingly a solar-aware setup, because half the streets already have panels on the roof. Charging the car on exported sunlight instead of a few cents of feed-in tariff is the quiet win most owners don&rsquo;t know they&rsquo;re missing.</p>
<p>The rest of the Point Cook week: extra circuits for home offices, outdoor and alfresco power, smart switching, and the powerpoint audit every family does five years after moving into a builder-spec home. Sanctuary Lakes, Seabrook, Altona Meadows and Williams Landing are all the same run.</p>''',
        faqs=[
            ("Can you make my EV charger work with my solar?", "Yes — several chargers can throttle to match your export so the car charges on sunlight. If you have panels, mention it in the quote form; it changes the recommended unit."),
            ("Is my Point Cook home's board ready for an EV charger?", "Usually close to ready — the stock is modern. The free quote includes the capacity check, and any tidy-up needed is priced in writing before you commit."),
            ("Do you install outdoor and alfresco power?", "All the time — weatherproof powerpoints, festoon and garden lighting, spa and heat-pump circuits, all properly RCD-protected."),
            ("Do you cover Sanctuary Lakes and Williams Landing?", "Yes — Point Cook, Sanctuary Lakes, Seabrook, Altona Meadows, Williams Landing and across to Tarneit and Truganina."),
            ("What does a smart home rough-in involve?", "Mostly good planning: neutral-at-switch wiring, hub locations, and circuits that isolate cleanly. Cheapest done early — talk to Anthony before the renovation plaster goes up."),
        ]),
    dict(img="%%IMG:j_mains%%", img_alt="A new main switchboard and metering cabinet installed on a commercial site", slug="electrician-sunshine-braybrook", name="Sunshine & Braybrook",
        suburbs=['Sunshine', 'Sunshine North', 'Sunshine West', 'Albion', 'Ardeer', 'Braybrook', 'Maidstone', 'Tottenham'],
        title="Electrician Sunshine &amp; Braybrook – Local | Flowsmart",
        desc="Sunshine and Braybrook electrician: pre-war rewires, switchboard upgrades and factory maintenance — including a 40-factory Braybrook estate.",
        h1="Your electrician in Sunshine &amp; Braybrook",
        lede="The oldest homes on Flowsmart&rsquo;s run and its biggest industrial contract share these two postcodes. Sunshine work is where the full toolkit comes out.",
        body='''<p>Sunshine, Albion and Braybrook hold some of the oldest housing stock in the west — Californian bungalows and post-war homes where the wiring can predate the safety switch by half a century. Renovations here routinely uncover cloth-insulated cable, DIY horrors from previous decades, and boards mounted on asbestos panels that need licensed handling. Flowsmart quotes these honestly after looking, never over the phone, because in Sunshine the difference between a powerpoint and a rewire is one wall cavity.</p>
<p>The other half of the story is industrial. Braybrook and Sunshine West are working suburbs in the literal sense, and Flowsmart maintains commercial sites here — including ongoing electrical maintenance across a 40-factory industrial estate in Braybrook. Three-phase supply, machine circuits, high-bay lighting, test and tag, RCD trip-testing: the compliance rhythm that keeps factories trading and audits boring.</p>
<p>If you&rsquo;re buying or renovating in these suburbs, an electrical inspection before you commit is the cheapest insurance available — <a href="../contact.html">book one</a>.</p>''',
        faqs=[
            ("My Sunshine house is pre-war. What should I expect?", "An honest look first. Some period homes have been properly rewired already; others are original behind the plaster. Anthony inspects, tells you which you own, and quotes any work in writing — staged if that suits your budget."),
            ("Do you handle asbestos switchboard panels?", "Old boards on asbestos backing are common here and are handled to regulation — priced in the quote, never a surprise on the day."),
            ("What commercial work do you do in Braybrook?", "Factory and warehouse maintenance is the core — Flowsmart maintains a 40-factory Braybrook estate. Three-phase, machinery circuits, lighting, test and tag, and scheduled compliance."),
            ("Can you do a pre-purchase electrical inspection?", "Yes — a documented once-over of the board, wiring and powerpoints before you buy. In this housing stock it regularly pays for itself in the price negotiation."),
            ("Do you cover Albion, Ardeer and Sunshine West?", "Yes — Sunshine, Sunshine North and West, Albion, Ardeer, Braybrook, Maidstone and Tottenham."),
        ]),
]

# 7 Dec 2026: local pages for the suburbs closest to the Rowsley base. Copy is
# about the area's housing and the work it needs, never invented jobs or reviews.
AREA_DATA += [
    dict(img="%%IMG:j_van%%", img_alt="Anthony from Flowsmart Electrical beside the Flowsmart van, which is based in Rowsley", slug="electrician-rowsley", name="Rowsley",
        suburbs=['Rowsley', 'Parwan', 'Glenmore', 'Balliang', 'Balliang East', 'Ingliston', 'Maddingley', 'Hopetoun Park', 'Bacchus Marsh', 'Myrniong'],
        title="Electrician Rowsley – Based Locally, Licensed | Flowsmart",
        desc="Flowsmart Electrical is based in Rowsley. Licensed electrician for Rowsley, Parwan, Glenmore and Balliang: shed and pump power, switchboards. Call 0468 057 479.",
        h1="Electrician in Rowsley, from just down the road",
        lede="Flowsmart Electrical is based in Rowsley. For properties in Rowsley, Parwan and Glenmore the van is minutes away, not an hour down the freeway.",
        body='''<p>Rowsley is rural. It sits about six kilometres south-west of Bacchus Marsh along the Parwan Creek valley, and most properties are acreage or lifestyle blocks rather than suburban lots. That shapes the electrical work: long cable runs to sheds and outbuildings, pumps for tanks and bores, sub-boards, and supply that has to handle machinery as well as a household.</p>
<p>The most common mistake on rural runs is cable sized for the load but not the distance. Over a long underground run the voltage drops, motors struggle and breakers trip for no obvious reason. Anthony sizes every run for both, so the pump at the far end gets the same power as the kitchen.</p>
<p>Older farmhouses in the area can still have original wiring and switchboards with no safety switches, and acreage owners often want a <b>generator inlet</b> so the essentials keep running in a blackout. It has to be installed with a proper changeover switch so it can never feed power back into the network. Both are routine jobs, quoted in writing first.</p>''',
        drive="Home base", common=["Shed and outbuilding power", "Bore and tank pump circuits", "Generator inlets", "Switchboard upgrades", "EV chargers"],
        nearby=["electrician-maddingley", "electrician-bacchus-marsh", "electrician-darley", "electrician-ballan"],
        blurb="The Flowsmart base. Acreage, sheds, pumps and generator inlets, minutes from the van.",
        card="Parwan, Glenmore, Balliang",
        faqs=[
            ("Are you really based in Rowsley?", "Yes. The Flowsmart Electrical base is in Rowsley, which makes Rowsley, Parwan, Glenmore and Balliang the closest jobs on the run. Quotes are free and standard rates apply."),
            ("Can you run power to a shed or a bore pump?", "Yes. Underground runs to sheds, workshops, tanks and bore pumps are everyday work here. The cable is sized for the distance as well as the load, and each outbuilding gets its own protected sub-board where it makes sense."),
            ("Can you install a generator inlet for blackouts?", "Yes. A generator inlet lets you plug a portable generator into the house and run the circuits you choose. It is installed with a changeover switch so it can never back-feed the network, and it is certified like any other job."),
            ("Do you do three-phase power on rural properties?", "Yes: three-phase sub-boards, machinery circuits and supply upgrades. Where the supply itself needs upgrading, Anthony arranges the paperwork with the network distributor as part of the job."),
            ("Which areas near Rowsley do you cover?", "All of them: Parwan, Glenmore, Balliang, Ingliston, Maddingley, Bacchus Marsh, Hopetoun Park and Myrniong, plus everything out to Melton and Ballan."),
        ]),
    dict(img="%%IMG:j_kitchen_led%%", img_alt="Kitchen with LED strip lighting under the cabinets, wired by Flowsmart Electrical", slug="electrician-maddingley", name="Maddingley",
        suburbs=['Maddingley', 'Stonehill estate', 'Bacchus Marsh', 'Darley', 'Hopetoun Park', 'Parwan', 'Rowsley', 'Pentland Hills'],
        title="Electrician Maddingley – Fast, Local &amp; Licensed | Flowsmart",
        desc="Electrician for Maddingley, Stonehill and south Bacchus Marsh, five minutes from our Rowsley base. Switchboards, EV chargers, fans, lights. Call 0468 057 479.",
        h1="Maddingley electrician, about five minutes away",
        lede="Maddingley sits between the Flowsmart base at Rowsley and the Bacchus Marsh town centre, which makes it one of the quickest call-outs on the run.",
        body='''<p>Maddingley is the part of Bacchus Marsh south of the Werribee River, around the railway station and Maddingley Park. It has two very different kinds of housing, and they need different things from an electrician.</p>
<p>The established streets near the station hold homes built over many decades. Some have been updated; others still run original switchboards with ceramic fuses and no safety switches. For these, the usual work is a <a href="../services/switchboard-upgrades.html">switchboard upgrade</a>, safety switches on every circuit, extra powerpoints and smoke alarms that meet today&rsquo;s rules.</p>
<p>Up the hill, Stonehill and the newer estates are among the fastest-growing parts of Bacchus Marsh. The homes are modern but wired to builder spec, so the calls are for what the plans left out: powerpoints where the furniture actually goes, ceiling fans, outdoor and alfresco power, and <a href="../services/ev-charger-installation.html">EV charger circuits</a> for garages that were never set up for one.</p>''',
        drive="About 5 minutes", common=["Switchboard upgrades", "Extra powerpoints", "Ceiling fans and downlights", "EV chargers", "Rental safety checks"],
        nearby=["electrician-bacchus-marsh", "electrician-rowsley", "electrician-darley", "electrician-melton"],
        blurb="South of the river: original boards near the station, builder-spec homes in Stonehill.",
        card="Stonehill, south Bacchus Marsh",
        faqs=[
            ("How quickly can you get to Maddingley?", "Maddingley is about five minutes from the Rowsley base, so same-day is normal for urgent faults. Calls are answered or returned within two business hours, seven days a week."),
            ("Do you work in Stonehill and the newer estates?", "Yes. Extra powerpoints, ceiling fans, LED downlights, alfresco power and EV charger circuits are the common jobs. Anthony checks the switchboard has room before quoting."),
            ("My safety switch trips when it rains. What is wrong?", "Usually moisture getting into an outdoor powerpoint, light or garden circuit. It is found by testing each circuit in turn, not by guessing, and the fix is normally small once the fault is located."),
            ("Do you do rental electrical safety checks in Maddingley?", "Yes. Victorian rental rules require an electrical safety check every two years. Flowsmart books it with the tenant, sends the report to you or your agent and notes when the next one is due."),
            ("Do you cover the rest of Bacchus Marsh?", "Yes: Bacchus Marsh, Darley, Hopetoun Park, Parwan, Rowsley and Pentland Hills are all the same short run."),
        ]),
    dict(img="%%IMG:j_kitchen_pendant%%", img_alt="Kitchen with a linear pendant light and LED downlights installed by Flowsmart Electrical", slug="electrician-darley", name="Darley",
        suburbs=['Darley', 'Pentland Hills', 'Coimadai', 'Merrimu', 'Long Forest', 'Lerderderg', 'Myrniong', 'Bacchus Marsh'],
        title="Electrician Darley – North Bacchus Marsh | Flowsmart",
        desc="Licensed electrician for Darley, Pentland Hills and Coimadai, ten minutes from our Rowsley base. Switchboards, rewires, EV chargers, lighting. Call 0468 057 479.",
        h1="Your electrician in Darley",
        lede="Darley is the biggest suburb in the Bacchus Marsh area, with housing from the 1970s right through to estates still being built.",
        body='''<p>Darley sits north of the Western Freeway along the Lerderderg River. It was the area&rsquo;s first settlement and has grown estate by estate, so one street can hold a home with its original switchboard and another finished last year.</p>
<p>In the older parts of Darley the common jobs are the ones that come with age: a <a href="../services/switchboard-upgrades.html">switchboard upgrade</a> to add safety switches, extra circuits for kitchens that now run far more appliances, outdated lights replaced with LEDs, and smoke alarms brought up to standard.</p>
<p>In the newer estates it is add-ons: powerpoints, ceiling fans, alfresco power and EV charger circuits. On the semi-rural edges toward Coimadai and Merrimu it is sheds, pumps and long cable runs, the same work as acreage anywhere else in the shire.</p>''',
        drive="About 10 minutes", common=["Switchboard upgrades", "LED lighting and fans", "Kitchen circuits", "EV chargers", "Shed power"],
        nearby=["electrician-bacchus-marsh", "electrician-maddingley", "electrician-rowsley", "electrician-ballan"],
        blurb="North of the freeway: 1970s homes due for board upgrades, new estates wanting add-ons.",
        card="Pentland Hills, Coimadai, Merrimu",
        faqs=[
            ("How far are you from Darley?", "About ten minutes from the Rowsley base. Calls are answered or returned within two business hours, seven days a week, and urgent faults are usually seen the same day."),
            ("Is my older Darley home due for a switchboard upgrade?", "If the board has ceramic fuses, no safety switches, or breakers that trip often, it is worth an inspection. The quote is free, and you will know exactly what is needed before any work starts."),
            ("Can you put an EV charger in a new Darley build?", "Yes. New homes usually have room on the board, but the supply capacity still needs checking. Anthony does that as part of the free quote and recommends a charger that suits your car and tariff."),
            ("Do you install ceiling fans and LED downlights?", "All the time. Old halogen or early LED fittings are swapped for modern LEDs, and fans are fitted with proper bracing and wall controls. Priced per house, not per fitting."),
            ("Which areas around Darley do you cover?", "Darley, Pentland Hills, Coimadai, Merrimu, Long Forest, Lerderderg and Myrniong, plus the rest of Bacchus Marsh."),
        ]),
    dict(img="%%IMG:j_roughin%%", img_alt="A Flowsmart electrician running new wiring through a wall frame during a renovation", slug="electrician-ballan", name="Ballan",
        suburbs=['Ballan', 'Gordon', 'Myrniong', 'Mount Egerton', 'Greendale', 'Bungaree', 'Wallace', 'Ingliston'],
        title="Electrician Ballan – Local, Licensed &amp; Insured | Flowsmart",
        desc="Licensed electrician for Ballan, Gordon and Myrniong, about 20 minutes from our Rowsley base. Rewires, switchboards, heating circuits. Call 0468 057 479.",
        h1="Electrician in Ballan and the Moorabool highlands",
        lede="Ballan is the shire&rsquo;s second town, and waiting for an electrician from Melbourne can take days. Flowsmart comes from Rowsley, about twenty minutes away.",
        body='''<p>Ballan mixes an old township with new growth. The streets around Inglis Street carry period homes and weatherboards, some with original wiring behind the plaster, while new estates are going in on the edges of town. Out of town it is farms and lifestyle properties toward Gordon, Myrniong and Mount Egerton.</p>
<p>Winters up here are colder than in Melbourne, and heating is where older wiring shows its limits. Reverse-cycle split systems and heat pumps each need a dedicated circuit, and an old board often has no room for them. Anthony checks the board and the supply first, then quotes the circuit and any upgrade needed in writing.</p>
<p>For older homes, a <a href="../services/residential-electrician.html">rewire</a> can be staged room by room so you are never living in a worksite. For farms and acreage it is sheds, pumps and machinery circuits, sized for the distance as well as the load.</p>''',
        drive="About 20 minutes", common=["Heating and split system circuits", "Rewires", "Switchboard upgrades", "Shed and farm power", "Smoke alarms"],
        nearby=["electrician-bacchus-marsh", "electrician-rowsley", "electrician-darley", "electrician-maddingley"],
        blurb="Period homes, new estates and cold winters: heating circuits, rewires and farm power.",
        card="Gordon, Myrniong, Mount Egerton",
        faqs=[
            ("Do you charge extra to come to Ballan?", "Ballan is part of the regular run, about twenty minutes from the Rowsley base. Quotes are free, and any call-out fee for small repairs is confirmed with you on the phone before anyone drives."),
            ("Can you add a circuit for a split system or heat pump?", "Yes. Each one needs its own circuit and protection. Anthony checks the switchboard and supply first, so the heating never fights the oven on a cold night."),
            ("Can you rewire an older Ballan home?", "Yes. Rewires are quoted room by room in writing and can be staged, so the house stays liveable. Every rewire is closed out with a Certificate of Electrical Safety."),
            ("Do you do shed and farm power around Gordon and Myrniong?", "Yes: underground runs, sub-boards, pump circuits and three-phase for machinery, all protected with safety switches."),
            ("Which areas around Ballan do you cover?", "Ballan, Gordon, Myrniong, Mount Egerton, Greendale, Bungaree, Wallace and Ingliston, and everything back toward Bacchus Marsh."),
        ]),
    dict(img="%%IMG:j_kitchen_pendant%%", img_alt="Kitchen with a pendant light and LED downlights, wired by Flowsmart Electrical", slug="electrician-cobblebank-thornhill-park", name="Cobblebank & Thornhill Park",
        suburbs=['Cobblebank', 'Thornhill Park', 'Strathtulloh', 'Weir Views', 'Rockbank', 'Aintree', 'Bonnie Brook', 'Deanside', 'Melton South'],
        title="Electrician Cobblebank &amp; Thornhill Park | Flowsmart",
        desc="Electrician for Cobblebank, Thornhill Park, Strathtulloh, Weir Views and Rockbank. New-home add-ons, EV chargers, fans and alfresco power. Free quotes: 0468 057 479.",
        h1="Electrician for Cobblebank, Thornhill Park and the new estates",
        lede="Melton&rsquo;s eastern growth corridor is full of homes only a few years old that already need more than the builder gave them.",
        body='''<p>The corridor between Melton and Rockbank has grown around Cobblebank station, which opened in 2019. Estates such as Thornhill Park, Strathtulloh and Weir Views have added thousands of homes, most of them for families.</p>
<p>Because the homes are new, the switchboards are modern and already have safety switches. The work here is about adding what the plans left out: powerpoints where the furniture actually goes, ceiling fans and downlights, outdoor and alfresco power, data points for a home office, and <a href="../services/ev-charger-installation.html">EV charger circuits</a> in garages that were never set up for one.</p>
<p>One tip if your home is still under the builder&rsquo;s warranty: report any fault in the original wiring to the builder first. New work added by a licensed electrician is normal and comes with its own Certificate of Electrical Safety.</p>''',
        drive="About 20 minutes", common=["Extra powerpoints", "Ceiling fans and downlights", "Alfresco power", "EV chargers", "Data points"],
        nearby=["electrician-melton", "electrician-caroline-springs", "electrician-bacchus-marsh", "electrician-maddingley"],
        blurb="Melton&rsquo;s growth corridor: new homes that need the powerpoints, fans and EV circuits the builder skipped.",
        card="Strathtulloh, Weir Views, Rockbank",
        faqs=[
            ("Will adding powerpoints affect my builder&rsquo;s warranty?", "New work by a licensed electrician is normal and is certified on its own. Report any fault in the builder&rsquo;s original wiring to the builder first, while the warranty is current."),
            ("Can my new home take an EV charger?", "Usually yes. New boards have room, but the supply capacity still needs checking. Anthony does that as part of the free quote, so you know before you buy a charger."),
            ("Do you install alfresco power and ceiling fans?", "Yes: weatherproof outdoor powerpoints, alfresco and garden lighting, and ceiling fans with proper bracing, all protected by safety switches."),
            ("How quickly can you get to Cobblebank?", "Cobblebank and Thornhill Park are about twenty minutes from the Rowsley base. Calls are answered or returned within two business hours, seven days a week."),
            ("Which estates and suburbs do you cover?", "Cobblebank, Thornhill Park, Strathtulloh, Weir Views, Rockbank, Aintree, Bonnie Brook, Deanside and Melton South."),
        ]),
]

# Extra local detail for the original six pages (same fields as above).
_AREA_MORE = {
    "electrician-melton": dict(drive="About 15 minutes", common=["Switchboard upgrades", "Safety switches", "Extra powerpoints", "EV chargers", "School and commercial maintenance"],
        nearby=["electrician-cobblebank-thornhill-park", "electrician-bacchus-marsh", "electrician-caroline-springs", "electrician-maddingley"],
        card="Melton South, Kurunjang, Brookfield, Harkness"),
    "electrician-bacchus-marsh": dict(drive="About 5 minutes", common=["Rewires for older homes", "Switchboard upgrades", "Shed and acreage power", "EV chargers", "Urgent faults"],
        nearby=["electrician-maddingley", "electrician-darley", "electrician-rowsley", "electrician-ballan"],
        card="Town centre, Hopetoun Park, Underbank"),
    "electrician-caroline-springs": dict(drive="About 20 to 25 minutes", common=["EV chargers", "Dedicated appliance circuits", "Lighting upgrades", "Ceiling fans", "Extra powerpoints"],
        nearby=["electrician-cobblebank-thornhill-park", "electrician-melton", "electrician-sunshine-braybrook", "electrician-point-cook"],
        card="Burnside, Taylors Hill, Hillside, Deer Park"),
    "electrician-werribee": dict(drive=None, common=["Rental safety checks", "Switchboard upgrades", "Fault-finding", "Commercial maintenance"],
        nearby=["electrician-point-cook", "electrician-sunshine-braybrook", "electrician-caroline-springs", "electrician-melton"],
        card="Hoppers Crossing, Tarneit, Wyndham Vale"),
    "electrician-point-cook": dict(drive=None, common=["EV chargers", "Solar-aware charging", "Alfresco power", "Home office circuits"],
        nearby=["electrician-werribee", "electrician-sunshine-braybrook", "electrician-caroline-springs", "electrician-melton"],
        card="Williams Landing, Altona Meadows, Seabrook"),
    "electrician-sunshine-braybrook": dict(drive=None, common=["Rewires", "Switchboard upgrades", "Pre-purchase inspections", "Factory maintenance"],
        nearby=["electrician-caroline-springs", "electrician-werribee", "electrician-point-cook", "electrician-melton"],
        card="Albion, Ardeer, Maidstone"),
}
for _a in AREA_DATA:
    _a.update({k: v for k, v in _AREA_MORE.get(_a["slug"], {}).items() if k not in _a})

# Order used by the areas hub, the home page cards and the footer: closest first.
_ORDER = ["electrician-bacchus-marsh", "electrician-melton", "electrician-rowsley", "electrician-maddingley",
          "electrician-darley", "electrician-ballan", "electrician-cobblebank-thornhill-park",
          "electrician-caroline-springs", "electrician-werribee", "electrician-point-cook",
          "electrician-sunshine-braybrook"]
AREA_DATA.sort(key=lambda a: _ORDER.index(a["slug"]))
AREA_BY_SLUG = {a["slug"]: a for a in AREA_DATA}

def home_area_cards():
    return "".join(f'''
      <a href="areas/{a["slug"]}.html"><b>Electrician {a["name"].replace(" & ", " &amp; ")}</b><span>{a["card"]}</span></a>'''
        for a in AREA_DATA)

def area_glance(a):
    """Answer-first summary at the top of each area page: the short, factual
    block search engines and AI answers quote, and what a phone visitor needs."""
    n = a["name"].replace(" & ", " &amp; ")
    if a.get("drive") == "Home base":
        where = "based right here in Rowsley"
    elif a.get("drive"):
        where = f"based in Rowsley, {a['drive'][0].lower() + a['drive'][1:]} from {n}"
    else:
        where = f"based in Rowsley, serving {n} and the rest of Melbourne&rsquo;s west"
    rows = []
    if a.get("drive"):
        rows.append(("From our base", a["drive"] if a["drive"] == "Home base" else f"{a['drive']} from Rowsley"))
    rows += [("Response", "Answered or called back within two business hours, seven days"),
             ("Hours", "%%HOURS%%"),
             ("Licensed", "REC 20672 · A Class Licence A44962 · $20M insured"),
             ("Common jobs", ", ".join(a.get("common", [])))]
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows)
    return f'''<section class="area-glance">
  <div class="wrap">
    <div class="glance-card rv">
      <div class="glance-answer">
        <p class="eyebrow">Quick answer</p>
        <p class="glance-lead"><b>Need an electrician in {n}?</b> Flowsmart Electrical is a licensed electrical contractor {where}. Every quote is free and in writing, and every notifiable job ends with a Certificate of Electrical Safety.</p>
        <a class="glance-call" href="tel:%%TEL%%"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.7 15.7 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.7.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.7.1.3 0 .7-.2 1l-2.2 2.1Z"/></svg>Call %%PHONE%%</a>
      </div>
      <dl class="glance-facts">{dl}</dl>
    </div>
  </div>
</section>'''

def area_nearby(a):
    links = "".join(f'<a class="chip chip-link" href="{s}.html">Electrician {AREA_BY_SLUG[s]["name"].replace(" & ", " &amp; ")}</a>'
                    for s in a.get("nearby", []) if s in AREA_BY_SLUG)
    if not links:
        return ""
    return f'''<section class="area-nearby"><div class="wrap"><p class="eyebrow rv">Nearby</p><h2 class="rv">Other areas close to {a["name"].replace(" & ", " &amp; ")}</h2><div class="chips rv">{links}<a class="chip chip-link" href="../areas.html">All service areas</a></div></div></section>'''


def area_extras(a):
    """Services, suburbs, reviews and a how-to-choose guide for an area page.
    Links use plain descriptive anchors ("switchboard upgrades in Melton") so
    each service page is tied to the suburb in the link itself."""
    n = a["name"]
    svcs = [
        ("Switchboard upgrades", "../services/switchboard-upgrades.html",
         f"Old fuse boards out, safety switches on every circuit, tested and certified the same day. Fixed written quote before work starts."),
        ("EV charger installation", "../services/ev-charger-installation.html",
         f"Home chargers sized to your car, tariff and switchboard. Capacity is checked first, so the charger never trips the house."),
        ("Residential electrical", "../services/residential-electrician.html",
         f"Powerpoints, rewires, lighting, fans, smoke alarms and fault-finding for homes in {n}, quoted in writing."),
        ("Commercial &amp; factories", "../services/commercial-electrical-fitouts.html",
         f"Shop and office fitouts, three-phase, test and tag and scheduled maintenance for {n} businesses, around your trading hours."),
    ]
    cards = "".join(f'''<a class="post-card area-svc rv" href="{h}"><h3>{t} in {n}</h3><p>{d}</p><span class="text-link">Learn more<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg></span></a>''' for t, h, d in svcs)
    chips = "".join(f'<span class="chip">{x}</span>' for x in a.get("suburbs", []))
    revs = "".join(f'''<figure class="q-quote rv"><p>&ldquo;{b if len(b) < 200 else b[:197].rsplit(" ", 1)[0] + "…"}&rdquo;</p><cite>{nm} · verified customer</cite></figure>'''
                   for nm, b, _ in REVIEWS[:3])
    return f'''<section class="area-svcs">
  <div class="wrap">
    <p class="eyebrow rv">Services in {n}</p>
    <h2 class="rv">What Flowsmart does in {n}</h2>
    <div class="post-grid area-svc-grid">{cards}</div>
  </div>
</section>
<section class="area-choose">
  <div class="wrap svc-detail-grid">
    <div class="rv">
      <h2>Looking for the best electrician in {n}?</h2>
      <p>&ldquo;Best&rdquo; comes down to four things you can check before anyone touches your switchboard:</p>
      <ul class="ticks">
        <li><b>A licence you can look up.</b> Flowsmart is a Registered Electrical Contractor (REC 20672) and Anthony holds an A Class licence (A44962). Check both on the Energy Safe Victoria register.</li>
        <li><b>Insurance that covers the job.</b> $20 million public liability, on every job, residential or commercial.</li>
        <li><b>A written price before work starts.</b> The quote you approve is the invoice you pay. Changes only happen with your say-so, in writing.</li>
        <li><b>A certificate at the end.</b> Every notifiable job is closed out with a Certificate of Electrical Safety, your proof the work meets the standard.</li>
      </ul>
      <p>Add the fact that calls are answered or returned within two business hours, seven days a week, and you have why {n} customers keep the number. <a href="../testimonials.html">Read the reviews</a>.</p>
    </div>
    <aside class="svc-side rv">
      <h3>Suburbs we cover around {n}</h3>
      <div class="chips">{chips}</div>
    </aside>
  </div>
</section>
<section class="area-reviews">
  <div class="wrap">
    <p class="eyebrow rv">Word of mouth</p>
    <h2 class="rv">What customers say about Flowsmart</h2>
    <div class="q-proof-grid">{revs}</div>
  </div>
</section>'''

def area_page(a):
    faqs_html = ""
    for i, (q, ans) in enumerate(a["faqs"]):
        faqs_html += f'''<div class="faq-item rv">
  <button class="faq-q" aria-expanded="false" aria-controls="afaq-{i}">
    <span>{q}</span>
    <svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>
  </button>
  <div class="faq-a" id="afaq-{i}"><p>{ans}</p></div>
</div>'''
    return f'''{page_hero("Electrician · " + a["name"], a["h1"], a["lede"],
        image=a.get("img", "%%IMG:j_van%%"), alt=a.get("img_alt", "Flowsmart Electrical on the job"))}
{area_glance(a)}
<section class="svc-detail">
  <div class="wrap svc-detail-grid">
    <div class="rv">
      <h2>What the work looks like in {a["name"]}</h2>
      {a["body"]}
    </div>
    <aside class="svc-side rv">
      <h3>Popular in {a["name"]}</h3>
      <ul class="ticks">
        <li><a href="../services/switchboard-upgrades.html">Switchboard upgrades</a></li>
        <li><a href="../services/ev-charger-installation.html">EV charger installation</a></li>
        <li><a href="../services/residential-electrician.html">Residential electrical</a></li>
        <li><a href="../services/commercial-electrical-fitouts.html">Commercial &amp; factories</a></li>
      </ul>
      <p class="side-promise">%%PROMISE%%</p>
    </aside>
  </div>
</section>
{area_extras(a)}
{area_nearby(a)}
<section class="faq">
  <div class="wrap-narrow">
    <p class="eyebrow rv">{a["name"]} questions</p>
    <h2 class="rv">Asked around {a["name"]}</h2>
    {faqs_html}
  </div>
</section>
{cta_band(f"Need a sparky in {a['name']}?", "Free quote, answered within two business hours — seven days a week.")}'''

def page_areas_hub():
    cards = ""
    blurbs = {
        "electrician-melton": "Old boards in the south, new estates in the growth corridor — plus a long-running school maintenance contract.",
        "electrician-bacchus-marsh": "Five minutes from base. Period weatherboards, acreage and shed power, fastest response on the run.",
        "electrician-caroline-springs": "2000s family homes being upgraded to 2026 loads: EV chargers, extra circuits, modern lighting.",
        "electrician-werribee": "Rescue work in the old streets, rental safety checks at scale across Wyndham.",
        "electrician-point-cook": "EV and solar country — chargers, smart circuits and alfresco power in the newest stock in the west.",
        "electrician-sunshine-braybrook": "Pre-war rewires on one side of the street, a 40-factory maintenance contract on the other.",
    }
    for a in AREA_DATA:
        cards += f'''<a class="post-card rv" href="areas/{a["slug"]}.html">
  <p class="post-meta">{a["drive"] + " from base" if a.get("drive") and a["drive"] != "Home base" else ("Our home base" if a.get("drive") else "Service area")}</p>
  <h2>{a["name"].replace(" & ", " &amp; ")}</h2>
  <p>{a.get("blurb") or blurbs[a["slug"]]}</p>
  <span class="text-link">Local page<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg></span>
</a>'''
    return f'''{page_hero("Service areas", "One patch: Melbourne&rsquo;s west",
    "Based in Rowsley, working from Ballan to the bay. Each area page below covers the homes, the common jobs and the questions people in that suburb actually ask.",
    image="%%IMG:j_team%%", alt="Two Flowsmart electricians in front of a newly installed switchboard")}
<section class="post-list"><div class="wrap post-grid">{cards}</div></section>
<section class="related"><div class="wrap"><p class="eyebrow">Also covered</p>
<div class="chips"><span class="chip">Hoppers Crossing</span><span class="chip">Tarneit</span><span class="chip">Truganina</span><span class="chip">Deer Park</span><span class="chip">Hopetoun Park</span><span class="chip">Parwan</span><span class="chip">Gordon</span><span class="chip">Myrniong</span><span class="chip">Kurunjang</span><span class="chip">Melton South</span><span class="chip">Wyndham Vale</span><span class="chip">Altona Meadows</span><span class="chip">Maidstone</span></div>
<p style="margin-top:1rem">Close but not listed? <a href="contact.html">Ask</a> — the answer is usually yes.</p></div></section>
{cta_band()}'''

# ============================================================ testimonials ==
def page_testimonials():
    cards = ""
    for name, body, _ in REVIEWS:
        cards += f'''<figure class="review-card rv" style="width:auto">
  <div class="stars" aria-label="Five star review">★★★★★</div>
  <blockquote>{body}</blockquote>
  <figcaption><span class="rv-av" aria-hidden="true">{name[0]}</span><span class="rv-who"><b>{name}</b><span>Verified customer · Melbourne&rsquo;s west</span></span></figcaption>
</figure>'''
    return f'''{page_hero("Reviews", "What customers say when the job&rsquo;s done",
    "Every word below is verbatim from a real Flowsmart customer. The shoes-off thing comes up more than once — that tells you most of it.",
    image="%%IMG:vogue_4%%", alt="Styling stations and mirror lighting at Vogue Hair Bar, fitted out by Flowsmart Electrical")}
<section class="reviews" style="padding-top:0">
  <figure class="pull-quote rv">
    <blockquote>&ldquo;He quoted the job, came on time, was very clean — even removed his shoes — and did some other odd jobs around the house at no extra cost.&rdquo;</blockquote>
    <figcaption><b>Colomba</b> · Verified customer</figcaption>
  </figure>
  <div class="wrap post-grid" style="margin-top:2rem">{cards}</div>
  <p class="reviews-foot rv">See the work behind the words in the <a href="case-studies.html">case studies</a>, or the photos on each <a href="services.html">service page</a>.</p>
</section>
{cta_band("Want service worth reviewing?", "It starts with a free quote and a call back inside two business hours.")}'''

# ==================================================================== faq ===
FAQ_HUB = [
    ("Booking & quotes", [
        ("How fast will you get back to me?", "Within two business hours, seven days a week — %%HOURS%%. If Anthony's on the tools when you call, you get a call back the moment he's off them."),
        ("Are quotes really free?", "Yes, including on-site quotes for bigger jobs. You're paying for electrical work, not for finding out what it costs."),
        ("Do you quote over the phone?", "Small, well-defined jobs, yes. Switchboards, rewires and fitouts get an on-site look so the written price actually holds."),
        ("Can I just text a photo of the problem?", "Please do — a photo of the board or the fault answers half the quoting questions. Text it to %%PHONE%% with your suburb."),
        ("What happens after I submit the quote form?", "It lands directly with Anthony — no call centre. You'll hear back with either a price or the two or three questions needed to give you one."),
    ]),
    ("The work", [
        ("Are you licensed and insured?", "Registered Electrical Contractor 20672, A Class Licence A44962, $20M public liability. All checkable on the Energy Safe Victoria register — and you should check every trade you hire."),
        ("Do I get a certificate?", "Every notifiable job is closed out with a Certificate of Electrical Safety (COES) — your proof for insurance and resale that the work meets standard."),
        ("Do you do small jobs?", "Yes. One powerpoint gets the same booking and the same certificate as a rewire — and small jobs bundle well, so keep a list."),
        ("What if something's not right afterwards?", "Anthony comes back and makes it right at no charge — the workmanship guarantee runs 12 months and sits alongside your Australian Consumer Law rights."),
        ("Do you do commercial and factory work?", "A big part of every week — fitouts, three-phase, maintenance contracts, test and tag. See the commercial page and the Kaisercraft and Vogue Hair Bar case studies."),
    ]),
    ("Common problems", [
        ("My safety switch keeps tripping. What now?", "It's protecting you from something — usually one appliance, sometimes moisture or a tired circuit. The safe self-checks and the point to stop DIY-ing are in the safety switch guide."),
        ("How do I know if my switchboard needs upgrading?", "Ceramic fuses, no safety switches, weekly trips, flickering under load, warmth at the board. Two or more of those: book the inspection this month."),
        ("Can I get an EV charger at home?", "Almost always yes — the real question is your board's capacity, which Anthony checks free as part of the quote, before you spend money on a unit."),
        ("What does a rental safety check involve?", "A licensed check of the installation every two years per Victorian rental rules — board, safety switch trip-tests, earthing, fittings — with a written record for your file."),
        ("How much do common jobs cost?", "Honest ranges live in the guides: start with the switchboard cost guide. Every real job gets a fixed written quote before work starts."),
    ]),
]

def page_faq_hub():
    sections = ""
    idx = 0
    for group, qas in FAQ_HUB:
        items = ""
        for q, a in qas:
            items += f'''<div class="faq-item rv">
  <button class="faq-q" aria-expanded="false" aria-controls="hfaq-{idx}">
    <span>{q}</span>
    <svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>
  </button>
  <div class="faq-a" id="hfaq-{idx}"><p>{a}</p></div>
</div>'''
            idx += 1
        sections += f'<h2 class="rv" style="margin-top:2.5rem">{group}</h2>{items}'
    return f'''{page_hero("FAQ", "Every fair question, answered straight",
    "The full list — booking, licensing, guarantees and the common problems. If yours isn&rsquo;t here, ask it on the quote form and you&rsquo;ll have an answer within two business hours.",
    image="%%IMG:j_roughin%%", alt="A Flowsmart electrician running new wiring through a wall frame during a renovation")}
<section class="faq" style="padding-top:0"><div class="wrap-narrow">{sections}
<div class="chips" style="margin-top:2.5rem">
  <a class="chip" href="blog/safety-switch-tripping.html">Safety switch guide</a>
  <a class="chip" href="blog/switchboard-upgrade-cost-melbourne.html">Switchboard costs</a>
  <a class="chip" href="blog/ev-charger-installation-home-guide.html">EV charging guide</a>
  <a class="chip" href="blog/rental-electrical-safety-checks-victoria.html">Rental checks</a>
</div></div></section>
{cta_band()}'''

FAQ_HUB_FLAT = [qa for _, qas in FAQ_HUB for qa in qas]


# ---- dedicated conversion page: /get-a-free-quote ----
def page_quote():
    """Single-purpose landing page. Everything above the fold exists to get the
    form filled; no service navigation, no cross-links out of the funnel until
    after the form. Built to take Google Ads traffic as well as site traffic."""
    return '''<section class="q-hero">
  <div class="ph-bg" aria-hidden="true"><span class="ph-mesh"></span><span class="ph-grain"></span><span class="hero-grid"></span></div>
  <div class="wrap q-grid">
    <div class="q-head">
      %%BREADCRUMBS%%
      <p class="eyebrow eyebrow-light">Free quote &middot; Free safety + smoke alarm check, jobs $400+</p>
      <h1>Tell %%OWNER%% what needs doing.<br><em>Get a straight price back.</em></h1>
      <p class="lede">No call centre, no &ldquo;from&rdquo; pricing, no pressure. A licensed electrician reads it, asks the right questions and gives you a real number.</p>

    </div>

    <div class="q-support">
      <ul class="q-chips">
        <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg><b>Free electrical safety check and smoke alarm compliance check on any job over $400</b></li>
        <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg>Answered or called back within two business hours</li>
        <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg>Fixed written quotes &mdash; the price is the price</li>
        <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg>REC 20672 &middot; A Class A44962 &middot; $20M insured</li>
        <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg>Certificate of Electrical Safety on every notifiable job</li>
      </ul>

      <div class="q-alt">
        <p>Rather just talk?</p>
        <a class="q-tel" href="tel:%%TEL%%"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.7 15.7 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.7.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.7.1.3 0 .7-.2 1l-2.2 2.1Z"/></svg>%%PHONE%%</a>
        <p class="q-hours">%%HOURS%%</p>
      </div>
    </div>

    <div class="q-form-col" id="quote">
      <div class="q-form-card">
        %%QUOTE_FORM%%
      </div>
    </div>
  </div>
</section>

<section class="q-next">
  <div class="wrap">
    <h2 class="center-h">What happens after you hit send</h2>
    <div class="q-steps">
      <div class="q-step rv">
        <span class="q-step-n">01</span>
        <h3>%%OWNER%% reads it himself</h3>
        <p>Not a receptionist, not a bot. The electrician who&rsquo;d do the job is the one who sees your job first.</p>
      </div>
      <div class="q-step rv">
        <span class="q-step-n">02</span>
        <h3>You hear back within two business hours</h3>
        <p>Seven days a week. Usually with a couple of real questions, because a price given without them is a guess.</p>
      </div>
      <div class="q-step rv">
        <span class="q-step-n">03</span>
        <h3>A fixed written quote</h3>
        <p>What&rsquo;s included, what it costs, when he can start. No variations invented halfway through.</p>
      </div>
    </div>
  </div>
</section>

<section class="q-proof">
  <div class="wrap q-proof-grid">
    <blockquote class="q-quote rv">
      <p>&ldquo;Anthony quoted within the hour and started the next morning. Tidy work, explained everything, cleaned up after himself. Rare.&rdquo;</p>
      <cite>Kaisercraft &mdash; shop fitout</cite>
    </blockquote>
    <blockquote class="q-quote rv">
      <p>&ldquo;Called three sparkies. Anthony was the only one who actually turned up when he said he would.&rdquo;</p>
      <cite>Vogue Hair Bar &mdash; salon rewire</cite>
    </blockquote>
    <div class="q-guarantee rv">
      <h3>If it&rsquo;s not right, he comes back</h3>
      <p>No charge, no argument, plus a 12-month workmanship guarantee on everything he installs. Tap-to-pay card on site, bank transfer or invoice.</p>
    </div>
  </div>
</section>'''

QUOTE_FAQS = [
    ("Is the quote actually free?",
     "Yes, and there is no obligation attached to it. Quoting is how you decide whether to hire someone \u2014 charging for it would be charging you to consider us."),
    ("How fast will I hear back?",
     "Within two business hours, seven days a week. If you send it at 11pm you will hear back in the morning, not three days later."),
    ("Can you give me a price over the phone?",
     "For straightforward work, often yes. For anything involving your switchboard, your meter box or a wall we cannot see inside, a proper look first is the difference between a real price and a number that changes later."),
    ("Do you charge a call-out fee?",
     "Quotes are free. For diagnostic work \u2014 chasing a fault rather than installing something \u2014 there is a call-out, and you will be told the figure before anyone is dispatched, not after."),
    ("What areas do you cover?",
     "Bacchus Marsh, Maddingley, Darley, Rowsley, Ballan, Melton, Cobblebank, Caroline Springs, Werribee, Point Cook, Sunshine, Braybrook and the rest of Melbourne\u2019s west. Based in Rowsley, five minutes from Bacchus Marsh."),
]
