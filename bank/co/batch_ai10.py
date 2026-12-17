# co: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('klt020', 'home_office', 'A', 'home', '3 കാര്യം: കടയുടെ ലൈസൻസ് നേടാൻ എളുപ്പം', [('A', 'wide', 'അരുണേ, 3 കാര്യം: കടയുടെ ലൈസൻസ് നേടാൻ എളുപ്പം'), ('V', 'V', 'സ്നേഹേ, ആദ്യമായി, നിങ്ങളുടെ ലോക്കൽ ബോഡി (പഞ്ചായത്ത്/മുനിസിപ്പാലിറ്റി) ലെ ലൈസൻസ് നേടുക.'), ('A', 'A', 'അതിനു ശേഷം?'), ('V', 'wide', 'പിന്നെ, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ LCAS വഴി 60 ദിവസത്തിനുള്ളിൽ ചെയ്യുക.'), ('V', 'V', 'പുതുക്കലിന്, സർട്ടിഫിക്കറ്റ് കാലാവധി അവസാനിക്കുന്നതിനു 30 ദിവസം മുമ്പ് ഓൺലൈൻ അപേക്ഷിക്കുക.'), ('A', 'wide', 'ഇവയെല്ലാം ചെയ്തു ഞാൻ ഇപ്പോൾ രജിസ്റ്റർ ചെയ്തു.')],
 'ലൈസൻസ് പൂർത്തിയാക്കൂ\nവ്യവസായം ഉറപ്പാക്കൂ', topics.CTAS['co'][0], theme='tip',
 cap_ml='ലോക്കൽ ബോഡി ലൈസൻസ്, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ, പുതുക്കൽ സമയം. എല്ലാം ഓൺലൈൻ. നിങ്ങളുടെ കടയുടെ ലൈസൻസ് ഇതിനകം തയ്യാറാണോ?',
 cap_en='Local body licence, Shops Act registration, renewal timing. All online. Is your shop licence ready?',
 cap_mg='ലോക്കൽ ബോഡി ലൈസൻസ്, ഷോപ്പ്സ് ആക്റ്റ് റജിസ്ട്രേഷൻ, റിന്യൂ ടൈമിംഗ്. ellam online. നിങ്ങളുടെ ഷോപ്പ് ലൈസൻസ് റെഡി ആണോ?')

