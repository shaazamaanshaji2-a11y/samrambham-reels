# app: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd020', 'startup_founder', 'A', 'office', 'ആപ്പ് ഉണ്ടാക്കിയാൽ മാത്രം\nകസ്റ്റമേഴ്സ് ഇൻസ്റ്റാൾ ചെയ്യുമോ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് തുടങ്ങാൻ ഒരു ആപ്പ് വേണം, പക്ഷെ ആളുകൾ ഇത് ഫോണിൽ കയറ്റുമോ?'), ('V', 'V', 'നേഹേ, യൂട്ടിലിറ്റി ഉണ്ടെങ്കിൽ കയറ്റും, പക്ഷെ വെറും ഷോപ്പ് ലിസ്റ്റിംഗ് ആണെങ്കിൽ മടിക്കും.'), ('A', 'A', 'കസ്റ്റമർക്ക് എന്നും ഉപയോഗമുള്ള ഫീച്ചറുകൾ ഉണ്ടോ എന്ന് ആദ്യം നോക്കണം.'), ('V', 'wide', 'ആവശ്യമില്ലാത്ത ആപ്പുകൾ ആരും ഫോണിൽ സൂക്ഷിക്കില്ല.')],
 'ആവശ്യമുള്ള ഫീച്ചറുകൾ മാത്രം\nആപ്പിൽ ഉൾപ്പെടുത്തുക', topics.CTAS['app'][0], theme='faq',
 cap_ml='ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് കസ്റ്റമറുടെ ആവശ്യം മനസ്സിലാക്കുക. വെറുമൊരു ഡിസ്പ്ലേ ആപ്പ് കൊണ്ട് പ്രയോജനമില്ല. നിങ്ങളുടെ ബിസിനസ്സിന് ആപ്പ് വേണോ?',
 cap_en='Understand customer needs before building an app. A simple display app might not be enough. Does your business really need an app?',
 cap_mg='App nirmikkunnathinu munpu customerude aavashyam manassilaakkuka. Verumoru display app kondu prayojanamilla. Ningalude businessinu app veno?')

duo('apd021', 'delivery_business', 'A', 'shop', 'ആപ്പ് ചെയ്യുന്നതിന് മുൻപ് ചോദിക്കേണ്ട\nപ്രധാനപ്പെട്ട 5 ചോദ്യങ്ങൾ', [('A', 'wide', 'സുരേഷേ, ഡെലിവറി ബിസിനസ്സിന് ആപ്പ് ചെയ്യാൻ നോക്കുകയാണ്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ബിനൂ, ആദ്യം ചോദിക്കേണ്ടത് ഇത് ആൻഡ്രോയിഡ് മാത്രമാണോ അതോ ഐഫോണിലും വേണോ എന്നാണ്.'), ('A', 'A', 'പിന്നെ പ്ലേ സ്റ്റോർ മാനദണ്ഡങ്ങളും അപ്ഡേറ്റ് രീതികളും കൃത്യമായി ചോദിക്കണം.'), ('V', 'wide', 'ചോദ്യങ്ങൾ കൃത്യമായാൽ പണി എളുപ്പമാകും.')],
 'കൃത്യമായ ചോദ്യങ്ങൾ\nനല്ല തുടക്കമാണ്', topics.CTAS['app'][0], theme='new',
 cap_ml='കേരളത്തിലെ ഡെലിവറി ബിസിനസ്സുകൾ ആപ്പ് നിർമ്മിക്കുമ്പോൾ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. പ്ലേ സ്റ്റോർ നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം. കൂടുതൽ അറിയണോ?',
 cap_en='Delivery businesses in Kerala should consider these points before app development. Know the Play Store rules. Want to know more?',
 cap_mg='Keralathile delivery businessukal app nirmikkumpol ee karyangal shraddhikkuka. Play Store niyamangal arinjirikkanam. Kooduthal ariyano?')

