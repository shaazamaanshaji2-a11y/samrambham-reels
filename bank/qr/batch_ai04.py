# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd018', 'restaurant', 'B', 'cafe', 'ക്യൂആർ കോഡ് ഉപയോഗിക്കാൻ ആപ്പുകൾ വേണോ?', [('A', 'wide', 'റോഷാ, ഫോണിൽ വേറെ ആപ്പുകൾ ഡൗൺലോഡ് ചെയ്യേണ്ടി വരുമോ?'), ('V', 'V', 'ആൽവിനേ, ചില കസ്റ്റമേഴ്സിന് അത് ബുദ്ധിമുട്ടല്ലേ?'), ('A', 'A', 'സ്കാനർ മാത്രം മതിയാകും വെബ്സൈറ്റ് തുറക്കാൻ.'), ('V', 'wide', 'ആപ്പുകൾ ഒന്നും തന്നെ ഡൗൺലോഡ് ചെയ്യേണ്ടതില്ല.')],
 'ആപ്പുകൾ ഇല്ലാതെ തന്നെ\nവെബ്സൈറ്റ് തുറന്ന് നോക്കാം', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ക്യൂആർ കോഡ് സ്കാൻ ചെയ്യാൻ ആപ്പുകൾ ഡൗൺലോഡ് ചെയ്യേണ്ടതുണ്ടോ? ഇല്ല, ക്യാമറ മാത്രം മതി. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do customers need to download apps to scan a QR code? No, phone cameras are enough. Send this to a friend starting a new business.',
 cap_mg='QR code scan cheyyan appukal download cheyyendathundo? Illa, camera mathram mathi. Puthiya business thudanguna suhruthinu ithu ayachu kodukku.')

