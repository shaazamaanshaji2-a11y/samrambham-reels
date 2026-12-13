# app: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd006', 'startup_founder', 'A', 'cafe', 'ആപ്പ് വേണോ, വെബ്സൈറ്റ് മതിയോ?', [('A', 'wide', 'റോഷാ, ആപ്പ് ഉണ്ടാക്കിയാലും കസ്റ്റമർ ഇൻസ്റ്റാൾ ചെയ്യുമോ എന്ന് സംശയം.'), ('V', 'V', 'ആൽവിനേ, ആപ്പ് ഇൻസ്റ്റാൾ ചെയ്യുന്നത് വെറും അധ്വാനമാണ്, ഓൺലൈൻ ഷോപ്പിങ്ങിന്.'), ('A', 'A', 'ഇൻസ്റ്റാൾ ചെയ്യാതെ തന്നെ ഉപയോഗിക്കാൻ പറ്റുന്ന PWA മതിയാകും.'), ('V', 'wide', 'ആപ്പ് ഇല്ലാതെതന്നെ ബിസിനസ് സ്റ്റാർട് ചെയ്യാം, PWA മതി.')],
 'ആപ്പ് ഇല്ലാതെതന്നെ\nബിസിനസ് തുടങ്ങാം', topics.CTAS['app'][0], theme='faq',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ ആപ്പ് വേണോ എന്ന് ചോദിക്കാറുണ്ട്. പലരും PWA (Progressive Web App) എന്നതിനെക്കുറിച്ച് അറിയില്ല. ഇൻസ്റ്റാൾ ചെയ്യാതെ തന്നെ ഉപയോഗിക്കാൻ പറ്റുന്ന ടെക്നോളജിയാണത്. നിങ്ങളുടെ ബിസിനസിന് ആപ്പ് വേണോ, PWA മതിയോ?',
 cap_en='Many business owners ask if they need an app. A PWA lets users access your service without installing anything. It is often a better starting point. Do you need an app or a PWA for your business?',
 cap_mg='Business start cheyum polum app vena ennu chodikkaaru. PWA (Progressive Web App) ennu adikkilla. Install cheyyatha user ekkum use cheyyam. Nee business kum app venna, PWA mathiyoo?')

duo('apd008', 'institute', 'B', 'classroom', 'ആപ്പ് തൊടാൻ ഫീസ് വേണ്ടേ?', [('A', 'wide', 'ആദർശേ, പ്ലേ സ്റ്റോറിൽ ആപ്പ് ഇടാൻ ഫീസ് വേണം.'), ('V', 'V', 'നിമ്മീ, അപ്പോൾ നാട്ടിലുള്ളവർക്ക് മാത്രമേ ആപ്പ് ഉപയോഗിക്കാൻ പറ്റൂ.'), ('A', 'A', 'ആപ്പ് ഇല്ലാതെ വെബ് ലിങ്ക് തന്നെ നൽകാം.'), ('V', 'wide', 'ആപ്പ് വേണോ എന്ന് ചോദിക്കരുത്, ആവശ്യമുണ്ടോ എന്ന്.')],
 'ആപ്പ് ആവശ്യമാണോ\nചോദിക്കൂ', topics.CTAS['app'][0], theme='new',
 cap_ml='ഇൻസ്റ്റിറ്റ്യൂട്ടുകളിൽ വിദ്യാർത്ഥികൾക്ക് ആപ്പ് നൽകാൻ ശ്രമിക്കാറുണ്ട്. പ്ലേ സ്റ്റോറിൽ ആപ്പ് റിലീസ് ചെയ്യാൻ ഡവലപ്പർ ഫീസ് വേണം. ഇത് ചിലവ് വർധിപ്പിക്കും. നിങ്ങളുടെ ഇൻസ്റ്റിറ്റ്യൂട്ട് ആപ്പ് വേണോ?',
 cap_en='Institutes often try to launch apps for students. Releasing an app on the Play Store requires a developer fee. This adds to the overall expense. Does your institute really need an app?',
 cap_mg='Instituutes-ilo students kum app nalka shramikkaaru. Play Store-il app release cheyya developer fee venaam. Ith chilav varthipikkum. Nee instituute-ku app venaam?')

duo('apd011', 'startup_founder', 'B', 'shop', 'പിതാവിന് ആപ്പ് വേണോ?', [('A', 'wide', 'സുരേഷേ, പിതാവ് ഒരു ഷോപ്പ് തുടങ്ങാൻ പോകുന്നു.'), ('V', 'V', 'ബിനൂ, ആപ്പ് വേണോ എന്ന് ചോദിച്ചു.'), ('A', 'A', 'ആപ്പ് ഇല്ലാതെ വെബ് ലിങ്ക് തന്നെ മതി.'), ('V', 'wide', 'ആപ്പ് ഒരു പ്രോജക്റ്റ്, ഒരു ഉത്പന്നം അല്ല.')],
 'ആപ്പ് ഒരു പ്രോജക്റ്റ്\nഒരു ഉത്പന്നം അല്ല', topics.CTAS['app'][0], theme='crm',
 cap_ml='ഒരു ഷോപ്പ് തുടങ്ങാൻ പോകുന്ന പിതാവിന് ആപ്പ് വേണോ എന്ന് ചോദിച്ചു. ആപ്പ് ഒരു പ്രോജക്റ്റ്, ഒരു ഉത്പന്നം അല്ല. ആപ്പിന് പകരം വെബ് ലിങ്ക് തന്നെ മതി. നിങ്ങളുടെ ഷോപ്പ് ആപ്പ് വേണോ?',
 cap_en='A father starting a shop asked if he needs an app. An app is a project, not a product. A web link is often enough instead of an app. Does your shop need an app?',
 cap_mg='Oru shop thungaan pookunna pita-ku app venaam ennu chodichu. App oru project, oru product all. App-ku pakaram web link thanne mathi. Nee shop-ku app venaam?')

duo('apt012', 'delivery_business', 'B', 'canteen', '3 കാര്യം:', [('A', 'wide', 'അമലേ, ആപ്പ് ഉണ്ടാക്കുന്നതിന് മുൻപ് 3 കാര്യം ചോദിക്കൂ.'), ('V', 'V', 'ആതിരേ, ആവശ്യമെന്ത്? എന്തിന്? എങ്ങനെ?'), ('A', 'A', 'ആപ്പിന് പകരം വെബ്സൈറ്റ് മതിയോ?'), ('V', 'wide', 'ആപ്പ് വേണോ എന്ന് ചോദിക്കരുത്, ആവശ്യമുണ്ടോ എന്ന്.')],
 'ആപ്പ് ആവശ്യമാണോ\nചോദിക്കൂ', topics.CTAS['app'][0], theme='tip',
 cap_ml='ആപ്പ് ഉണ്ടാക്കുന്നതിന് മുൻപ് 3 കാര്യം ചോദിക്കൂ. ആവശ്യമെന്ത്? എന്തിന്? എങ്ങനെ? ആപ്പിന് പകരം വെബ്സൈറ്റ് മതിയോ? നിങ്ങളുടെ ബിസിനസ് ആപ്പ് വേണോ?',
 cap_en='Before building an app, ask 3 things. What is the need? Why? How? Is a website enough instead of an app? Does your business need an app?',
 cap_mg='App undakkum muppu 3 karyam chodikkoo. Avashyamenthu? Entinu? Engene? App-ku pakaram website mathiyoo? Nee business-ku app venaam?')

