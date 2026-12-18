# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmt023', 'd2c_brand', 'B', 'office', '3 കാര്യം: ട്രേഡ്മാർക്ക് അപേക്ഷ\nനൽകുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, 3 കാര്യം: ട്രേഡ്മാർക്ക് അപേക്ഷ നൽകുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ഒന്ന്, നാല്പത്തിയഞ്ച് ക്ലാസുകളിൽ നിങ്ങളുടെ വിഭാഗം തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, അപേക്ഷ നൽകിയ ശേഷം ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('V', 'V', 'മൂന്ന്, എതിർപ്പ് വന്നാൽ മുപ്പത് ദിവസത്തിനകം മറുപടി നൽകണം.'), ('A', 'A', 'മറുപടി വൈകിയാൽ എന്താകും?'), ('V', 'wide', 'അപേക്ഷ തള്ളിക്കളയാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'ഞാൻ ഈ വിവരങ്ങൾ ഓർത്തു വെക്കാം.')],
 'കൃത്യസമയത്ത് മറുപടി നൽകുക\nനടപടികൾ പാലിക്കുക.', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷ നൽകുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three important things to know when filing a trademark application. Send this to your business friend.',
 cap_mg='Trademark abpeksha nalkumpol arinjirikkanada moonu pradhana karyangal. Ee vivaram business cheyyuna suhruthinu ayachu kodukkoo.')

