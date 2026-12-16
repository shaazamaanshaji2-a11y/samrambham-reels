# co: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('klt003', 'no_staff_shop', 'B', 'shop', '3 കാര്യങ്ങൾ: സ്റ്റാഫ് ഇല്ലാത്ത\nകടയ്ക്ക് ലൈസൻസ് വേണോ?', [('A', 'wide', 'സുരേഷേ, 3 കാര്യങ്ങൾ: സ്റ്റാഫ് ഇല്ലാത്ത കടയ്ക്ക് ലൈസൻസ് വേണോ?'), ('V', 'V', 'ബിനൂ, എല്ലാ കടകളും ഷോപ്പ്സ് ആക്റ്റ് രജിസ്ട്രേഷൻ ചെയ്യണം, ജീവനക്കാരുടെ എണ്ണം നോക്കാതെ.'), ('A', 'A', 'വർഷം പുതുക്കണം എന്നത് എങ്ങനെയാണു?'), ('V', 'wide', 'റജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് കാലാവധി അവസാനിക്കുമ്പോൾ LCAS-ൽ 30 ദിവസം മുമ്പ് പുതുക്കണം.'), ('V', 'V', 'പുതുക്കൽ ഓട്ടോമാറ്റിക് ആകും, പക്ഷേ അപേക്ഷ സമയം നഷ്ടമാക്കരുത്.'), ('A', 'wide', 'ഇപ്പൊൾ എന്റെ കട രജിസ്ട്രേഷൻ പരിശോധിക്കാം.')],
 'കട തുടങ്ങുന്ന\nഅവന്റെ കസിന്\u200d അയയ്ക്കൂ', topics.CTAS['co'][0], theme='tip',
 cap_ml='സ്റ്റാഫ് ഇല്ലാത്ത കടകൾക്കും ഷോപ്പ്സ് ആക്റ്റ് രജിസ്ട്രേഷൻ ആവശ്യമുണ്ട്. പുതുക്കൽ 30 ദിവസം മുൻപായി LCAS-ൽ ചെയ്യൂ. കസിന്\u200d അയക്കൂ.',
 cap_en='Even staff‑less shops need Shops Act registration. Renew 30 days early on LCAS. Send to your cousin.',
 cap_mg='Staff illa shop um Shops Act registration venam. Renew 30 days munpu LCAS il cheyyu. Cousin-ine send cheyyu.')

