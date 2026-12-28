# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd050', 'twenty_staff', 'B', 'office', 'എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?', [('A', 'wide', 'രാഹുലേ, എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?'), ('V', 'V', 'നേഹേ, ഇരുപതോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉണ്ടായാൽ പിഎഫ് നിർബന്ധമാണ്.'), ('A', 'A', 'ശമ്പള പരിധി എത്രയാണ്?'), ('V', 'wide', 'ഇരുപത്തിയയ്യായിരം രൂപയാണ് ഇപ്പോഴത്തെ ശമ്പള പരിധി.'), ('V', 'V', 'ചട്ടങ്ങൾ പാലിക്കാൻ ലേബർ ലോ പ്രൊഫഷണലിന്റെ സഹായം തേടാം.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടനെ പരിശോധിക്കാം.')],
 'ചട്ടങ്ങൾ കൃത്യമായി പാലിക്കുക\nബിസിനസ് സുരക്ഷിതമാക്കുക', topics.CTAS['pay'][1], theme='faq',
 cap_ml='ഇരുപത് ജീവനക്കാർ ആയാൽ പിഎഫ് രജിസ്ട്രേഷൻ എടുക്കണം. കേരളത്തിലെ ബിസിനസ് ഉടമകൾ ഇത് ശ്രദ്ധിക്കുക.',
 cap_en='Know when EPF becomes mandatory for your business in Kerala.',
 cap_mg='Irupathu jeevanakkar ayal PF registration edukkanam. Kerala business owners ithu sradhikkuka.')

duo('pyt051', 'salary_split', 'A', 'cafe', '3 കാര്യം: ശമ്പള വിഹിതം\nനിർണ്ണയിക്കുമ്പോൾ', [('A', 'wide', 'റോഷാ, 3 കാര്യം: ശമ്പള വിഹിതം നിർണ്ണയിക്കുമ്പോൾ.'), ('V', 'V', 'ആൽവിനേ, അലവൻസുകൾ അമ്പത് ശതമാനത്തിൽ അധികമായാൽ പ്രശ്നമാണ്.'), ('A', 'A', 'എങ്ങനെയാണ് അത് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'കൂടുതൽ തുക വേതനത്തോടൊപ്പം ചേർക്കേണ്ടി വരും.'), ('V', 'V', 'നിയമപരമായ കാര്യങ്ങൾക്ക് പ്രൊഫഷണൽ സഹായം തേടാം.'), ('A', 'wide', 'ഞാൻ ശമ്പള ഘടന പരിശോധിക്കാം.')],
 'ശമ്പള ഘടന ശരിയാക്കുക\nനിയമപരമായ പ്രശ്നങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ശമ്പളം വിഭജിക്കുമ്പോൾ അലവൻസുകൾ ശ്രദ്ധിക്കുക. കേരളത്തിലെ സംരംഭകർ ഈ സുപ്രധാന വിവരം ഷെയർ ചെയ്യൂ.',
 cap_en='Important things to know about salary split and allowances for business owners in Kerala.',
 cap_mg='Sambalam vibhajikkupol allowances sradhikkuka. Kerala sambarambakar ee vivaram share cheyyoo.')

