# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd024', 'salary_split', 'B', 'shop', 'ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?\nകട ഉടമയുടെ സംശയം', [('A', 'wide', 'സുരേഷേ, അലവൻസുകൾ കൂട്ടി ശമ്പളം പലതായി പിരിച്ചാൽ പിഎഫ് തുക കുറയ്ക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ബിനൂ, അത് നടക്കില്ല, കാരണം അമ്പത് ശതമാനത്തിൽ കൂടുതൽ ഉള്ള അലവൻസുകൾ വീണ്ടും വേതനത്തോടൊപ്പം കൂട്ടും.'), ('A', 'A', 'അപ്പോൾ കണക്കുകൾ മാറ്റിപ്പിടിക്കേണ്ടി വരുമല്ലോ.'), ('V', 'wide', 'അതെ, നിയമപരമായ രീതിയിൽ മാത്രം ശമ്പള ഘടന തയ്യാറാക്കുകയാണ് വേണ്ടത്.'), ('V', 'V', 'അല്ലാത്തപക്ഷം ലേബർ പരിശോധനകളിൽ വലിയ പിഴകൾ വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'ഞാൻ ഇത് അക്കൗണ്ടന്റുമായി ഉടൻ സംസാരിക്കാം.')],
 'ശമ്പളം വിഭജിച്ചാലും\nനിയമം മാറുകില്ല', topics.CTAS['pay'][1], theme='crm',
 cap_ml='ശമ്പളം പല വിഭാഗങ്ങളായി തിരിച്ച് പിഎഫ് കുറയ്ക്കാൻ നോക്കാമോ? നിയമപരമായ ഈ കാര്യം അറിയാൻ വീഡിയോ കാണൂ. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can you reduce PF by splitting salary into allowances? Understand the rules properly. Share this with a business owner friend.',
 cap_mg='Sambalam vibhajichal PF kurakkan pattumo? Niyamangal ariyan ee video kanuka. ee vivaram ninte business koottukaranu ayachu kodukku.')
