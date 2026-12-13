// Digital Kada niche data (owner-approved 13 Dec 2026). Everything account-specific lives here; index.js is the engine.
// Rules: useful tech education for Malayali business owners anywhere (Kerala, Gulf/NRI, rest of India) so they ask us to build.
// Never prices, quotes, packages, offers, discounts or "free" (the guides are free information, never free work); never promised
// results (orders, sales, ranking, leads, followers); never client stories; never name or blame other companies/freelancers.
// Not offered: WhatsApp automation, AI chatbots, lead-capture systems, Sheets/Apps Script automation, AI voice bots, Google
// Business Profile, local SEO, social media management, ads. No owner quick-call number: the bot only collects the person's number.

export const BRAND = "digital.kada";
export const BRAND_NAME = "Digital Kada";
export const OWN_USERNAME = "digital.kada";
export const SHORT_ABOUT = "a small tech team from Kerala that builds websites, online shops, PWAs, apps, custom software and Instagram automation for business owners";

const ASK_END = ["Could you share a phone number so we can call you and understand your project?",
  "Would you prefer the call in Malayalam or English, and what time suits you best? (If you live outside India, please mention the country.)",
  "Thank you! 🙏 We'll call you soon."];
export const Q_END = ASK_END;
const Q_PROJECT = ["What does your business do, and where is it?", "What do you want to build: a website, online shop, app, software or something else?",
  "Do you have a website or app now, or is this new?", "When do you want it ready?"];
const VARIES = "Cost, timeline, pages, features and results vary by project: never state them as fixed, never a price, quote, package, discount, offer or 'free', never promise results. Teach what DECIDES them and that we explain on a call.";
const g = (opener, guide) => [opener, guide];
const T = (label, noun, shift, about, facts, qs, next, kws) => ({ label, noun, shift, about, facts: facts + " " + VARIES, qs, next, kws });

// "co" is the first topic (business websites). The engine uses "co" as its default topic.
export const CO = T("WEBSITE", "your website", 0,
  "helps business owners plan a website or landing page: what to decide first, who should own the domain and login, and what makes a site bring enquiries",
  "A website is the business's own address online, working 24/7; domain and hosting are separate from the design; a good small-business site needs a clear 'what we do', contact/location, mobile-friendly layout, fast loading and an easy way to enquire. A landing page is one focused page for one campaign. The business should own the domain and the admin login.",
  Q_PROJECT, ["Help me plan", "Website or landing page?", "What decides cost?"],
  { WEBSITE: g("Want our guide on what to decide before building a website?", ""), LANDING: g("Want our landing page checklist?", "") });

