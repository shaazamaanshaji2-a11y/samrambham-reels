"""Captions in three languages (Malayalam, English, Manglish), written for Instagram search.
Instagram reads caption words to decide what a post is about and when to show it in search, so each caption names the
topic people actually type ("company registration Kerala", "private limited company", "LLP", "OPC", "company name",
"annual filing", "documents") in all three ways Malayalis search. Hashtags: at most 5 (Instagram's limit since Dec 2025).
A script may carry its own cap_ml / cap_en / cap_mg (written by the refill task); otherwise the topic text below is used.
No prices anywhere; facts only from the checked list in bank/batch01.py."""
import zlib, re

TOPIC = {
    'WEBSITE': dict(ml='വെബ്സൈറ്റ് ചെയ്യും മുമ്പ്: ലക്ഷ്യം, കസ്റ്റമർ, പേജുകൾ, ആര് അപ്ഡേറ്റ് ചെയ്യും, ഡൊമെയ്ൻ ആരുടെ പേരിൽ. ഇതൊക്കെ ആദ്യം തീരുമാനിക്കൂ.', en='Planning a website for your business in Kerala? Decide the goal, the customer, the pages and who owns the domain and login before you build.', mg='Website cheyyum munpu goal, customer, pages, domain aarude perilaanu ennu theerumaanikku.'),
    'LANDING': dict(ml='ഒരു ഓഫറിനോ ക്യാമ്പയിനോ വേണ്ടി ഒരു പേജ്: അതാണ് ലാൻഡിംഗ് പേജ്. ഒരു ലക്ഷ്യം, ഒരു ബട്ടൺ.', en='A landing page is one focused page for one campaign: one goal, one clear button. Website vs landing page, explained simply.', mg='Landing page ennaal oru campaign-nu oru page. Oru goal, oru button.'),
    'SHOP': dict(ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ: ഫോട്ടോ, സ്റ്റോക്ക്, യുപിഐ പേയ്മെന്റ്, ഡെലിവറി, റിട്ടേൺ റൂൾ. സ്വന്തം സൈറ്റ് വേണോ മാർക്കറ്റ്പ്ലേസ് വേണോ എന്നും അറിയാം.', en='Starting an online shop in Kerala? Product photos, stock, UPI payments, delivery and returns, and own website vs marketplace explained.', mg='Online shop thudangaan photo, stock, UPI payment, delivery, return rule. Own site aano marketplace aano ennum ariyaam.'),
    'PWA': dict(ml='പിഡബ്ല്യുഎ: ഫോണിൽ ആപ്പ് പോലെ ഇൻസ്റ്റാൾ ചെയ്യാവുന്ന വെബ്സൈറ്റ്. പ്ലേ സ്റ്റോർ വേണ്ട, ഒരു ബിൽഡ് ഫോണിലും കമ്പ്യൂട്ടറിലും.', en='What is a PWA? A website that installs on the phone like an app, with no Play Store needed. App vs PWA for small businesses.', mg='PWA ennaal phone-il app pole install cheyyaavunna website. Play Store venda.'),
    'APP': dict(ml='ആപ്പ് ചെയ്യും മുമ്പ്: ആര് ഉപയോഗിക്കും, എന്തിന്, പ്ലേ സ്റ്റോർ റിവ്യൂ, അപ്ഡേറ്റ്. ഇതൊക്കെ ആദ്യം അറിയണം.', en='Planning a mobile app for your business? Who will use it, Play Store and App Store review, and why apps need updates.', mg='App cheyyum munpu aaru use cheyyum, enthinu, Play Store review, update ellaam ariyanam.'),
    'SOFTWARE': dict(ml='എക്സലിൽ നിന്ന് സ്വന്തം സോഫ്റ്റ്\u200cവെയറിലേക്ക് എപ്പോൾ? റെഡിമെയ്ഡ് വേണോ കസ്റ്റം വേണോ? പ്രോസസ് ആദ്യം എഴുതൂ.', en='Custom software or ready-made? When to move from Excel to your own web app, and why you write the process down first.', mg='Excel-il ninnu sontham software-ilekku eppol? Ready-made aano custom aano?'),
    'DESIGN': dict(ml='യുഐ കാണാൻ, യുഎക്സ് ഉപയോഗിക്കാൻ. ആർക്കും എളുപ്പം ഉപയോഗിക്കാവുന്ന ആപ്പും വെബ്സൈറ്റും എങ്ങനെ?', en='UI vs UX design explained: easy-to-use apps and websites, prototypes before code, and the "mother test".', mg='UI kaanaan, UX use cheyyaan. Ellaarkkum easy aaya app engane?'),
    'FIX': dict(ml='വെബ്സൈറ്റ് സ്ലോ ആണോ, മൊബൈലിൽ ശരിയാണോ, പാഡ്\u200cലോക്ക് ഉണ്ടോ, ലോഗിൻ കയ്യിലുണ്ടോ? ഒരു ഹെൽത്ത് ചെക്ക്.', en='Is your website slow, broken on mobile, missing HTTPS, or is the login with an old developer? A simple website health check.', mg='Website slow aano, mobile-il shari aano, login kayyil undo? Oru health check.'),
    'INSTA': dict(ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷൻ: കമന്റിന് ഡിഎം, രാത്രിയും മറുപടി, ദിവസവും റീൽ. ഒഫീഷ്യൽ രീതിയിൽ മാത്രം.', en='Instagram automation for businesses: comment-to-DM, replies at night, daily reels, done the official way, never with risky bots.', mg='Instagram automation: comment-nu DM, raathriyum reply, daily reel. Official reethiyil maathram.'),
    'BOOKING': dict(ml='ഓൺലൈൻ അപ്പോയിന്റ്മെന്റ്: കസ്റ്റമർ തന്നെ സ്ലോട്ട് എടുക്കും, റിമൈൻഡർ പോകും, അന്നത്തെ ലിസ്റ്റ് ഒരിടത്ത്.', en='Online booking system for clinics, salons and tuition centres: customers pick a slot, get reminders, you see the day in one place.', mg='Online booking: customer thanne slot edukkum, reminder pokum, list oru idathu.'),
    'CONTENT': dict(ml='എഐ കൊണ്ട് കണ്ടന്റ്: ഐഡിയ, ക്യാപ്ഷൻ, ഷെഡ്യൂൾ. പക്ഷേ നിയമം നിങ്ങൾ വെക്കണം.', en='AI content automation for businesses: ideas, captions and scheduling done automatically, with rules you set.', mg='AI kondu content: idea, caption, schedule. Pakshe rules ningal vekkanam.'),
    'CRM': dict(ml='എല്ലാ എൻക്വയറിയും ഒരു ലിസ്റ്റിൽ, ഫോളോ അപ്പ് തീയതിയോടെ. സ്റ്റാഫ് മാറിയാലും കസ്റ്റമർ ഹിസ്റ്ററി ബിസിനസിന്റെ കയ്യിൽ.', en='A simple CRM for small businesses: every enquiry in one list with follow-up dates, so no lead is forgotten.', mg='Ella enquiry-um oru list-il, follow-up date-ode. Staff maariyaalum data business-inte kayyil.'),
    'BILLING': dict(ml='പേയ്മെന്റ് ലിങ്ക്, ഓൺലൈൻ ഇൻവോയ്സ്, രസീത്, ആര് ബാക്കി എന്ന ലിസ്റ്റ്. കണക്ക് ഓർമ്മയിൽ വേണ്ട.', en='Online billing and UPI payment links on WhatsApp: invoices, receipts and a list of who still has to pay.', mg='Payment link, online invoice, receipt, aaru baakki ennu list.'),
    'DASHBOARD': dict(ml='ഇന്നത്തെ സെയിൽസ്, സ്റ്റോക്ക്, എൻക്വയറി: എല്ലാം ഫോണിൽ ഒരു സ്ക്രീനിൽ. ഗൾഫിൽ ഇരുന്നും കാണാം.', en='A business dashboard on your phone: daily sales, stock and enquiries on one screen, even from abroad.', mg='Sales, stock, enquiry ellaam phone-il oru screen-il. Gulf-il irunnum kaanaam.'),
    'MENU': dict(ml='ക്യൂആർ മെനു: ടേബിളിൽ ഒരു കോഡ്, ഫോണിൽ മെനു. ഐറ്റം മാറുമ്പോൾ പ്രിന്റ് വേണ്ട.', en='QR menus and catalogues for restaurants and shops: scan, see the menu, order, and update items without reprinting.', mg='QR menu: table-il oru code, phone-il menu. Print venda.'),
    'DOMAIN': dict(ml='ഡൊമെയ്ൻ, ഹോസ്റ്റിംഗ്, ബിസിനസ് ഇമെയിൽ, ബാക്കപ്പ്: പുതുക്കുന്ന തീയതി മറക്കരുത്, ഡൊമെയ്ൻ നിങ്ങളുടെ പേരിൽ വേണം.', en='Domain, hosting, business email and backups explained: keep the domain in your name and never miss a renewal.', mg='Domain, hosting, business email, backup. Domain ningalude perilaakanam.'),
}
SEGMENT = {
    'agency': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For agencies.', mg='Ingane oru business nadathunnavarkku.'),
    'app_owner': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For app owners.', mg='Ingane oru business nadathunnavarkku.'),
    'bakery': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For bakeries.', mg='Ingane oru business nadathunnavarkku.'),
    'boutique': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For boutiques.', mg='Ingane oru business nadathunnavarkku.'),
    'busy_owner': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For busy business owners.', mg='Ingane oru business nadathunnavarkku.'),
    'cafe': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For cafes.', mg='Ingane oru business nadathunnavarkku.'),
    'clinic': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For clinics and doctors.', mg='Ingane oru business nadathunnavarkku.'),
    'coach': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For coaches and trainers.', mg='Ingane oru business nadathunnavarkku.'),
    'consultant': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For consultants.', mg='Ingane oru business nadathunnavarkku.'),
    'creator_business': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For creator businesses.', mg='Ingane oru business nadathunnavarkku.'),
    'delivery_business': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For delivery businesses.', mg='Ingane oru business nadathunnavarkku.'),
    'domain_lost': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For owners who lost access to their domain.', mg='Ingane oru business nadathunnavarkku.'),
    'education_agent': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For education agents.', mg='Ingane oru business nadathunnavarkku.'),
    'email_problem': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For businesses still on personal email.', mg='Ingane oru business nadathunnavarkku.'),
    'freelancer': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For freelancers.', mg='Ingane oru business nadathunnavarkku.'),
    'hacked_worry': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For owners worried about website security.', mg='Ingane oru business nadathunnavarkku.'),
    'handmade_seller': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For handmade product sellers.', mg='Ingane oru business nadathunnavarkku.'),
    'home_baker': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For home bakers.', mg='Ingane oru business nadathunnavarkku.'),
    'homestay': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For homestays.', mg='Ingane oru business nadathunnavarkku.'),
    'institute': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For institutes and tuition centres.', mg='Ingane oru business nadathunnavarkku.'),
    'manufacturer': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For manufacturers.', mg='Ingane oru business nadathunnavarkku.'),
    'multi_branch': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For businesses with many branches.', mg='Ingane oru business nadathunnavarkku.'),
    'new_business': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For new businesses.', mg='Ingane oru business nadathunnavarkku.'),
    'no_mobile_view': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For sites that break on mobile.', mg='Ingane oru business nadathunnavarkku.'),
    'nobody_updates': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For websites nobody updates.', mg='Ingane oru business nadathunnavarkku.'),
    'nri_business': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For NRIs running a business back home.', mg='Ingane oru business nadathunnavarkku.'),
    'nri_seller': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For NRIs selling online.', mg='Ingane oru business nadathunnavarkku.'),
    'old_website': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For businesses with an old website.', mg='Ingane oru business nadathunnavarkku.'),
    'owner_abroad': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For owners abroad.', mg='Ingane oru business nadathunnavarkku.'),
    'product_team': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For product teams.', mg='Ingane oru business nadathunnavarkku.'),
    'real_estate': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For real estate businesses.', mg='Ingane oru business nadathunnavarkku.'),
    'restaurant': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For restaurants and cafes.', mg='Ingane oru business nadathunnavarkku.'),
    'sales_team': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For sales teams.', mg='Ingane oru business nadathunnavarkku.'),
    'salon': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For salons.', mg='Ingane oru business nadathunnavarkku.'),
    'service_business': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For service businesses.', mg='Ingane oru business nadathunnavarkku.'),
    'shop_owner': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For shop owners.', mg='Ingane oru business nadathunnavarkku.'),
    'slow_website': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For slow websites.', mg='Ingane oru business nadathunnavarkku.'),
    'small_shop': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For small shops.', mg='Ingane oru business nadathunnavarkku.'),
    'spices_export': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For spice and food sellers.', mg='Ingane oru business nadathunnavarkku.'),
    'startup': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For startups.', mg='Ingane oru business nadathunnavarkku.'),
    'startup_founder': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For startup founders.', mg='Ingane oru business nadathunnavarkku.'),
    'supermarket': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For supermarkets.', mg='Ingane oru business nadathunnavarkku.'),
    'trader': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For traders.', mg='Ingane oru business nadathunnavarkku.'),
    'tuition': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For tuition centres.', mg='Ingane oru business nadathunnavarkku.'),
    'website_owner': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For website owners.', mg='Ingane oru business nadathunnavarkku.'),
    'wholesale': dict(ml='ഇങ്ങനെ ഒരു ബിസിനസ് നടത്തുന്നവർക്ക്.', en='For wholesalers.', mg='Ingane oru business nadathunnavarkku.'),
}
# 26 Nov review (GROWTH_PLAN rule 3: 134k reach, ~6 keyword comments): ONE keyword per caption and the concrete thing
# they get. The post's own unique keyword still works in the worker (kwmap) but is no longer shown.
CTA = dict(ml="{base} എന്ന് കമന്റ് ചെയ്യൂ 👇 {promise_ml} DM-ൽ അയച്ചുതരാം",
           en="Comment {base} 👇 and we'll DM you {promise_en}",
           mg="{base} ennu comment cheyyu 👇 {promise_mg} DM-il ayachu tharaam")
EARLY = "💬 Comment {base} 👇"
SEND_ML = "ബിസിനസ് നടത്തുന്ന ഒരു കൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ 📤"
PROMISE_EN = {'WEBSITE': 'the website planning guide', 'LANDING': 'the landing page checklist', 'SHOP': 'the online shop starter guide', 'PWA': 'the simple PWA guide', 'APP': 'the before-you-build-an-app checklist', 'SOFTWARE': 'the custom software planning guide', 'DESIGN': 'the good design checklist', 'FIX': 'the website health checklist', 'INSTA': 'the Instagram automation guide', 'BOOKING': 'the online booking guide', 'CONTENT': 'the AI content automation guide', 'CRM': 'the customer list (CRM) guide', 'BILLING': 'the billing and payment link guide', 'DASHBOARD': 'the business dashboard guide', 'MENU': 'the QR menu guide', 'DOMAIN': 'the domain, hosting and email guide'}

def _promise_ml(s):
    sub = (s.get("cta") or ("", ""))[1] or ""
    sub = sub.replace("എന്ന് കമന്റ് ചെയ്യൂ", "").replace("\n", " ").strip()
    for tail in ("അയച്ചുതരാം", "ഞങ്ങൾ പറഞ്ഞുതരാം"): sub = sub.removesuffix(tail).strip()   # START promise ends "ഞങ്ങൾ പറഞ്ഞുതരാം": avoid "... പറഞ്ഞുതരാം DM-ൽ അയച്ചുതരാം"
    return sub or "ഗൈഡ്"
# hashtags: 1 core + 1 local + 1 topic + 1 segment + 1 rotating (5 total, Instagram's cap)
H_LOCAL = ["#kerala", "#kochi", "#keralabusiness", "#malayali", "#keralastartup"]
H_TOPIC = {'WEBSITE': ['#website', '#webdesign', '#websitedesign'], 'LANDING': ['#landingpage', '#webdesign', '#website'], 'SHOP': ['#onlineshop', '#ecommerce', '#onlinestore'], 'PWA': ['#pwa', '#webapp', '#progressivewebapp'], 'APP': ['#appdevelopment', '#mobileapp', '#android'], 'SOFTWARE': ['#customsoftware', '#webapp', '#softwaredevelopment'], 'DESIGN': ['#uiux', '#uxdesign', '#uidesign'], 'FIX': ['#website', '#webdesign', '#websitedesign'], 'INSTA': ['#instagramautomation', '#automation', '#instagrammarketing'], 'BOOKING': ['#onlinebooking', '#appointment', '#bookingsystem'], 'CONTENT': ['#aicontent', '#automation', '#ai'], 'CRM': ['#crm', '#salesprocess', '#leads'], 'BILLING': ['#billing', '#upi', '#invoice'], 'DASHBOARD': ['#dashboard', '#businessdashboard', '#data'], 'MENU': ['#qrmenu', '#digitalmenu', '#restaurant'], 'DOMAIN': ['#domain', '#webhosting', '#businessemail']}
H_SEG = {}
CORE = {"co": "#digitalkada"}
H_EXTRA_T = {}
H_EXTRA = ["#smallbusiness", "#keralabusiness", "#webdevelopment", "#digitalbusiness", "#businessowner"]

def _pick(xs, key): return xs[zlib.crc32(key.encode()) % len(xs)]

def hashtags(item_id, base, segment, topic="co"):
    extra = H_EXTRA_T.get(topic, H_EXTRA)
    tags = [CORE.get(topic, CORE["co"]), _pick(H_LOCAL, item_id + "l"), _pick(H_TOPIC.get(base, extra), item_id + "t"), H_SEG.get(segment, "#keralabusiness")]
    tags = list(dict.fromkeys(tags))
    for x in [_pick(extra, item_id + "x")] + extra + H_EXTRA:
        if len(tags) >= 5: break
        if x not in tags: tags.append(x)
    return " ".join(tags[:5])

# 10 Dec (owner): reels that state rules point people to the official source so they can check and learn more
OFFICIAL = {}

def caption(s, head):
    """s: script (needs id, segment, base, kw; optional cap_ml/cap_en/cap_mg). head: the first line people see (hook)."""
    base, kw, seg = s["base"], s["kw"], s.get("segment", "")
    t, g = TOPIC.get(base, TOPIC["WEBSITE"]), SEGMENT.get(seg, {})
    tags = hashtags(s["id"], base, seg, s.get("topic") or "co")
    def build(with_seg):
        # 27 Nov weekly review: reels show only the first caption line or two, and viewers leave at ~6 s, before the end card.
        # So the one keyword sits right under the hook, and a send-to-a-friend ask (sends drive non-follower reach) follows the ml text.
        parts = [head.strip() + "\n" + EARLY.format(base=base)]
        for lang in ("ml", "en", "mg"):
            own = s.get("cap_" + lang)
            para = own or t[lang]
            if g and (with_seg or not own):   # topic text always had the segment; custom text gets it on its own line
                para += ("\n" if own else " ") + g[lang]
            if lang == "ml": para += "\n" + SEND_ML
            parts.append(para + "\n" + CTA[lang].format(base=base, promise_ml=_promise_ml(s), promise_en=PROMISE_EN.get(base, "our guide"), promise_mg=PROMISE_EN.get(base, "guide").removeprefix("the ")))
        return "\n\n".join(parts + [tags])
    out = build(True)
    if len(out) > 2200: out = build(False)   # too long: drop the segment line from custom captions, never the CTA / hashtags
    if len(out) > 2200:                       # still too long: shorten the opening line, keep the end intact
        cut = len(out) - 2200 + 1
        out = out[:max(0, len(head.strip()) - cut)] + "…" + out[len(head.strip()):]
    assert out.count("#") <= 5 and len(out) <= 2200, s["id"]
    return out
