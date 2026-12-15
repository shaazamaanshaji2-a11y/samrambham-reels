"""Digital Kada topics (owner-approved 13 Dec 2026). Read PAGE_PLAYBOOK.md first.

@digital.kada gets tech-project leads: websites, online stores, PWAs, apps, custom software, UI/UX, website fixing, Instagram
automation, booking systems, AI content automation, CRM, billing, dashboards, QR menus, maintenance/hosting.
NOT offered (never make topics or promises about them): WhatsApp automation, AI chatbots, lead-capture systems, Google Sheets /
Apps Script automation, AI voice/call bots, Google Business Profile, local SEO, social media management, ads.

Each topic runs as if it were its own account (own bank folder, stock, keywords, captions, DM flow).
"co" is kept as the id of the first topic (business websites, keyword WEBSITE) because the engine uses "co" as the default
topic and keeps its scripts in bank/ itself. Every other topic has bank/<id>/.
The worker (worker/src/niche.js) must hold the same topics, keywords and REEL_SHARE (= SHARE here, sum 1.0).

Audience: Malayali business owners anywhere (Kerala, Gulf/NRI, rest of India) who can afford a tech project. Content is useful
education (what to know before you build), not Digital-Kada-branded selling. Never prices, quotes, offers, discounts, "free",
guaranteed results ("100 orders", "rank 1"), fake client stories or named competitors. Costs and timelines vary by project:
teach what DECIDES them and what to ask, never a number.
"""

NEW7 = ["shop", "pwa", "app", "soft", "uiux", "fix", "insta", "book", "aic", "crm", "bill", "dash", "qr", "care"]
DIRS = {"co": "bank", **{t: f"bank/{t}" for t in NEW7}}

# Daily share of reels per topic (= worker REEL_SHARE, sum 1.0). Biggest shares go to the most asked-for work.
SHARE = {"co": 0.12, "shop": 0.09, "insta": 0.09, "pwa": 0.06, "app": 0.07, "soft": 0.07, "uiux": 0.06, "fix": 0.07,
         "book": 0.07, "aic": 0.05, "crm": 0.05, "bill": 0.05, "dash": 0.04, "qr": 0.05, "care": 0.06}
assert abs(sum(SHARE.values()) - 1.0) < 1e-9

# Comment keywords per topic (first one is the topic keyword shown on end cards; each post also gets its own keyword).
BASES = {"co": ["WEBSITE", "LANDING"], "shop": ["SHOP"], "pwa": ["PWA"], "app": ["APP"], "soft": ["SOFTWARE"],
         "uiux": ["DESIGN"], "fix": ["FIX"], "insta": ["INSTA"], "book": ["BOOKING"], "aic": ["CONTENT"], "crm": ["CRM"],
         "bill": ["BILLING"], "dash": ["DASHBOARD"], "qr": ["MENU"], "care": ["DOMAIN"]}
ALL_BASES = {k for v in BASES.values() for k in v}