duo('apd022', 'nri_business', 'B', 'gulfoffice', 'പ്ലേ സ്റ്റോറിൽ ആപ്പ് ഇടാൻ\nഎന്തൊക്കെ കാര്യങ്ങൾ വേണം?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലെ ഷോപ്പിന് ഒരു ആപ്പ് ഉണ്ടാക്കി പ്ലേ സ്റ്റോറിൽ ഇടണം, എന്താണ് വഴി?'), ('V', 'V', 'ഷഹാനേ, ഒരു ഡെവലപ്പർ രജിസ്ട്രേഷൻ എടുക്കണം, പിന്നെ ഗൂഗിളിന്റെ റിവ്യൂ പാസ്സാവണം.'), ('A', 'A', 'ഐഫോണിന് ആണെങ്കിൽ ആപ്പിൾ സ്റ്റോറിൽ വേറെ മെമ്പർഷിപ്പ് എടുക്കേണ്ടി വരും.'), ('V', 'wide', 'രണ്ട് സ്റ്റോറിലും നിയമങ്ങൾ വ്യത്യസ്തമാണ്.')],
 'സ്റ്റോറുകളിലെ നിയമങ്ങൾ\nനേരത്തെ മനസ്സിലാക്കുക', topics.CTAS['app'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഷോപ്പിന് ആപ്പ് പ്ലേ സ്റ്റോറിൽ എത്തിക്കാൻ ഡെവലപ്പർ രജിസ്ട്രേഷൻ ആവശ്യമാണ്. ആൻഡ്രോയിഡ് ഐഫോൺ വ്യത്യാസങ്ങൾ അറിയാമോ? ഈ വീഡിയോ ഉപകരിക്കും.',
 cap_en='Developer registration is required to get your shop app on Play Store. Do you know the differences between Android and iPhone? This video helps.',
 cap_mg='Ningalude shoppinu app Play Store-il ethikkaan developer registration aavashyamannu. Android iPhone vyathyasangal ariyamo? Ee video upakarikkum.')

duo('apd023', 'institute', 'A', 'classroom', 'ആപ്പ് അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ\nഎന്തെങ്കിലും കുഴപ്പമുണ്ടോ?', [('A', 'wide', 'ആദർശേ, പഴയ ആപ്പ് അപ്ഡേറ്റ് ചെയ്യാതെ ഇരുന്നാൽ എന്താ സംഭവിക്കുക?'), ('V', 'V', 'നിമ്മീ, പുതിയ ആൻഡ്രോയിഡ് വേർഷനുകളിൽ ആപ്പ് വർക്ക് ആകാതെ വരും.'), ('A', 'A', 'സെക്യൂരിറ്റി പ്രശ്നങ്ങളും പെർഫോമൻസ് കുറയാനും ഇത് കാരണമാകും.'), ('V', 'wide', 'കൃത്യമായ അപ്ഡേറ്റുകൾ ആപ്പിന്റെ ആയുസ്സ് കൂട്ടും.')],
 'അപ്ഡേറ്റുകൾ ആപ്പിന്റെ\nആയുസ്സ് കൂട്ടുന്നു', topics.CTAS['app'][0], theme='new',
 cap_ml='ഇൻസ്റ്റിറ്റ്യൂട്ട് ആപ്പുകൾ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ പുതിയ ഫോണുകളിൽ പ്രവർത്തിക്കില്ല. സെക്യൂരിറ്റി ഉറപ്പാക്കാൻ അപ്ഡേറ്റ് ചെയ്യുക. നിങ്ങളുടെ ആപ്പ് അപ്ഡേറ്റഡ് ആണോ?',
 cap_en="If institute apps aren't updated, they won't work on new phones. Update to ensure security. Is your app updated?",
 cap_mg='Institute appukal krithyamayi update cheythillenkil puthiya phonukalil pravarthikkilla. Security urappakkan update cheyyuka. Ningalude app updated aano?')

duo('apd024', 'clinic', 'B', 'hotellobby', 'ക്ലിനിക്കിന് ആപ്പ് വേണോ\nഅതോ വെബ്സൈറ്റ് മതിയോ?', [('A', 'wide', 'ജെയ്സൺ, പേഷ്യൻസിന് ബുക്കിംഗ് ചെയ്യാൻ ഒരു ആപ്പ് വേണമെന്ന് ഡോക്ടർ പറയുന്നു.'), ('V', 'V', 'നീതൂ, ആളുകൾ എപ്പോഴും ഇൻസ്റ്റാൾ ചെയ്യാൻ മടിക്കുന്ന സാഹചര്യത്തിൽ പി ഡബ്ല്യു എ നോക്കാം.'), ('A', 'A', 'വെബ്സൈറ്റ് പോലെ തോന്നും പക്ഷെ ആപ്പ് പോലെ ഉപയോഗിക്കാം, അതാണ് പി ഡബ്ല്യു എ.'), ('V', 'wide', 'ആവശ്യം അനുസരിച്ച് മാത്രം തീരുമാനം എടുക്കുക.')],
 'നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['app'][0], theme='crm',
 cap_ml='ക്ലിനിക്കുകൾക്ക് ആപ്പ് വേണോ അതോ വെബ്സൈറ്റ് മതിയോ എന്ന് തീരുമാനിക്കുന്നത് ആവശ്യങ്ങൾ നോക്കിയാണ്. നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Deciding between an app or website for clinics depends on requirements. Send this to a friend starting a business in Kerala.',
 cap_mg='Clinickukalkku app veno atho website mathiyo ennu theerumaanikkunnath aavashyangal nokkiyaannu. Naattil business thudanguna koottukaaranu ayachu kodukkoo.')