export const NEWT = {
  shop: T("ONLINE SHOP", "your online shop", 3, "helps sellers start an online shop: products, UPI payments, delivery, and own site vs marketplace",
    "An online shop needs product photos, stock, payment (UPI/cards through a payment gateway, which charges a fee per transaction and needs KYC), a delivery plan, a return policy and order notifications. Own site = own customers; marketplace = their traffic, their rules and commission.",
    ["What do you sell, and how many products roughly?", "Do you sell online now (Instagram, WhatsApp, a marketplace)?", "Who will manage orders and delivery?", "When do you want to start?"],
    ["Help me plan", "Own site or marketplace?", "Payments?"], { SHOP: g("Want our online shop starter guide?", "") }),
  pwa: T("PWA", "your PWA", 6, "explains PWAs (websites that install like apps) and helps decide between a PWA and a native app",
    "A PWA installs to the home screen from the browser, opens like an app, can work partly offline and send notifications (Android; iPhone supports install and, from iOS 16.4, web push for installed PWAs). No Play Store approval is needed and one build works on phone and computer. A native app may still be needed for heavy phone features.",
    Q_PROJECT, ["Help me plan", "App or PWA?", "Works on iPhone?"], { PWA: g("Want our simple PWA guide?", "") }),
  app: T("MOBILE APP", "your app", 9, "helps owners plan a mobile app: who will use it, store review, updates, and whether a PWA would do",
    "Android apps go on Google Play (one-time developer registration), iPhone apps on the App Store (yearly Apple developer membership); both stores review apps. Apps need updates for new phone versions.",
    Q_PROJECT, ["Help me plan", "Questions before an app", "App or PWA?"], { APP: g("Want our before-you-build-an-app checklist?", "") }),
  soft: T("CUSTOM SOFTWARE", "your software", 12, "helps businesses move from Excel and paper to software built around how they work",
    "Custom software / web apps are built around the business's own process (billing, stock, staff, jobs, orders). Start by writing the current process step by step, who uses it and which reports the owner needs. Ready-made tools are often enough for common needs; custom makes sense when the process is unique.",
    ["What does your business do?", "What do you track today, and where (Excel, paper, an app)?", "How many people will use it?", "What's the biggest headache you want solved?"],
    ["Help me plan", "Ready-made or custom?", "Where to start?"], { SOFTWARE: g("Want our custom software planning guide?", "") }),
  uiux: T("UI/UX DESIGN", "your design", 15, "explains UI/UX design and why easy-to-use screens matter",
    "UI is how screens look; UX is how easy it is to get the job done. Good UX: clear buttons, few steps, readable on small phones, works for older users. Designs are made and tested as clickable prototypes (e.g. Figma) before building, which is cheaper than changing code later.",
    ["Is this for an app, a website or software?", "Is it new or a redesign?", "Who are your users?", "When do you need it?"],
    ["Help me plan", "UI vs UX?", "Why a prototype?"], { DESIGN: g("Want our good design checklist?", "") }),
  fix: T("WEBSITE FIX", "your website", 18, "helps owners check and fix an existing website: speed, mobile view, HTTPS, access and updates",
    "Check speed on mobile data (Google PageSpeed Insights is a free check), mobile layout, HTTPS (the padlock), working contact buttons, correct details and backups. Old plugins/themes that are never updated are a common security risk. The business should own the domain and the admin login.",
    ["What's your website address?", "What's going wrong (slow, broken on mobile, not updated, lost access)?", "Do you have the admin login and domain account?", "How soon do you need it fixed?"],
    ["Check my site", "Lost access?", "Slow site?"], { FIX: g("Want our website health checklist?", "") }),
  insta: T("INSTAGRAM AUTOMATION", "your Instagram automation", 21, "explains official Instagram automation: comment-to-DM, replies at night and daily reels",
    "Instagram's official API (Meta) lets a professional account publish reels, reply to comments and reply to DMs automatically, e.g. 'comment a keyword, get a DM'. Automated DMs only go to people who messaged or commented first, within 24 hours of their last message. Unofficial follow/like bots break Instagram's rules and risk the account.",
    ["What's your business and your Instagram handle?", "What do you want automated: replies, comment-to-DM, posting reels?", "Roughly how many DMs/comments do you get?", "When do you want to start?"],
    ["Help me plan", "Is it safe?", "How does it work?"], { INSTA: g("Want our Instagram automation guide?", "") }),
  book: T("BOOKING SYSTEM", "your booking system", 24, "helps clinics, salons, tuition centres and consultants take bookings online",
    "Customers pick a free slot online, get a confirmation and a reminder; the business sees the day's bookings in one place. Decide slot length, staff calendars, cancellation rule and whether advance payment is taken.",
    ["What's your business (clinic, salon, tuition...)?", "How do people book today?", "How many staff or rooms take bookings?", "When do you want it running?"],
    ["Help me plan", "How it works", "Reminders?"], { BOOKING: g("Want our online booking guide?", "") }),
  aic: T("AI CONTENT", "your AI content automation", 27, "explains AI content automation: ideas, captions and scheduling with rules the owner sets",
    "AI can draft captions, scripts, post ideas and simple graphics, and a system can schedule and post them; a human sets the rules (what to say, what never to say) and checks quality. Without rules, content repeats or makes mistakes.",
    ["What's your business?", "Where do you post now, and how often?", "What takes most of your time in content?", "When do you want to start?"],
    ["Help me plan", "Is AI content safe?", "How much can be automated?"], { CONTENT: g("Want our AI content automation guide?", "") }),
  crm: T("CRM", "your customer list system", 30, "helps businesses keep every enquiry and follow-up in one place",
    "A CRM keeps every enquiry and customer with status (new, called, quoted, won, lost), follow-up dates and notes, so no lead is forgotten when staff change. Ready-made or a simple custom one.",
    ["What's your business?", "Where do you keep enquiries now?", "How many people in sales?", "When do you want it?"],
    ["Help me plan", "Ready-made or custom?", "What to track?"], { CRM: g("Want our customer list (CRM) guide?", "") }),
  bill: T("BILLING", "your billing system", 33, "helps businesses send online invoices and payment links and track who has paid",
    "Online invoices (with GST details where needed), UPI QR / payment links on WhatsApp or email, automatic receipts and a record of who paid. Payment gateways charge a fee per transaction and need business KYC.",
    ["What's your business?", "How do you bill today?", "Roughly how many bills a month?", "When do you want it?"],
    ["Help me plan", "Payment links?", "Who paid?"], { BILLING: g("Want our billing and payment link guide?", "") }),
  dash: T("DASHBOARD", "your business dashboard", 36, "helps owners see daily business numbers on one phone screen, even from abroad",
    "A dashboard shows the numbers the owner checks every day (sales, enquiries, stock, staff, branches), pulled automatically from where the data already lives, viewable on the phone from anywhere.",
    ["What's your business, and how many branches?", "Where is your data now (billing software, Excel, an app)?", "Which numbers do you check daily?", "When do you want it?"],
    ["Help me plan", "Which numbers?", "From abroad?"], { DASHBOARD: g("Want our business dashboard guide?", "") }),
  qr: T("QR MENU", "your QR menu", 39, "helps restaurants and shops use QR menus and catalogues",
    "A QR code on the table or counter opens the menu or product list on the customer's phone; items can be changed anytime without reprinting; it can link to ordering or WhatsApp.",
    ["What's your business (restaurant, cafe, shop...)?", "How many items roughly?", "Do you want ordering from it, or just the menu?", "When do you want it?"],
    ["Help me plan", "Ordering from QR?", "Change items?"], { MENU: g("Want our QR menu guide?", "") }),
  care: T("DOMAIN & HOSTING", "your domain and hosting", 42, "explains domain, hosting, business email, backups and maintenance",
    "The domain is the name (yourbusiness.com), hosting is where the site lives, business email uses your domain; all renew yearly or monthly. Keep the domain in the business's own name and email, note renewal dates, keep backups. Maintenance = updates, backups, fixes and small changes.",
    ["What's your website address (if any)?", "What do you need: domain, hosting, business email or maintenance?", "Do you have access to your domain account?", "When do you need it?"],
    ["Help me plan", "Business email?", "Renewals?"], { DOMAIN: g("Want our domain, hosting and email guide?", "") }),
};

