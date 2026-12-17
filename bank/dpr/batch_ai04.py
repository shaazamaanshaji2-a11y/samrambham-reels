# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpt009', 'expansion', 'B', 'cafe', '3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട്\nതയ്യാറാക്കാൻ', [('A', 'wide', 'റോഷാ, 3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആൽവിനേ, ഒന്ന്, ബിസിനസ് പ്ലാനും വിപണി സാധ്യതയും വ്യക്തമായി എഴുതുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, യന്ത്രസാമഗ്രികളുടെയും പ്രവർത്തന മൂലധനത്തിന്റെയും ചെലവുകൾ ചേർക്കുക.'), ('V', 'V', 'മൂന്ന്, തിരിച്ചടവ് ശേഷി കാണിക്കുന്ന കൃത്യമായ കണക്കുകൾ നൽകുക.'), ('A', 'wide', 'ഇത് ബാങ്കിൽ സമർപ്പിക്കുമ്പോൾ എന്ത് ശ്രദ്ധിക്കണം?')],
 'കൃത്യമായ വിവരങ്ങൾ\nഅംഗീകാരം നേടും', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ. ബിസിനസ് ചെയ്യുന്ന പ്രിയപ്പെട്ടവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three things to keep in mind while preparing a project report. Send this to your business friends.',
 cap_mg='Project report thayarakkumbol sreddikkenda moonu karyangal. Business cheyyunna frindsnu ithu ayച്ചു kodukku.')

