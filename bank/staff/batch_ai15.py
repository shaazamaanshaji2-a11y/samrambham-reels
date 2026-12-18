# staff: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd032', 'training_bond', 'B', 'cafe', 'ട്രെയിനിംഗ് ബോണ്ട് വച്ചാൽ മുഴുവൻ\nതുകയും കിട്ടുമോ?', [('A', 'wide', 'റോഷാ, ട്രെയിനിംഗ് കഴിഞ്ഞ ഉടൻ സ്റ്റാഫ് പോയാൽ ബോണ്ടിലെ മുഴുവൻ തുകയും ഈടാക്കാമല്ലോ?'), ('V', 'V', 'ആൽവിനേ, ഇല്ല, ബോണ്ടിലെ മുഴുവൻ തുകയും കോടതി വഴി കിട്ടണം എന്നില്ല.'), ('A', 'A', 'അതെന്താണ് അങ്ങനെ? അഗ്രിമെന്റ് ഉണ്ടല്ലോ?'), ('V', 'wide', 'സെക്ഷൻ 74 പ്രകാരം സ്ഥാപനത്തിന് ഉണ്ടായ യഥാർത്ഥ നഷ്ടം അല്ലെങ്കിൽ ട്രെയിനിംഗ് ചെലവ് മാത്രമേ ഈടാക്കാനാകൂ.'), ('V', 'V', 'അതുകൊണ്ട് ന്യായമായ തുകയും നിബന്ധനകളും മാത്രം ബോണ്ടിൽ വയ്ക്കുക.'), ('A', 'wide', 'എന്നാൽ ലീഗൽ വിദഗ്ധനോട് ചോദിച്ച് അഗ്രിമെന്റ് മാറ്റാം.')],
 'ട്രെയിനിംഗ് ബോണ്ടിൽ\nന്യായമായ തുക മാത്രം', topics.CTAS['staff'][0], theme='crm',
 cap_ml='ബിസിനസ് സ്ഥാപനങ്ങളിൽ ട്രെയിനിംഗ് ബോണ്ട് വയ്ക്കുമ്പോൾ യഥാർത്ഥ ചെലവുകൾ മാത്രം ഉൾപ്പെടുത്താൻ ശ്രദ്ധിക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് സ്റ്റാഫ് നയങ്ങൾ പരിശോധിക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ?',
 cap_en='Training bonds in Indian contract law only allow reasonable compensation for actual training expenses under Section 74. Ensure your agreements are valid. What are your thoughts on training bonds?',
 cap_mg='Training bond vekkumpol actual cost mathrame claim cheyyaan pattukayullu. Legal advice sweekarikkoo. Ningalude abhiprayam comment cheyyoo?')
