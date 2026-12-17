# co: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kld027', 'no_staff_shop', 'A', 'shop', 'ജീവനക്കാർ ഇല്ലെങ്കിൽ ഷോപ്സ്\nരജിസ്ട്രേഷൻ വേണോ?', [('A', 'wide', 'സുരേഷേ, എന്റെ കടയിൽ ഞാൻ ഒറ്റയ്ക്കാണ്, ഷോപ്സ് ആൻഡ് എസ്റ്റാബ്ലിഷ്മെന്റ് രജിസ്ട്രേഷൻ വേണോ?'), ('V', 'V', 'ബിനൂ, വേണം, സ്റ്റാഫ് ഉണ്ടെങ്കിലും ഇല്ലെങ്കിലും എല്ലാ വാണിജ്യ സ്ഥാപനങ്ങൾക്കും രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('A', 'A', 'ഇതിന് എവിടെയാണ് അപേക്ഷ നൽകേണ്ടത്?'), ('V', 'wide', 'ലേബർ കമ്മീഷണറേറ്റ് ഓട്ടോമേഷൻ സിസ്റ്റം വഴി ഓൺലൈനായി അപേക്ഷിക്കാം.'), ('V', 'V', 'തദ്ദേശ സ്വയംഭരണ സ്ഥാപനത്തിൽ നിന്നുള്ള ലൈസൻസ് കോപ്പി ഇതിനായി ചേർക്കണം.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ഓൺലൈൻ പോർട്ടൽ വഴി രജിസ്ട്രേഷൻ പൂർത്തിയാക്കാം.')],
 'ജീവനക്കാർ ഇല്ലെങ്കിലും\nഷോപ്സ് ആക്ട് നിർബന്ധം', topics.CTAS['co'][0], theme='crm',
 cap_ml='കേരളത്തിൽ സ്റ്റാഫ് ഇല്ലാതെ നടത്തുന്ന കടകൾക്കും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ ആവശ്യമാണോ? എൽസിഎഎസ് പോർട്ടൽ വഴി ഓൺലൈനായി അപേക്ഷിക്കാം. നിങ്ങളുടെ ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Is Shops Act registration required for single-owner shops in Kerala? Apply online through the LCAS portal. What are your business doubts?',
 cap_mg='Staff illatha kadakalukkum Shops Act registration venamo? LCAS portal vazhi apply cheyyam. Ningalude doubt kelkkatte?')
