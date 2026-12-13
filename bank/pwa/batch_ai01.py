# pwa: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd002', 'startup', 'B', 'office', 'ഐഫോണിൽ പിഡബ്ല്യുഎ വർക്ക് ചെയ്യുമോ?', [('A', 'wide', 'രാഹുലേ, ഐഒഎസ് 16.4 മുതൽ പൂർണ്ണ പിന്തുണ ഉണ്ട്.'), ('V', 'V', 'നേഹേ, നോട്ടിഫിക്കേഷൻ കിട്ടുമോ എന്ന് സംശയം.'), ('A', 'A', 'ഹോം സ്ക്രീൻ ഇൻസ്റ്റാൾ, വെബ് പുഷ് നോട്ടിഫിക്കേഷൻ.'), ('V', 'wide', 'ആൻഡ്രോയിഡും ഐഫോണും ഒരേ എംബി.')],
 'ഒരു ദാസ്, രണ്ട് ഫോൺ.\nഎല്ലാവർക്കും.', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഐഫോൻ ഉപയോക്താക്കൾക്കും പിഡബ്ല്യുഎ വർക്ക് ചെയ്യും. നോട്ടിഫിക്കേഷൻ സപ്പോർട്ട് ഉണ്ട്. നിന്റെ കസ്റ്റമർ ഐഫോൻ ഉപയോഗിക്കുന്നുണ്ടോ?',
 cap_en='PWA works for iPhone users too. Notification support is available. Do your customers use iPhones?',
 cap_mg='iPhone users-ku PWA work cheyyum. Notification support undu. Ninu customer iPhone use cheyyunnu?')

duo('pwd003', 'service_business', 'B', 'office', 'ആപ്പ് വേണോ അതോ പിഡബ്ല്യുഎ?', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ ഷോപ്പിന് ആപ്പ് വേണമെന്നില്ല.'), ('V', 'V', 'നേഹേ, എന്തുകൊണ്ട്? കസ്റ്റമർ ഡാറ്റ എങ്ങനെ?'), ('A', 'A', 'ബ്രൗസർ വഴി തന്നെ ക്രമീകരിക്കാം.'), ('V', 'wide', 'ആവശ്യമുള്ളപ്പോൾ മാത്രം നെറ്റിവ് ആപ്പ്.')],
 'ആപ്പ് വേണ്ട.\nവെബ്സൈറ്റ് മതി.', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ഷോപ്പിനായി ആപ്പ് നിർമ്മിക്കേണ്ട ആവശ്യമില്ല. പിഡബ്ല്യുഎ വെബ്സൈറ്റ് മതി. നിന്റെ ബിസിനസിന് ആപ്പ് വേണോ?',
 cap_en='No need to build an app for online shop. PWA website is enough. Do you need an app for your business?',
 cap_mg='Online shop-ku app nirmitikkan avashyam illa. PWA website mathi. Ninu business-ku app venamo?')

duo('pwd004', 'institute', 'B', 'classroom', 'പിഡബ്ല്യുഎ ഏതുവഴി ഇൻസ്റ്റാൾ ചെയ്യും?', [('A', 'wide', 'ആദർശേ, ഗൂഗിൾ ക്രോമിൽ ബ്രൗസ് ചെയ്ത് ക്ലിക്ക് ചെയ്യൂ.'), ('V', 'V', 'നിമ്മീ, ആപ്പ് സ്റ്റോറില്ല? എങ്ങനെ?'), ('A', 'A', 'ഹോം സ്ക്രീനിൽ ചോർട്ട്\u200cകട്ട് കിട്ടും.'), ('V', 'wide', 'ഓഫ്\u200cലൈനിലും ചില ഭാഗങ്ങൾ തുറക്കും.')],
 'ബ്രൗസർ വഴി.\nസ്വന്തം ആപ്പ്.', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='പിഡബ്ല്യുഎ ബ്രൗസർ വഴി ഇൻസ്റ്റാൾ ചെയ്യാം. ഓഫ്\u200cലൈനിൽ പിൻഗാമി പിന്തുണ. നിന്റെ വിദ്യാർത്ഥികൾക്ക് ഇത് ഉപയോഗിക്കാം?',
 cap_en='PWA can be installed via browser. Offline support available. Can your students use this?',
 cap_mg='PWA browser vazi install cheyyalam. Offline support undu. Ninu students-ku ithu upayogikkamo?')

duo('pwd005', 'restaurant', 'B', 'teashop', 'ഓഫ്\u200cലൈനിൽ മെനു കാണാൻ പറ്റുമോ?', [('A', 'wide', 'വിഷ്ണൂ, പിഡബ്ല്യുഎ ഓഫ്\u200cലൈൻ മോഡ് സപ്പോർട്ട് ചെയ്യും.'), ('V', 'V', 'അനൂ, ഇന്റർനെറ്റ് ഇല്ലാതെ മെനു തുറക്കാമോ?'), ('A', 'A', 'അതെ, ചില ഭാഗങ്ങൾ സേവ് ചെയ്യും.'), ('V', 'wide', 'കസ്റ്റമർ ഓഫ്\u200cലൈനിൽ മെനു കാണാം.')],
 'ഇന്റർനെറ്റ് വേണ്ട.\nമെനു തുറക്കും.', topics.CTAS['pwa'][0], theme='new',
 cap_ml='പിഡബ്ല്യുഎ ഓഫ്\u200cലൈൻ മോഡിൽ മെനു കാണാൻ സഹായിക്കും. ഇന്റർനെറ്റ് ഇല്ലായെങ്കിലും പ്രവർത്തിക്കും. നിന്റെ റെസ്റ്റോറന്റിന് ഇത് വേണോ?',
 cap_en='PWA offline mode helps view menu. Works even without internet. Do you need this for your restaurant?',
 cap_mg='PWA offline mode-il menu kananu sahayikkum. Internet illayenkilum pravartikkum. Ninu restaurant-ku ithu venaamo?')

duo('pwd006', 'small_shop', 'A', 'cafe', 'ഏകദേശം 15 സെക്കൻഡിൽ അറിയാം.', [('A', 'wide', 'റോഷാ, ആപ്പ് എഴുതുന്നത് കൂടുതൽ കിടപ്പാണ്.'), ('V', 'V', 'ആൽവിനേ, എന്തുകൊണ്ട്? ബജറ്റ് എങ്ങനെ?'), ('A', 'A', 'ഒരു കോഡ്ബേസ്, രണ്ട് പ്ലാറ്റ്\u200cഫോം.'), ('V', 'wide', 'ബജറ്റിൽ നിന്ന് ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാം.')],
 'ഒരു കോഡ്.\nരണ്ട് പ്ലാറ്റ്\u200cഫോം.', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='ഏകദേശം 15 സെക്കൻഡിൽ പിഡബ്ല്യുഎയുടെ ഗുണം അറിയൂ. ഒരു കോഡ്ബേസ് രണ്ട് പ്ലാറ്റ്\u200cഫോം. നിന്റെ ബിസിനസ്സുകാരൻ ഇത് അറിയില്ലേ? അയാളെ നോക്കൂ.',
 cap_en='Learn PWA benefits in 15 seconds. One codebase, two platforms. Does your business friend not know this? Check on him.',
 cap_mg='15 seconds-il PWA benefits ariyu. One codebase, two platforms. Ninu business friend ithu arillai? Ayale nokku.')
