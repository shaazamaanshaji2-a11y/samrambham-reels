# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd030', 'homestay', 'A', 'hotellobby', 'നോ-ഷോ കുറക്കാൻ റിമൈൻഡർ എങ്ങനെ?', [('A', 'wide', 'ജെയ്സൺ, ബുക്ക് ചെയ്തവർ വരാതിരിക്കുന്നത് പ്രശ്നമാണ്.'), ('V', 'V', 'നീതൂ, ഇതിന് എന്താണ് പരിഹാരം?'), ('A', 'A', 'ഓട്ടോമാറ്റിക് റിമൈൻഡർ അയക്കാം.'), ('V', 'wide', 'കസ്റ്റമർ സമയം കൃത്യമായി എത്തും.')],
 'കൃത്യമായ റിമൈൻഡർ വഴി\nനഷ്ടം ഒഴിവാക്കാം', topics.CTAS['book'][0], theme='faq',
 cap_ml='നോ-ഷോ അഥവാ ബുക്ക് ചെയ്തിട്ട് വരാതിരിക്കുന്നത് എങ്ങനെ കുറയ്ക്കാം? ഓട്ടോമാറ്റിക് റിമൈൻഡറുകൾ സഹായിക്കും. നിങ്ങളുടെ ബിസിനസിൽ ഇത് ഉണ്ടോ?',
 cap_en='How to reduce no-shows with automated reminders. Keep your customers updated. Do you use this system?',
 cap_mg='No-show kurakkaan automated reminders engane help cheyyum? Customers-nu correct time-il alert kodukkaam. Ithu use cheyyarundo?')
