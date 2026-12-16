# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpt006', 'expansion', 'A', 'teashop', '3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട്\nറിജക്ട് ആകാതിരിക്കാൻ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട് റിജക്ട് ആകാതിരിക്കാൻ.'), ('V', 'V', 'അനൂ, ഒന്നാമത്, കണക്കുകൾ പെരുപ്പിച്ചു കാട്ടരുത്.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'എല്ലാ രേഖകളിലെയും വിവരങ്ങൾ ഒത്തുപോകണം.'), ('V', 'V', 'മൂന്നാമത്, തിരിച്ചടവ് ശേഷി കൃത്യമായി കാണിക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഇനി മുതൽ ശ്രദ്ധിക്കാം.')],
 'യാഥാർത്ഥ്യബോധമുള്ള കണക്കുകൾ\nനൽകുക\nഅപേക്ഷകൾ തള്ളപ്പെടുന്നത്\nഒഴിവാക്കാം', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ടിലെ അനാവശ്യമായ പെരുപ്പിച്ചു കാട്ടലുകൾ ഒഴിവാക്കുക. ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Tips to avoid rejection of project reports. Send this to someone who needs it.',
 cap_mg='Project reportil thettukal ozhivakkanulla vazhikal. Send this to your business friend.')

