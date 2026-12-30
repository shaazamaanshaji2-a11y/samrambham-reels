# co: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kld046', 'town_business', 'B', 'teashop', 'കട തുടങ്ങിയാൽ തദ്ദേശ ലൈസൻസ് മാത്രം\nമതിയോ?', [('A', 'wide', 'വിഷ്ണൂ, പട്ടണത്തിൽ പുതിയ കട തുടങ്ങി. തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് കിട്ടി, ഇനി വേറെ വേണോ?'), ('V', 'V', 'അനൂ, പോരാ. കട തുടങ്ങി അറുപത് ദിവസത്തിനകം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കണം.'), ('A', 'A', 'എന്നാൽ അത് അടുത്ത മാസം ചെയ്യാമെന്ന് കരുതി. വൈകിയാൽ പ്രശ്നമാണോ?'), ('V', 'wide', 'അതെ, പ്രാദേശിക ലൈസൻസ് കോപ്പി വെച്ച് ഓൺലൈനായി തന്നെ അപേക്ഷിക്കേണ്ടതാണ്.'), ('V', 'V', 'എൽ സി എ എസ് പോർട്ടൽ വഴിയാണ് അപേക്ഷ സമർപ്പിക്കേണ്ടത്.'), ('A', 'wide', 'എന്നാൽ നാളെത്തന്നെ അപേക്ഷ നൽകാൻ ഏർപ്പാട് ചെയ്യാം.')],
 'പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ വിവരങ്ങൾ അയച്ചു കൊടുക്കൂ', topics.CTAS['co'][0], theme='faq',
 cap_ml='കേരളത്തിൽ പുതിയ ബിസിനസ്സ് തുടങ്ങുമ്പോൾ തദ്ദേശ സ്ഥാപന ലൈസൻസും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും നിർബന്ധമാണ്. തുടക്കത്തിൽ തന്നെ ഇവ കൃത്യമായി എടുക്കുന്നത് ഭാവിയിലെ തടസ്സങ്ങൾ ഒഴിവാക്കും. പുതിയ കട തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When starting a shop in Kerala, local body licence and Shops Act registration are mandatory. Getting them on time helps avoid future issues. Share this with a friend starting a shop.',
 cap_mg='Keralathil puthiya business thudangumpol local body licencum Shops Act registrationum nirmbandhamaanu. Thudakkathil thanne ivakruthyamayi edukkukha. Puthiya kada thudangunna ningalude suhruthinu ithu ayachu kodukkoo.')

duo('kld047', 'salaried_staff_kl', 'A', 'office', 'ഷോപ്സ് ആക്ട് പുതുക്കാൻ വൈകിയാൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'രാഹുലേ, കടയുടെ ഷോപ്സ് രജിസ്ട്രേഷൻ കാലാവധി തീരാറായി. എപ്പോഴാണ് പുതുക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, സർട്ടിഫിക്കറ്റ് കാലാവധി തീരുന്നതിന് കുറഞ്ഞത് മുപ്പത് ദിവസം മുൻപ് അപേക്ഷിക്കണം.'), ('A', 'A', 'അത്രയും മുൻപേ ഓൺലൈനായി നൽകണോ?'), ('V', 'wide', 'അതെ, സമയത്ത് അപേക്ഷ നൽകിയാൽ ഓട്ടോമാറ്റിക്കായി രജിസ്ട്രേഷൻ പുതുക്കി ലഭിക്കും.'), ('V', 'V', 'എൽ സി എ എസ് പോർട്ടൽ വഴിയാണ് ഇത് ചെയ്യേണ്ടത്.'), ('A', 'wide', 'എന്നാൽ ഇന്നുതന്നെ പുതുക്കാനുള്ള അപേക്ഷ സമർപ്പിക്കാം.')],
 'കാലാവധി തീരും മുൻപ്\nരജിസ്ട്രേഷൻ പുതുക്കാൻ ഓർക്കുക', topics.CTAS['co'][0], theme='crm',
 cap_ml='ഷോപ്സ് ആൻഡ് കൊമേഴ്ഷ്യൽ എസ്റ്റാബ്ലിഷ്മെന്റ് ആക്ട് രജിസ്ട്രേഷൻ പുതുക്കാൻ കാലാവധി തീരുന്നതിന് മുപ്പത് ദിവസം മുൻപെങ്കിലും അപേക്ഷിക്കണം. ഓൺലൈൻ പോർട്ടൽ വഴി അപേക്ഷ സമർപ്പിക്കാം. നിങ്ങളുടെ കടയുടെ രജിസ്ട്രേഷൻ കാലാവധി പരിശോധിച്ചിട്ടുണ്ടോ?',
 cap_en="Apply at least 30 days before certificate expiry for Shops Act renewal through the online portal. Have you checked your shop's registration expiry date?",
 cap_mg='Shops and Commercial Establishments Act registration puthukkaan kaalaavadhi theerunnathinu muppathu divasam munpegillum apekshikkanam. Online portal vazhi apeksha samarpikkaam. Ningalude kadayude registration expiry date parisodichitto?')

duo('klt048', 'no_staff_shop', 'A', 'shop', '3 കാര്യം: ഷോപ്സ് രജിസ്ട്രേഷൻ\nചെയ്യുന്നവർ അറിയാൻ', [('A', 'wide', 'സുരേഷേ, ഒറ്റയ്ക്ക് നടത്തുന്ന ചെറിയ കടയ്ക്ക് ഷോപ്സ് രജിസ്ട്രേഷൻ വേണമെന്നുണ്ടോ?'), ('V', 'V', 'ബിനൂ, ഉണ്ട്. ജീവനക്കാർ ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('A', 'A', 'അതിന് എന്തൊക്കെ രേഖകൾ വേണം?'), ('V', 'wide', 'തദ്ദേശ സ്വയംഭരണ സ്ഥാപനത്തിൽ നിന്നുള്ള ലൈസൻസ് കോപ്പി നിർബന്ധമായും വേണം.'), ('V', 'V', 'ഓൺലൈൻ പോർട്ടൽ വഴി അറുപത് ദിവസത്തിനകം രജിസ്ട്രേഷൻ പൂർത്തിയാക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ഉടൻ തന്നെ അപേക്ഷിക്കാൻ വേണ്ടത് ചെയ്യാം.')],
 'നിയമപരമായ ലൈസൻസുകൾ\nകൃത്യസമയത്ത് സ്വന്തമാക്കൂ', topics.CTAS['co'][0], theme='tip',
 cap_ml='കടയിൽ ജീവനക്കാർ ഇല്ലെങ്കിലും ഷോപ്സ് രജിസ്ട്രേഷൻ എടുക്കേണ്ടതുണ്ട്. തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് കോപ്പി സഹിതം ഓൺലൈനായി അപേക്ഷിക്കാം. നിങ്ങളുടെ ബിസിനസ്സ് രജിസ്ട്രേഷൻ വിവരങ്ങൾ കൃത്യമാണോ?',
 cap_en='Even shops with no workers must register under the Shops Act using their local body licence copy. Are your business registration details up to date?',
 cap_mg='Kadayil jeevanakkaar illengilum Shops registration edukkendathund. Local body licence copy sahitham online aayi apekshikkaam. Ningalude business registration vivarangal kruthyamaano?')