# CTAs: (pill text, promise). The first word of the pill is the keyword. Promises are only guides / checklists, never offers.
def _cta(kw, promise): return (f"{kw} എന്ന് കമന്റ് ചെയ്യൂ", promise)
CTA_WEBSITE = _cta("WEBSITE", "വെബ്സൈറ്റ് ചെയ്യും മുമ്പ്\nഅറിയേണ്ട ഗൈഡ് അയച്ചുതരാം")
CTA_LANDING = _cta("LANDING", "ലാൻഡിംഗ് പേജ് ചെക്ക്ലിസ്റ്റ്\nഅയച്ചുതരാം")
CTA_SHOP = _cta("SHOP", "ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാനുള്ള\nഗൈഡ് അയച്ചുതരാം")
CTA_PWA = _cta("PWA", "PWA എന്താണെന്ന\nസിമ്പിൾ ഗൈഡ് അയച്ചുതരാം")
CTA_APP = _cta("APP", "ആപ്പ് ചെയ്യും മുമ്പുള്ള\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം")
CTA_SOFTWARE = _cta("SOFTWARE", "സ്വന്തം സോഫ്റ്റ്‌വെയർ പ്ലാൻ\nചെയ്യാനുള്ള ഗൈഡ് അയച്ചുതരാം")
CTA_DESIGN = _cta("DESIGN", "നല്ല ഡിസൈനിന്റെ\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം")
CTA_FIX = _cta("FIX", "വെബ്സൈറ്റ് ഹെൽത്ത്\nചെക്ക്ലിസ്റ്റ് അയച്ചുതരാം")
CTA_INSTA = _cta("INSTA", "ഇൻസ്റ്റ ഓട്ടോമേഷൻ\nഗൈഡ് അയച്ചുതരാം")
CTA_BOOKING = _cta("BOOKING", "ഓൺലൈൻ ബുക്കിംഗ് സിസ്റ്റം\nഗൈഡ് അയച്ചുതരാം")
CTA_CONTENT = _cta("CONTENT", "AI കണ്ടന്റ് ഓട്ടോമേഷൻ\nഗൈഡ് അയച്ചുതരാം")
CTA_CRM = _cta("CRM", "കസ്റ്റമർ ലിസ്റ്റ് സിസ്റ്റം\nഗൈഡ് അയച്ചുതരാം")
CTA_BILLING = _cta("BILLING", "ബില്ലിംഗ് & പേയ്മെന്റ് ലിങ്ക്\nഗൈഡ് അയച്ചുതരാം")
CTA_DASHBOARD = _cta("DASHBOARD", "ബിസിനസ് ഡാഷ്ബോർഡ്\nഗൈഡ് അയച്ചുതരാം")
CTA_MENU = _cta("MENU", "QR മെനു / കാറ്റലോഗ്\nഗൈഡ് അയച്ചുതരാം")
CTA_DOMAIN = _cta("DOMAIN", "ഡൊമെയ്ൻ, ഹോസ്റ്റിംഗ്, ഇമെയിൽ\nഗൈഡ് അയച്ചുതരാം")
CTAS = {"co": [CTA_WEBSITE, CTA_LANDING], "shop": [CTA_SHOP], "pwa": [CTA_PWA], "app": [CTA_APP], "soft": [CTA_SOFTWARE],
        "uiux": [CTA_DESIGN], "fix": [CTA_FIX], "insta": [CTA_INSTA], "book": [CTA_BOOKING], "aic": [CTA_CONTENT], "crm": [CTA_CRM],
        "bill": [CTA_BILLING], "dash": [CTA_DASHBOARD], "qr": [CTA_MENU], "care": [CTA_DOMAIN]}

# Audience segments per topic: every script names one.
SEGMENTS = {
    "co": ["shop_owner", "clinic", "restaurant", "institute", "nri_business"],
    "shop": ["home_baker", "boutique", "spices_export", "handmade_seller", "nri_seller"],
    "pwa": ["small_shop", "service_business", "restaurant", "startup", "institute"],
    "app": ["startup_founder", "delivery_business", "institute", "clinic", "nri_business"],
    "soft": ["trader", "manufacturer", "agency", "institute", "service_business"],
    "uiux": ["startup_founder", "app_owner", "website_owner", "product_team", "nri_business"],
    "fix": ["old_website", "slow_website", "hacked_worry", "no_mobile_view", "nobody_updates"],
    "insta": ["shop_owner", "clinic", "coach", "restaurant", "service_business"],
    "book": ["clinic", "salon", "tuition", "homestay", "consultant"],
    "aic": ["busy_owner", "coach", "shop_owner", "creator_business", "agency"],
    "crm": ["sales_team", "real_estate", "education_agent", "service_business", "trader"],
    "bill": ["shop_owner", "freelancer", "service_business", "wholesale", "nri_business"],
    "dash": ["multi_branch", "owner_abroad", "sales_team", "restaurant", "trader"],
    "qr": ["restaurant", "cafe", "bakery", "boutique", "supermarket"],
    "care": ["new_business", "old_website", "email_problem", "domain_lost", "nri_business"],
}

# Facts the scripts may use. Nothing else. General, widely known technical facts only; anything project-specific varies.
_VARIES = ("These vary by project, so never state them as fixed: cost, timeline, number of pages/screens, features, hosting "
           "cost, maintenance cost, results. Teach what DECIDES them and what to ASK before starting. Never a price, quote, package, "
           "discount, offer or 'free'. Never promise results (orders, sales, ranking, followers, leads). Never name or blame other "
           "companies or freelancers. Never a client story or testimonial (there are none to quote).")
