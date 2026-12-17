# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmt029', 'distributor_route', 'B', 'teashop', '3 കാര്യം: സാധനങ്ങൾ വിൽക്കാൻ ഏത് വഴി?', [('A', 'wide', 'വിഷ്ണൂ, സാധനങ്ങൾ വിൽക്കാൻ ഏത് വഴിയാണ് നല്ലത്?'), ('V', 'V', 'അനൂ, ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ എന്ന് നോക്കാം.'), ('A', 'A', 'ഏതാണ് കൂടുതൽ എളുപ്പം?'), ('V', 'wide', 'കടകൾക്ക് നൽകるとき അവരുടെ മാർജിൻ കൂടി കൂട്ടണം.'), ('V', 'V', 'ആദ്യം ചെറിയ രീതിയിൽ വിപണിയിൽ എത്തിക്കുക.'), ('A', 'wide', 'ഞാൻ കണക്കുകൾ ഒന്ന് കൂടി നോക്കട്ടെ.')],
 'മാർജിൻ കണക്കാക്കി\nവില നിശ്ചയിക്കുക', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='കേരളത്തിൽ കടകൾ വഴിയോ നേരിട്ടോ സാധനങ്ങൾ വിൽക്കുമ്പോൾ വിലയും മാർജിനും കൃത്യമായി പാലിക്കുക. സംരംഭകർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന വിവരമാണിത്. കേരളത്തിൽ ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When selling through shops or directly in Kerala, calculate the margin properly. This is vital info for entrepreneurs. Send this to your business friends.',
 cap_mg='Kerala-yil shops vazhiyo neritto sadhanam vilkkumbol margin kanakku kuttuka. Send this to your business friends in Kerala.')