duo('apd025', 'startup_founder', 'A', 'cafe', 'ആപ്പ് നിർമ്മാണത്തിൽ\nഎന്താണ് പി ഡബ്ല്യു എ?', [('A', 'wide', 'റോഷാ, എല്ലാവരും പി ഡബ്ല്യു എ എന്ന് പറയുന്നുണ്ട്, എന്താണത്?'), ('V', 'V', 'ആൽവിനേ, വെബ്സൈറ്റുകളെ ആപ്പ് പോലെ ഫോണിൽ സേവ് ചെയ്യാൻ പറ്റുന്ന സാങ്കേതിക വിദ്യയാണിത്.'), ('A', 'A', 'സ്റ്റോറിൽ പോകാതെ തന്നെ ഫോൺ ഹോം സ്ക്രീനിൽ ഇത് വെക്കാം.'), ('V', 'wide', 'ചെറിയ ബിസിനസ്സുകൾക്ക് ഇത് വളരെ എളുപ്പമാണ്.')],
 'തുടക്കക്കാർക്ക് പി ഡബ്ല്യു എ\nഒരു നല്ല ഓപ്ഷനാണ്', topics.CTAS['app'][0], theme='faq',
 cap_ml='ചെറിയ ബിസിനസ്സുകൾക്ക് ആപ്പിന് പകരമായി പി ഡബ്ല്യു എ ഉപയോഗിക്കാം. ഇത് വെബ്സൈറ്റിനെ ആപ്പ് പോലെ മാറ്റുന്നു. ഇതിനെക്കുറിച്ച് കൂടുതൽ കേട്ടിട്ടുണ്ടോ?',
 cap_en='Small businesses can use PWA instead of a native app. It turns a website into an app-like experience. Have you heard about this?',
 cap_mg='Cheriya businessukalkku appinu pakaramayi PWA upayogikkam. Ithu websitine app pole maattunnu. Ithinekkurichu kooduthal kettittundo?')

duo('apt026', 'delivery_business', 'B', 'teashop', '3 കാര്യം:\nആപ്പ് തുടങ്ങുന്നതിന് മുൻപ്', [('A', 'wide', 'വിഷ്ണൂ, ഡെലിവറി ആപ്പ് തുടങ്ങാൻ പ്ലാനുണ്ട്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അനൂ, ഒന്ന് കസ്റ്റമർ ആവശ്യം, രണ്ട് പ്ലാറ്റ്ഫോം, മൂന്ന് അപ്ഡേറ്റ് പ്ലാൻ.'), ('A', 'A', 'ആൻഡ്രോയിഡ് വേണോ ഐഫോൺ വേണോ എന്ന് ആദ്യമേ തീരുമാനിക്കണം.'), ('V', 'wide', 'കൃത്യമായ പ്ലാൻ ഉണ്ടെങ്കിൽ പണി വേഗത്തിലാകും.')],
 'കൃത്യമായ പ്ലാൻ\nവിജയത്തിലേക്ക് നയിക്കും', topics.CTAS['app'][0], theme='tip',
 cap_ml='ഡെലിവറി ബിസിനസ് തുടങ്ങുന്നവർ ഈ 3 കാര്യങ്ങൾ അറിഞ്ഞിരിക്കണം. ആപ്പ് നിർമ്മാണം തുടങ്ങുന്നതിന് മുൻപ് ഇത് ശ്രദ്ധിക്കൂ. നിങ്ങൾക്ക് എന്ത് തരം ആപ്പാണ് വേണ്ടത്?',
 cap_en='Delivery business owners should know these 3 things. Consider this before starting app development. What kind of app do you need?',
 cap_mg='Delivery business thudangunnavar ee 3 karyangal arinjirikkanam. App nirmaanam thudangunnathinu munpu ithu shraddhikkoo. Ningalkku enthu tharam app aanu vendath?')

