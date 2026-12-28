# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fst045', 'home_baker', 'B', 'home', '3 കാര്യം: ഹോം ബേക്കർമാർ അറിയാൻ', [('A', 'wide', 'അരുണേ, ഹോം ബേക്കേഴ്സ് എഫ്എസ്എസ്എഐ എടുക്കേണ്ടി വരുമോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, ചെറിയ സംരംഭങ്ങൾക്കും ഇത് വേണം.'), ('A', 'A', 'ഇതിന് എത്ര വിറ്റുവരവ് വരെയാണ് പരിധി?'), ('V', 'wide', 'ഒന്നര കോടി രൂപ വരെ വിറ്റുവരവുള്ളവർക്ക് രജിസ്ട്രേഷൻ എടുക്കാം.'), ('V', 'V', 'ഈ നമ്പറും ഓഫീസിൽ പ്രദർശിപ്പിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ ശരിയാക്കാം.')],
 'രജിസ്ട്രേഷൻ നമ്പർ\nപ്രദർശിപ്പിക്കണം.', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='ഹോം ബേക്കേഴ്സും എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ എടുക്കണം. ഒന്നര കോടി രൂപ വരെ വിറ്റുവരവുള്ളവർക്ക് ഇത് ബാധകമാണ്. എഫ്എസ്എസ്എഐ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Home bakers must also take FSSAI registration. This applies to those with a turnover up to one and a half crore rupees. Comment FSSAI.',
 cap_mg='ഹോം ബേക്കേഴ്സും എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ എടുക്കണം. ഒന്നര കോടി രൂപ വരെ വിറ്റുവരവുള്ളവർക്ക് ഇത് ബാധകമാണ്. എഫ്എസ്എസ്എഐ എന്ന് കമന്റ് ചെയ്യൂ.')

