# co: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('klt015', 'new_shop', 'A', 'teashop', '3 കാര്യം: പുതിയ കട തുടങ്ങുമ്പോൾ\nലൈസൻസുകൾ', [('A', 'wide', 'വിഷ്ണൂ, പുതിയ കട തുടങ്ങുമ്പോൾ ഏതൊക്കെ ലൈസൻസുകൾ ആണ് ആദ്യം എടുക്കേണ്ടത്?'), ('V', 'V', 'അനൂ, മൂന്ന് പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിക്കണം, ആദ്യം തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് വേണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'സ്ഥാപനം തുറന്ന് അറുപത് ദിവസത്തിനകം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ പൂർത്തിയാക്കണം.'), ('V', 'V', 'മൂന്നാമതായി, ജിഎസ്ടി അല്ലെങ്കിൽ എഫ്എസ്എസ്എഐ എന്നിവ ആവശ്യാനുസരണം എടുക്കണം.'), ('A', 'wide', 'ഈ വിവരങ്ങൾ വളരെ ഉപകാരപ്രദമാണ്, നന്ദി.')],
 'ശരിയായ ലൈസൻസുകൾ നേടൂ\nബിസിനസ് സുരക്ഷിതമാക്കൂ', topics.CTAS['co'][0], theme='tip',
 cap_ml='കേരളത്തിൽ പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന ലൈസൻസ് വിവരങ്ങൾ. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential license tips for starting a new business in Kerala. Send this to your business friend.',
 cap_mg='Puthiya business thudangumbol arinjirikkanulla licence vivarangal. Ee vivaram koottukaranakk ayachu kodukku.')