FACTS_CO = """Business websites: a website works 24/7 as the business's own address online; a domain (yourname.com / .in) and
hosting are separate things from the website design; a good small-business site needs a clear 'what we do', location/contact,
mobile-friendly layout, fast loading and a simple way to enquire. A landing page is one focused page for one offer or campaign.
Before starting, decide: the goal (enquiries, bookings, sales), who the customer is, pages needed, who will update it, and who
owns the domain and the login (the business should own both). """ + _VARIES
FACTS_SHOP = """Online stores: need product photos, prices, stock, payment (UPI, cards via a payment gateway; gateways charge a
fee per transaction and need KYC), delivery/shipping plan, return policy and order notifications. Selling on your own site vs a
marketplace: own site = own customers and brand; marketplace = their traffic, their rules and commission. Ask who manages orders
and stock daily. """ + _VARIES
FACTS_PWA = """PWA (progressive web app): a website that can be installed to the phone's home screen from the browser, opens like
an app, can work partly offline and can send notifications (supported on Android; iPhone supports home-screen install and, from
iOS 16.4, web push for installed PWAs). It does not need Play Store / App Store approval, and one build works on phone and
computer. A native app may still be needed for heavy phone features. """ + _VARIES
FACTS_APP = """Mobile apps: Android apps go on Google Play (one-time developer registration fee), iPhone apps on the App Store
(yearly Apple developer membership); both stores review apps. An app needs ongoing updates for new phone versions. Ask first:
does the customer need to install something, or would a website/PWA do the job? """ + _VARIES
FACTS_SOFT = """Custom software / web apps: built around how the business already works (billing, stock, staff, jobs, orders)
instead of forcing the business into a ready-made tool. Start by writing the current process step by step, who uses it, and
what reports the owner needs. Ready-made tools are often enough for common needs; custom makes sense when the process is unique. """ + _VARIES
FACTS_UIUX = """UI/UX: UI is how screens look; UX is how easy it is to get the job done. Good UX: clear buttons, few steps, readable
text on small phones, works for older users, consistent layout. Designs are usually made and tested as clickable prototypes (for
example in Figma) before building, which is cheaper than changing code later. """ + _VARIES
FACTS_FIX = """Website health: check if it opens fast on mobile data (Google PageSpeed Insights is a free check), shows properly on
phones, has HTTPS (the padlock), has working contact buttons, correct phone/address, and recent backups. Old plugins/themes that
are never updated are a common security risk. Make sure the business owns the domain and has the admin login. """ + _VARIES
FACTS_INSTA = """Instagram automation: Instagram's official API (Meta) allows a professional account to publish reels, reply to
comments and reply to DMs automatically, for example 'comment a keyword, get a DM'. Instagram limits automated DMs to people who
messaged or commented first and to a 24-hour window after their last message. Unofficial bots or follow/like tools break
Instagram's rules and risk the account. """ + _VARIES
FACTS_BOOK = """Booking/appointment systems: customers pick a free slot online, get a confirmation and a reminder; the business
sees the day's bookings in one place. Useful for clinics, salons, tuition, consultants, homestays. Decide: slot length, staff
calendars, cancellation rule, whether advance payment is taken. """ + _VARIES
FACTS_AIC = """AI content automation: AI tools can draft captions, scripts, post ideas and simple graphics, and a system can schedule
and post them automatically; a human should still set the rules (what to say, what never to say) and check quality. Fully
automated content without rules can repeat itself or make mistakes. """ + _VARIES
FACTS_CRM = """CRM (customer list system): one place for every enquiry and customer, their status (new, called, quoted, won, lost),
follow-up dates and notes, so no lead is forgotten when staff change. Can be a ready-made CRM or a simple custom one. """ + _VARIES
FACTS_BILL = """Billing and payment links: online invoices with GST details where needed, UPI QR / payment links sent on WhatsApp or
email, automatic receipts and a record of who has paid. Payment gateways charge a fee per transaction and need business KYC. """ + _VARIES
FACTS_DASH = """Dashboards: one screen showing the numbers the owner checks every day (sales, enquiries, stock, staff, branches),
pulled automatically from where the data already lives, viewable on the phone from anywhere (useful for owners abroad). """ + _VARIES
FACTS_QR = """QR menus and catalogues: a QR code on the table or shop counter opens the menu or product list on the customer's phone;
prices and items can be changed anytime without reprinting; can link to ordering or WhatsApp. """ + _VARIES
FACTS_CARE = """Domain, hosting, email and maintenance: the domain is the name (yourbusiness.com), hosting is where the site lives,
business email uses your domain (you@yourbusiness.com); all renew yearly or monthly. Keep the domain in the business's own name and
email, note the renewal dates, and keep backups. Maintenance means updates, backups, fixes and small changes over time. """ + _VARIES
FACTS_HACKS = ""   # not used on this account

