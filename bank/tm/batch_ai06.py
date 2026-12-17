# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmt014', 'salon_clinic', 'B', 'cafe', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന്\nമുമ്പ് നോക്കേണ്ടത്', [('A', 'wide', 'റോഷാ, ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന് മുമ്പ് ഞാൻ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം നിങ്ങളുടെ ബിസിനസ് വരുന്ന ക്ലാസ് കണ്ടെത്തണം.'), ('A', 'A', 'ക്ലാസ് എന്ന് പറഞ്ഞാൽ?'), ('V', 'wide', 'ട്രേഡ്മാർക്കിൽ മൊത്തം 45 ക്ലാസുകൾ ഉണ്ട്, അതിൽ ശരിയായത് തിരഞ്ഞെടുക്കണം.'), ('V', 'V', 'ഒബ്ജക്ഷൻ വന്നാൽ മുപ്പത് ദിവസത്തിനകം മറുപടി നൽകണം.'), ('A', 'wide', 'ഇക്കാര്യങ്ങൾ ഞാൻ ഓർത്തു വെക്കാം.')],
 'ശരിയായ ക്ലാസ് തിരഞ്ഞെടുക്കുക\nഉറപ്പായി ഫയൽ ചെയ്യുക', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='3 important things to know before applying for a trademark for your business.',
 cap_mg='Trademark cheyyumpol arinjirikkanulla 3 pradhaana karyangal enthokkeyanu?')

