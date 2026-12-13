# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd019', 'small_shop', 'A', 'shop', 'പീഡബ്ല്യുഎ എന്നാൽ എന്താണ്?\nആപ്പും വെബ്\u200cസൈറ്റും തമ്മിൽ വ്യത്യാസം', [('A', 'wide', 'സുരേഷേ, വെബ്\u200cസൈറ്റും ആപ്പും ഒന്നാണെന്ന് പലരും കരുതുന്നു.'), ('V', 'V', 'ബിനൂ, പിന്നെ ഇതിൽ ഏതാണ് നമ്മുടെ കടയ്ക്ക് നല്ലത്?'), ('A', 'A', 'ഇത് ബ്രൗസറിൽ നിന്നും ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യാം.'), ('V', 'wide', 'ആപ്പ് പോലെയുളള അനുഭവം തരുന്ന ഒന്നാണിത്.')],
 'ആപ്പ് പോലെ ഉപയോഗിക്കാം\nവെബ്\u200cസൈറ്റ് തന്നെയാണ്', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='വെബ്\u200cസൈറ്റും ആപ്പും തമ്മിലുള്ള വ്യത്യാസം എന്താണെന്ന് നോക്കാം.',
 cap_en='Learn the difference between website and progressive web app.',
 cap_mg='Website-um app-um thammilulla vyathyasam enthanuennu nokkaam.')

duo('pwd020', 'service_business', 'A', 'office', 'പ്ലേ സ്റ്റോർ ഇല്ലാതെ ആപ്പ്\nപോലെ ഇൻസ്റ്റാൾ ചെയ്യാമോ?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് ഉണ്ടാക്കാൻ പ്ലേ സ്റ്റോർ വേണമെന്ന് പറയുന്നു.'), ('V', 'V', 'നേഹേ, അപ്പോൾ പിന്നെ ചെറിയ ബിസിനസുകൾ എന്തുചെയ്യും?'), ('A', 'A', 'ബ്രൗസറിൽ നിന്നും നേരിട്ട് ഹോം സ്ക്രീനിൽ ഇടാം.'), ('V', 'wide', 'പ്ലേ സ്റ്റോർ അനുമതി ആവശ്യമില്ലാത്ത വഴിയാണിത്.')],
 'പ്ലേ സ്റ്റോർ വേണ്ടാതെ\nഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യാം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='പ്ലേ സ്റ്റോർ ഇല്ലാതെ എങ്ങനെ ആപ്പ് പോലെ ഇൻസ്റ്റാൾ ചെയ്യാം.',
 cap_en='How to install like an app without Play Store.',
 cap_mg='Play Store illaathe engane app pole install cheyyaam.')

duo('pwd021', 'restaurant', 'B', 'cafe', 'എന്റെ ബിസിനസിന് ആപ്പ്\nവേണോ പിഡബ്ല്യുഎ മതിയോ?', [('A', 'wide', 'റോഷാ, എല്ലാത്തിനും ആപ്പ് വേണമെന്ന് നിർബന്ധമില്ല.'), ('V', 'V', 'ആൽവിനേ, ചെറിയ സംരംഭങ്ങൾക്ക് ഏതാണ് അനുയോജ്യം?'), ('A', 'A', 'ഫോൺ ഫീച്ചറുകൾ കൂടുതൽ വേണമെങ്കിൽ ആപ്പ് വേണം.'), ('V', 'wide', 'ലളിതമായ ആവശ്യങ്ങൾക്ക് ഇത് ധാരാളമാണ്.')],
 'ആവശ്യങ്ങൾ തിരിച്ചറിഞ്ഞ്\nഏത് വേണമെന്ന് തീരുമാനിക്കുക', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസിന് ആപ്പ് വേണോ അതോ ഇത് മതിയോ?',
 cap_en='Does your business need an app or is this enough?',
 cap_mg='Ningalude business-nu app venamo atho ithu mathiyo?')
