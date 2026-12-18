# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrt039', 'hiring_mistake', 'A', 'office', '3 കാര്യം: തെറ്റായ ആളെ ഒഴിവാക്കാൻ എന്ത്\nചെയ്യും?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ്സിൽ തെറ്റായ ആളെ ജോലിക്കെടുക്കാതിരിക്കാൻ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, 1. സ്ഥാനത്തിന് ആവശ്യമായ കഴിവുകൾ കൃത്യമായി നിശ്ചയിക്കുക.'), ('A', 'A', 'അടുത്ത കാര്യം എന്താണ്?'), ('V', 'wide', '2. മുൻകാല പരിചയം പരിശോധിക്കാൻ കൃത്യമായ റെഫറൻസ് നോക്കുക.'), ('V', 'V', '3. നിയമപരമായ അനുമതിയോടെ ബാക്ക്ഗ്രൗണ്ട് ചെക്ക് നടത്തുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ നഷ്ടം ഒഴിവാക്കാം.')],
 'ശരിയായ നിയമനം\nബിസിനസ്സ് വളർത്തും', topics.CTAS['hire'][0], theme='tip',
 cap_ml='കേരളത്തിൽ ബിസിനസ്സിലേക്ക് തെറ്റായ ആളെ തിരഞ്ഞെടുക്കാതിരിക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ നോക്കുക.',
 cap_en='Check these three points to avoid hiring the wrong person for your business in Kerala.',
 cap_mg='Kerala business-ilekku thettaya aale edukkathirikkaan ee moonu karyangal shradhikkuka.')

