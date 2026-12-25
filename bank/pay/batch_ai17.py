# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd036', 'twenty_staff', 'A', 'office', 'എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?', [('A', 'wide', 'രാഹുലേ, എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?'), ('V', 'V', 'നേഹേ, ഇരുപത് ജീവനക്കാർ ആയാൽ ഈ നിയമം വരും.'), ('A', 'A', 'ശമ്പള പരിധി എത്രയാണ് ഇതിൽ?'), ('V', 'wide', 'ഇരുപത്തയ്യായിരം രൂപയാണ് ഇപ്പോഴത്തെ പരിധി.'), ('V', 'V', 'ഇത് കൃത്യമായി പാലിച്ചില്ലെങ്കിൽ പ്രയാസമാകും.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ അക്കൗണ്ട് പരിശോധിക്കാം.')],
 'ഇരുപത് സ്റ്റാഫ് ആയാൽ\nശ്രദ്ധിക്കുക.', topics.CTAS['pay'][1], theme='faq',
 cap_ml='കേരളത്തിലെ ബിസിനസ്സുകളിൽ സ്റ്റാഫ് കൂടുമ്പോൾ പിഎഫ് നിയമങ്ങൾ അറിയുക.',
 cap_en='Know the EPF employee count rules for your Kerala business.',
 cap_mg='Kerala business owner, know the EPF staff count rules.')

duo('pyt037', 'salary_split', 'A', 'teashop', 'ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?', [('A', 'wide', 'വിഷ്ണൂ, ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?'), ('V', 'V', 'അനൂ, അലവൻസ് അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ അത് കൂട്ടും.'), ('A', 'A', 'അതുകൊണ്ട് ശ്രദ്ധിക്കേണ്ടത് എന്താണ്?'), ('V', 'wide', 'തുക കൃത്യമായി കണക്കാക്കണം.'), ('V', 'V', 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക.'), ('A', 'wide', 'ഞാൻ ഇത് സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കുക.', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ശമ്പള വിഭജനം നടത്തുമ്പോൾ ബിസിനസ് ഉടമകൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യം.',
 cap_en='Important salary split rule for business owners in Kerala.',
 cap_mg='Send this to your friend starting a new shop in Kerala.')

