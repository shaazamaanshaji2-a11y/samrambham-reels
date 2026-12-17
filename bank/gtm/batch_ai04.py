# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmd010', 'b2b_service_gtm', 'A', 'office', 'പ്രോഡക്റ്റ് റെഡി, പക്ഷേ സെയിൽ ഇല്ല', [('A', 'wide', 'രാഹുലേ, പ്രോഡക്റ്റ് റെഡി, പക്ഷേ സെയിൽ ഇല്ല എന്താണ് തെറ്റ്?'), ('V', 'V', 'നേഹേ, കസ്റ്റമറുടെ ഒരു പ്രധാന പ്രശ്നം പരിഹരിക്കുന്നുണ്ടോ എന്ന് നോക്കണം.'), ('A', 'A', 'ഞങ്ങൾ അത് ശ്രദ്ധിച്ചിരുന്നില്ല.'), ('V', 'wide', 'ആദ്യം ഒരു പ്രധാന ചാനൽ വഴി മാത്രം വിപണനം നടത്തുക.'), ('V', 'V', 'ഓരോ കസ്റ്റമറെയും കിട്ടാനുള്ള ചെലവ് കണക്കാക്കണം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഈ രീതികൾ പരിശോധിക്കാം.')],
 'സെയിൽസ് കുറവാണെങ്കിൽ\nഈ വഴി നോക്കൂ', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='ബിസിനസ്സിൽ സെയിൽസ് കുറവാണെങ്കിൽ ഈ കാര്യം ശ്രദ്ധിക്കൂ. ഇത് ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Sales low in business? Check this tip. Share with a business friend.',
 cap_mg='Businessil sales koravanel ee karyam shradhikkoo. Ithu business cheyyunna friendinu send cheyyoo.')
