# co: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('klt025', 'no_staff_shop', 'A', 'shop', '3 കാര്യങ്ങൾ: ഷോപ്പ്സ് ആക്റ്റ്\nരജിസ്ട്രേഷൻ എങ്ങനെ', [('A', 'wide', 'സുരേഷേ, സ്റ്റാഫ് ഇല്ലാത്ത കടയുടെ രജിസ്ട്രേഷൻ'), ('V', 'V', 'ബിനൂ, ഷോപ്പ്സ് ആക്റ്റ് രജിസ്ട്രേഷൻ എല്ലാം സ്റ്റാഫ് ഇല്ലാതെ ചെയ്യാം'), ('A', 'A', 'എവിടെ, എപ്പോൾ അപേക്ഷിക്കണം?'), ('V', 'wide', 'LCAS പോർട്ടലിൽ ഓൺലൈൻ ഫോമും ലോക്കൽ ലൈസൻസ് പകർപ്പും'), ('V', 'V', '60 ദിവസത്തിനുള്ളിൽ രജിസ്റ്റർ, വാർഷിക പുതുക്കൽ, പ്രൊഫഷണൽ ടാക്സ് ശ്രദ്ധിക്കുക'), ('A', 'wide', 'ഇന്ന് തന്നെ രജിസ്ട്രേഷൻ തുടങ്ങുന്നു')],
 'റജിസ്ട്രേഷൻ ഇല്ലാതെ കട\nപ്രവർത്തിക്കില്ല\nവർഷം തോറും പുതുക്കുക', topics.CTAS['co'][0], theme='tip',
 cap_ml='സ്റ്റാഫ് ഇല്ലാത്ത കടയ്ക്ക് ഷോപ്പ്സ് ആക്റ്റ് രജിസ്ട്രേഷൻ, GST, FSSAI, ട്രേഡ്\u200cമാർക്ക് വിവരങ്ങൾ. എളുപ്പം. നിങ്ങൾക്ക് എന്ത് ചോദ്യമുണ്ട്?',
 cap_en='Registration for a shop without staff, plus GST and trademark info. Easy steps. What’s your question?',
 cap_mg='Staff illaatha shopinu shops act registration, GST, trademark details. Easy aayi. Ningalude question parayu?')