# Real questions per topic (build each reel around ONE; the question is the first line and the on-screen title).
QUESTIONS = {
    "co": ["Instagram undallo, pinne website enthinu?", "Website cheyyunnathinu munpu ee 5 karyam theerumanikkanam", "Website-inte domain aarude perilaanu? (owner should own it)",
           "Website cost enthokke anusarichaanu maarunnathu? (pages, features, content: no numbers)", "Landing page vs full website: eathu venam?", "Website undaakkiyittum enquiry varunnillenkil? (clear call button, mobile view, speed)"],
    "shop": ["Online shop thudangaan enthokke venam?", "Own website aano Amazon/Flipkart aano?", "Payment gateway enthaanu? (fee per transaction, KYC)",
             "Delivery engane manage cheyyum?", "Home bakers / boutiques-nu online shop venamo?"],
    "pwa": ["PWA ennaal enthaanu? App-um website-um thammilulla vyathyaasam", "Play Store illaathe app pole install cheyyaamo?", "Ente business-nu app venamo PWA mathiyo?",
            "iPhone-il PWA work cheyyumo?"],
    "app": ["App undaakkiyaal customers install cheyyumo?", "App cheyyunnathinu munpu chodikkenda 5 chodyangal", "Play Store-il app idaan enthokke venam?",
            "App update cheythillenkil enthu sambhavikkum?"],
    "soft": ["Excel-il ninnu sontham software-ilekku eppol maaranam?", "Ready-made software vs custom software", "Software paranju kodukkunnathinu munpu process ezhuthi vekkuka",
             "Staff maariyaal business data nashtapedaathirikkaan"],
    "uiux": ["UI-um UX-um thammil enthaanu vyathyaasam?", "Nalla design ennaal colour maathramalla", "Ammachikkum use cheyyaan pattunna app: athaanu nalla UX",
             "Build cheyyunnathinu munpu Figma prototype enthinu?"],
    "fix": ["Ningalude website slow aano? 1 minute-il check cheyyaam (PageSpeed Insights)", "Website mobile-il shariyaayi kaanunnundo?", "Padlock (HTTPS) illatha website: problem enthaanu?",
            "Pazhaya developer poyi, login ningalude kayyil undo?", "Website update cheyyaathe ittaal enthu sambhavikkum?"],
    "insta": ["Comment cheythaal DM varunnathu engane? (keyword to DM)", "Instagram automation legal aano? (official API vs fake bots)", "Raathri vanna DM-nu aaru reply kodukkum?",
              "Ella divasavum reel idaan samayam illa: enthu cheyyum?", "Follow/like bots upayogichaal account pokumo?"],
    "book": ["Phone-il booking eduthu maduthu?", "Clinic-nu online appointment system engane work cheyyum?", "No-show kurakkaan reminder", "Salon / tuition-nu slot booking"],
    "aic": ["AI ezhuthiya content-il ithu sradhikkanam", "AI kondu ella divasavum post: engane?", "AI-ku rules kodukkaathe vittaal enthu sambhavikkum?"],
    "crm": ["Enquiry vannittu follow-up marannu poyo?", "Excel-il leads: enthaanu problem?", "Sales team-inte leads ellaam oru sthalathu"],
    "bill": ["Payment link WhatsApp-il ayakkunnathu engane?", "Aaru pay cheythu, aaru cheythilla: engane track cheyyum?", "GST invoice online aayi", "Payment gateway fee enthinaanu?"],
    "dash": ["Gulf-il irunnu naattile shop-inte sales kaanaan", "Ella branch-inteyum kanakku oru screen-il", "Daily owner nokkenda 5 numbers"],
    "qr": ["Menu card veendum print cheyyenda: QR menu", "QR menu-il ninnu WhatsApp order", "Shop-il QR catalogue engane?"],
    "care": ["Domain renew cheyyaan marannaal enthu sambhavikkum?", "Business email (you@yourbusiness.com) enthinu?", "Website backup undo?",
             "Domain developer-inte perilaano? Ithu check cheyyuka"],
}
HOOK_RULES = ("HOOK (most important, decides reach): the reel opens with ONE real question from REAL QUESTIONS, said as the very first line "
              "(no greeting, no 'hi', no name first) and the same words are the on-screen title. 6-9 words, names a specific business owner, fear or "
              "decision, with a number or a contrast where natural (e.g. 'Instagram undallo, pinne website enthinu?', 'Website cheyyum munpu ee 5 karyam', "
              "'App venamo PWA mathiyo? 15 second-il'). Then 2-3 fast, useful answers, then a punchline worth sending to a business-owner friend. "
              "Use the words people search: 'website', 'online shop', 'app', 'Instagram automation', 'Kerala' in the caption's first line (never a price).")

