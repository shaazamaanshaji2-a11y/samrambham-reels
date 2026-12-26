# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd038', 'first_hire', 'A', 'shop', 'ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?', [('A', 'wide', 'സുരേഷേ, ഹോട്ടലിൽ പത്തു പേരായപ്പോൾ ഇഎസ്ഐ വേണോ?'), ('V', 'V', 'ബിനൂ, സ്ഥാപനത്തിൽ പത്തോ അതിൽ കൂടുതലോ ജീവനക്കാർ ആയാൽ ഇഎസ്ഐ നിർബന്ധമാണ്.'), ('A', 'A', 'ഇതിൽ വേതന പരിധി എത്രയാണ്?'), ('V', 'wide', 'മാസം ഇരുപത്തിയൊന്നായിരം രൂപ വേതന പരിധി ഉള്ളവർക്കാണ് ഇത് ബാധകമാകുന്നത്.'), ('V', 'V', 'തൊഴിലുടമ മൂന്ന് പോയിന്റ് ഇരുപത്തിയഞ്ച് ശതമാനവും ജീവനക്കാരൻ പൂജ്യം പോയിന്റ് എഴുപത്തിയഞ്ച് ശതമാനവും അടയ്ക്കണം.'), ('A', 'wide', 'ഇത് എപ്പോഴാണ് അടച്ചു തീർക്കേണ്ടത്?')],
 'മാസാവസാനം കഴിഞ്ഞ് പതിനഞ്ച്\nദിവസത്തിനകം\nതുക കൃത്യമായി അടയ്ക്കണം.', topics.CTAS['pay'][0], theme='faq',
 cap_ml='കേരളത്തിലെ കടകളിൽ പത്ത് സ്റ്റാഫ് ആയാൽ ഇഎസ്ഐ രജിസ്ട്രേഷൻ എപ്പോഴാണ് എടുക്കേണ്ടത്? ബിസിനസ് ഉടമകൾ അറിഞ്ഞിരിക്കേണ്ട നിയമങ്ങൾ.',
 cap_en='When should a business in Kerala start ESIC registration for staff? Important rules for employers.',
 cap_mg='Kerala business owner kku staff pathu ayal ESIC eppozhanu thudangendathu? Important payroll rules.')

duo('pyd039', 'twenty_staff', 'A', 'office', 'എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?', [('A', 'wide', 'രാഹുലേ, എന്റെ കടയിൽ ഇരുപത് ജീവനക്കാർ ആയപ്പോൾ പിഎഫ് എടുക്കണോ?'), ('V', 'V', 'നേഹേ, ഇരുപതോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉള്ള സ്ഥാപനങ്ങൾക്ക് പിഎഫ് നിർബന്ധമാണ്.'), ('A', 'A', 'ഇപ്പോഴത്തെ വേതന പരിധി എത്രയാണ്?'), ('V', 'wide', 'ഇരുപത്തിയയ്യായിരം രൂപയാണ് പുതിയ വേതന പരിധി എന്ന് ഓർക്കുക.'), ('V', 'V', 'ജീവനക്കാരുടെ നിയമന ഉത്തരവുകളും വേതന കണക്കുകളും കൃത്യമായി സൂക്ഷിക്കണം.'), ('A', 'wide', 'ഇത് സംബന്ധിച്ച തർക്കങ്ങൾക്ക് ആരെയാണ് സമീപിക്കേണ്ടത്?')],
 'തർക്കങ്ങൾ ഉണ്ടായാൽ തൊഴിൽ നിയമ\nവിദഗ്ദ്ധരുടെ സഹായം തേടുക.', topics.CTAS['pay'][1], theme='crm',
 cap_ml='കേരളത്തിലെ സ്ഥാപനങ്ങളിൽ എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് രജിസ്ട്രേഷൻ വേണം? ബിസിനസ് ഉടമകൾ അറിയേണ്ട കാര്യങ്ങൾ.',
 cap_en='How many staff members make PF compulsory for a business in Kerala? Essential employer rules.',
 cap_mg='Kerala office il ethra staff ayal PF compulsory akanam? Business owner ariyendathu.')

duo('pyt040', 'salary_split', 'A', 'teashop', '3 കാര്യം: ശമ്പള വിഹിതം\nനിർണ്ണയിക്കുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, ശമ്പളം പല ഘടകങ്ങളായി വിഭജിച്ചാൽ പിഎഫ് തുക കുറയ്ക്കാമോ?'), ('V', 'V', 'അനൂ, അലവൻസുകൾ അടിസ്ഥാന ശമ്പളത്തിന്റെ അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ പ്രശ്നമാകും.'), ('A', 'A', 'അത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'അമ്പത് ശതമാനത്തിൽ കൂടുതൽ ഉള്ള അലവൻസുകൾ വേതനത്തോടൊപ്പം വീണ്ടും കൂട്ടിച്ചേർക്കും.'), ('V', 'V', 'അതുകൊണ്ട് ശമ്പളം വിഭജിക്കുമ്പോൾ ലേബർ കോഡ് നിയമങ്ങൾ പൂർണ്ണമായി പാലിക്കണം.'), ('A', 'wide', 'ഞാൻ ഈ നിയമങ്ങൾ ഉടൻ തന്നെ പരിശോധിക്കാം.')],
 'ശമ്പള ഘടന മാറ്റുമ്പോൾ നിയമങ്ങൾ\nകൃത്യമായി മനസ്സിലാക്കുക.', topics.CTAS['pay'][1], theme='tip',
 cap_ml='കേരളത്തിലെ ബിസിനസ്സുകളിൽ ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാൻ പറ്റുമോ? അറിഞ്ഞിരിക്കേണ്ട നിയമങ്ങൾ.',
 cap_en='Can you reduce PF by splitting salary in Kerala businesses? Important wage code rules.',
 cap_mg='Kerala business il salary split cheythal PF kurakkan patumo? Important rules for employers.')