export const REEL_SHARE = { co: 0.12, shop: 0.09, insta: 0.09, pwa: 0.06, app: 0.07, soft: 0.07, uiux: 0.06, fix: 0.07,
  book: 0.07, aic: 0.05, crm: 0.05, bill: 0.05, dash: 0.04, qr: 0.05, care: 0.06 };   // = factory/topics.py SHARE, sum 1.0

export const SOURCES = {};

export const TOPIC_WORDS = [
  ["insta", /instagram|insta\b|reels?|comment\s*to\s*dm|auto\s*-?\s*(reply|dm)|ഇൻസ്റ്റ/i],
  ["pwa", /\bpwa\b|progressive\s*web/i],
  ["app", /\bapp\b|android|ios|iphone|play\s*store|app\s*store|ആപ്പ്/i],
  ["shop", /online\s*shop|e-?\s*commerce|online\s*store|sell\s*online|ഷോപ്പ്/i],
  ["book", /booking|appointment|slot|reservation|ബുക്കിംഗ്/i],
  ["aic", /ai\s*content|content\s*automation|captions?|posts?\s*daily|ai\s*post/i],
  ["crm", /\bcrm\b|follow\s*-?\s*up|leads?\s*(list|track)|enquir(y|ies)\s*(list|track)/i],
  ["bill", /billing|invoice|payment\s*link|upi|gst\s*bill|receipt/i],
  ["dash", /dashboard|reports?|analytics|branches/i],
  ["qr", /qr|menu\s*card|digital\s*menu|catalogue|catalog/i],
  ["care", /domain|hosting|business\s*email|renew|backup|maintenance|ഡൊമെയ്ൻ/i],
  ["uiux", /ui|ux|design|figma|prototype|redesign/i],
  ["fix", /slow|broken|not\s*working|hack|fix|https|padlock|lost\s*(access|login)/i],
  ["soft", /software|excel|custom|erp|inventory|stock|web\s*app|സോഫ്റ്റ്‌വെയർ/i],
  ["co", /website|landing\s*page|site|വെബ്സൈറ്റ്/i],
];
export const TOPIC_MENU = ["Website", "Online shop", "Instagram automation", "App / PWA", "Custom software", "UI/UX design", "Fix my website", "Booking system", "AI content", "CRM", "Billing & payments", "Dashboard", "QR menu"];   // max 13 quick replies; domain & hosting still reached by typing
export const TOPIC_MENU_MAP = { website: "co", "online shop": "shop", "instagram automation": "insta", "app / pwa": "pwa", "custom software": "soft", "ui/ux design": "uiux", "fix my website": "fix", "booking system": "book", "ai content": "aic", crm: "crm", "billing & payments": "bill", dashboard: "dash", "qr menu": "qr", "domain & hosting": "care", "mobile app": "app" };
export const TOPIC_LIST = "business websites and landing pages, online shops, PWAs and mobile apps, custom software, UI/UX design, fixing old or slow websites, Instagram automation, booking systems, AI content automation, CRM, billing and payment links, dashboards, QR menus, and domain/hosting/email";

