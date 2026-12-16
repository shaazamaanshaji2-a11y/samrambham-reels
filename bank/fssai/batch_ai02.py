# fssai: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd005', 'home_baker', 'B', 'home', 'ഹോം ബേക്കർക്ക് എഫ്എസ്എസ്എഐ വേണോ?', [('A', 'wide', 'അരുണേ, ഹോം ബേക്കർക്ക് എഫ്എസ്എസ്എഐ വേണോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, 1.5 കോടി വരെ വരുമാനമുള്ളവർക്കും രജിസ്ട്രേഷൻ മതിയാകും.'), ('A', 'A', 'പിന്നെ ലൈസൻസ് എപ്പോൾ വേണ്ട?'), ('V', 'wide', '1.5 കോടി മുകളിൽ വരുമാനമുള്ളവർക്ക് സ്റ്റേറ്റ് ലൈസൻസ്, 50 കോടി മുകളിൽ സെൻട്രൽ.'), ('V', 'V', 'രജിസ്ട്രേഷനു ശേഷം 1 ഏപ്രിൽ 2026 മുതൽ പുതുക്കൽ ആവശ്യമില്ല.'), ('A', 'A', 'അത് എങ്ങനെ പരിശോധിക്കാം?'), ('V', 'wide', 'FoSCoS ൽ രജിസ്ട്രേഷൻ നമ്പർ പരിശോധിച്ച് കാലാവധി നോക്കൂ.'), ('A', 'wide', 'ഇപ്പോൾ രജിസ്റ്റർ ചെയ്യും.')],
 'രജിസ്ട്രേഷൻ, ലൈസൻസ്, ഒന്ന്\nബേക്കിംഗ്, സുരക്ഷ', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ഹോം ബേക്കർമാർക്കായി FSSAI രജിസ്ട്രേഷൻ ആവശ്യകതകൾ. 1.5 കോടി വരെ വരുമാനമുള്ളവർക്ക് രജിസ്ട്രേഷൻ മതി. നിങ്ങൾക്ക് ഇത് അറിയാമോ?',
 cap_en='Home bakers, FSSAI registration details. Up to 1.5 crore turnover, registration is enough. Do you know this?',
 cap_mg='Home bakers, FSSAI registration details. Up to 1.5 crore turnover, registration is enough. You know this?')
