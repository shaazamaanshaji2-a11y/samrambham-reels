# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyt014', 'salary_split', 'B', 'teashop', '3 കാര്യം: ശമ്പളം വിഭജിക്കുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, ശമ്പളം പലതായി വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?'), ('V', 'V', 'അനൂ, അങ്ങനെ കുറയ്ക്കാൻ നിയമപരമായി സാധിക്കില്ല.'), ('A', 'A', 'അലവൻസുകൾ കൂടുതലാണെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('V', 'wide', 'അമ്പത് ശതമാനത്തിൽ കൂടുതൽ ഉള്ളവ കൂട്ടിച്ചേർക്കും.'), ('V', 'V', 'തൊഴിൽ നിയമങ്ങൾ പാലിക്കാൻ ഇത് ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'ഞാൻ ശമ്പള ഘടന ഉടൻ പരിശോധിക്കാം.')],
 'ശമ്പളം വിഭജിക്കുമ്പോൾ\nനിയമങ്ങൾ കൃത്യമായി പാലിക്കുക', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ശമ്പളം വിഭജിക്കുമ്പോൾ കേരളത്തിലെ ബിസിനസ് ഉടമകൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. പിഎഫ് കണക്കാക്കുന്ന രീതി മനസ്സിലാക്കുക. ഇത് അറിയേണ്ട ബിസിനസ് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things business owners in Kerala must know when splitting salary. Understand how PF is calculated. Send this to your business friend who needs to know.',
 cap_mg='Sambalam vibhajikkumbol Keralathile business udamakal arinjirikkeenda moonu pradhana karyangal. PF kanakakkunna reethi manassilakkuka. Ithu ariyenda business suhruthinu ithu ayachu kodukku.')