export const KW_ML = [[/വെബ്\s*സൈറ്റ്/, "WEBSITE"], [/ഷോപ്പ്/, "SHOP"], [/ആപ്പ്/, "APP"], [/സോഫ്റ്റ്\s*‌?വെയർ/, "SOFTWARE"],
  [/ഡിസൈൻ/, "DESIGN"], [/ഇൻസ്റ്റ/, "INSTA"], [/ബുക്കിംഗ്/, "BOOKING"], [/കണ്ടന്റ്/, "CONTENT"], [/ബില്ലിംഗ്/, "BILLING"],
  [/ഡാഷ്\s*ബോർഡ്/, "DASHBOARD"], [/മെനു/, "MENU"], [/ഡൊമെയ്ൻ/, "DOMAIN"], [/ലാൻഡിംഗ്/, "LANDING"],
  [/web\s*-?\s*site/i, "WEBSITE"], [/dash\s*-?\s*board/i, "DASHBOARD"]];
export const KW_NOFUZZ = new Set(["APP", "PWA", "CRM", "FIX", "MENU", "SHOP"]);
export const KW_UPPER_IN_LONG = new Set(["WEBSITE", "LANDING", "SHOP", "PWA", "APP", "SOFTWARE", "DESIGN", "FIX", "INSTA", "BOOKING", "CONTENT", "CRM", "BILLING", "DASHBOARD", "MENU", "DOMAIN"]);

// Guides sent by DM when someone comments a keyword. Genuinely useful (owner, 11 Dec), each under ~950 characters.
export const GUIDE_OVERRIDE = {
WEBSITE: `Here you go! Before you build a website, decide:

🎯 The goal: calls, WhatsApp enquiries, bookings or sales? Build the site around that one action
👥 Who your customer is and what they search for
📄 Pages you really need (often: Home, Services, About, Contact)
✍️ Who writes the text and gives photos (this delays most sites)
🔑 The domain and admin login must be in YOUR name and email, not the developer's
📱 Mobile first: most visitors come from phones
⚡ It must open fast on mobile data
🔄 Who updates it after launch

💡 What decides the cost: number of pages, features (booking, shop, login), content work and ongoing support. We explain it on a call.

What does your business do, and where is it?`,
LANDING: `Here you go! Landing page checklist:

🎯 One page, one offer, one goal
🪝 A headline that says the benefit in one line
✅ 3 to 5 points on why to choose you
📸 Real photos of your work or place
🔘 ONE clear button (Call, WhatsApp or Book) repeated top and bottom
❓ Answer the top 3 questions people ask you
📱 Check it on a phone before running ads to it
📊 Track how many people clicked the button

💡 Website vs landing page: a website explains your whole business; a landing page sells one thing.

What will your landing page be for?`,
SHOP: `Here you go! Online shop starter guide:

📸 Clear product photos on a plain background
🏷 Name, size/variant and stock for every product
💳 Payments: UPI and cards through a payment gateway (it takes a small fee per order and needs your business KYC)
🚚 Delivery: who packs, which courier, delivery areas, delivery time
↩️ A simple return/refund rule, written on the site
🔔 Order alerts to your phone so no order is missed
🧾 Bills and order records in one place

🤔 Own site or marketplace? Marketplace: their customers, their rules and commission. Own site: your customers and your brand. Many start with both.

What do you sell, and how many products roughly?`,
PWA: `Here you go! PWA in simple words:

📱 A PWA is a website that installs on the phone like an app
🏠 It sits on the home screen with your icon
🚫 No Play Store / App Store approval needed
💻 One build works on phones and computers
📶 Can work partly offline and send notifications (Android; iPhone from iOS 16.4 for installed PWAs)
🔄 Updates reach everyone instantly, no app update needed

🤔 PWA or app? If customers just need to see, order, book or check something, a PWA is usually enough. A full app makes sense for heavy phone features.

What do you want your customers to do with it?`,
APP: `Here you go! Before you build an app, ask:

👥 Who will install it, and why would they open it again?
🎯 What's the ONE main job of the app?
🤔 Could a website or PWA do the same job?
🤖 Android, iPhone or both?
🏪 Play Store needs a developer account; App Store needs an Apple developer membership; both review your app
🔄 Apps need updates for new phone versions: plan who maintains it
🔐 Where the app's data is stored and who owns it

💡 What decides the cost: platforms, number of screens, logins, payments, admin panel and maintenance.

What's the app idea, and who is it for?`,
SOFTWARE: `Here you go! Planning custom software:

📝 Write your current process step by step (enquiry → order → bill → delivery...)
👥 List who uses it: owner, staff, customers
📊 List the reports you want every day/week
🧩 Check if a ready-made tool already does 80% of it
🛠 Go custom when your way of working is unique
🔐 Data must belong to your business, with backups
🚀 Start with the most painful part first, then add more

💡 Moving from Excel makes sense when many people edit the same file, data gets lost, or reports take hours.

What do you track today, and where?`,
DESIGN: `Here you go! Good design checklist:

👁 UI = how it looks. UX = how easy it is to finish the job
👆 Big, clear buttons; one main action per screen
🔢 Fewer steps to order, book or pay
🔤 Text readable on a small phone
👵 The "mother test": can someone non-technical use it without help?
🎨 Same colours, fonts and layout on every screen
🧪 Make a clickable prototype first (e.g. Figma) and test with real users: changing a design is easier than changing code

Is this for an app, a website or software?`,
FIX: `Here you go! Website health checklist:

⚡ Speed: test your link on Google PageSpeed Insights (free)
📱 Mobile: open it on a phone; nothing should be cut or tiny
🔒 HTTPS: is there a padlock next to your address?
📞 Do the call, WhatsApp and form buttons actually work?
📍 Are phone, address and timings correct?
🔄 Are plugins/themes updated? Old ones are a common security risk
💾 Is there a recent backup?
🔑 Do YOU have the domain account and admin login?

If the developer has left and you don't have the login, recover access first.

What's your website address, and what's going wrong?`,
INSTA: `Here you go! Instagram automation guide:

💬 Comment-to-DM: people comment a keyword and get your guide or price list by DM automatically
🌙 Night replies: the first reply goes instantly, even at 2 am
🎬 Scheduled reels: posting runs on a schedule
📋 Every DM can be saved as a lead for follow-up
✅ Only Instagram's official system (Meta API) is safe
⚠️ Instagram only allows automated DMs to people who messaged or commented first, within 24 hours
🚫 Follow/like bots and unofficial tools break the rules and can get the account blocked

Need: a professional (business/creator) Instagram account.

What's your business, and what do you want automated?`,
BOOKING: `Here you go! Online booking system guide:

📅 Customers see free slots and book themselves
✅ Instant confirmation, and a reminder before the visit (fewer no-shows)
👩‍⚕️ Separate calendars per doctor, staff or room
🗂 Today's bookings on one screen
⏱ Decide the slot length for each service
↩️ Write a clear cancellation/reschedule rule
💳 Decide if you take an advance payment

Works well for clinics, salons, tuition centres, consultants and homestays.

What's your business, and how do people book today?`,
CONTENT: `Here you go! AI content automation guide:

💡 AI drafts post ideas, captions and scripts from your topics
🗓 A system can schedule and post them automatically
📏 YOU set the rules: what to say, tone, words to avoid, claims never to make
👀 Someone still checks quality now and then
🔁 Without rules, AI repeats itself and can make mistakes
📊 Track which posts bring enquiries, and make more of those

Good for busy owners who know their business but have no time to post daily.

Where do you post now, and how often?`,
CRM: `Here you go! Customer list (CRM) guide:

📥 Every enquiry goes into one list: Instagram, calls, walk-ins
🏷 Each has a status: New, Called, Quoted, Won, Lost
📅 Every lead has a next follow-up date
🔔 Reminders so no follow-up is forgotten
👥 The whole team sees the same list
🔐 When staff leave, customer history stays with the business
📊 See which source brings the most customers

Start simple: even a basic list beats leads lost in phone chats.

Where do you keep enquiries today?`,
BILLING: `Here you go! Billing and payment link guide:

🧾 Online invoices, with GST details where needed
🔗 Payment links / UPI QR sent on WhatsApp or email
✅ Receipts go automatically when someone pays
📋 A list of who has paid and who hasn't
🔔 Reminders for pending payments
💳 Payment gateways take a small fee per transaction and need business KYC: ask before choosing one

How do you bill today, and roughly how many bills a month?`,
DASHBOARD: `Here you go! Business dashboard guide:

📊 One phone screen with the numbers you check daily
💰 Sales, enquiries, stock, expenses, branch-wise
🌍 Check from anywhere, including from the Gulf
🔄 Numbers come in automatically from your billing or records
🚦 Highlights what needs attention (low stock, a branch behind)
🔢 Start with 5 numbers you really look at

Where is your data today: billing software, Excel or an app?`,
MENU: `Here you go! QR menu guide:

📱 Customers scan the QR on the table and see the menu on their phone
✏️ Change items anytime: no reprinting
📸 Add photos so people choose faster
🛒 Optional: order from the menu, or a WhatsApp order button
🌐 Can show Malayalam and English
🖨 Print the QR big and clear, and test it before placing it

Works for restaurants, cafes, bakeries and shops (as a QR catalogue).

What's your business, and roughly how many items?`,
DOMAIN: `Here you go! Domain, hosting and email guide:

🌐 Domain = your name online (yourbusiness.com); it renews every year
🖥 Hosting = where your website lives
📧 Business email = you@yourbusiness.com: looks trustworthy and stays with the business when staff change
🔑 Keep the domain in YOUR name and email, not the developer's
📅 Note renewal dates: a missed renewal takes the site and email down
💾 Keep regular backups
🛠 Maintenance = updates, fixes and small changes over time

What do you need: domain, hosting, email or maintenance?`,
};
