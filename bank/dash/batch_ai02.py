# dash: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd010', 'sales_team', 'A', 'cafe', 'Daily owner nokkenda 5 numbers?', [('A', 'wide', 'റോഷാ, ഓണർ ഓരോ ദിവസം 5 പ്രധാന നമ്പറുകൾ മാത്രമേ നോക്കൂ എന്ന് ചിന്തിക്കുന്നു.'), ('V', 'V', 'ആൽവിനേ, അത് ഏത് നമ്പറുകൾ?'), ('A', 'A', 'വിൽപ്പന, എൻക്വയറീസ്, സ്റ്റോക്ക്, സ്റ്റാഫ്, ബ്രാഞ്ച് പ്രകടനം—ഡാഷ്ബോർഡിൽ ഒറ്റക്കാഴ്ച.'), ('V', 'wide', 'അങ്ങനെ നോക്കിയാൽ സമയം ലാഭം.')],
 '5 നമ്പർ\nഒറ്റ ദൃശ്യം', topics.CTAS['dash'][0], theme='new',
 cap_ml='വില്പന, എൻക്വയറീസ്, സ്റ്റോക്ക്, സ്റ്റാഫ്, ബ്രാഞ്ച്—എല്ലാം ഒരു സ്ക്രീനിൽ. നിങ്ങളുടെ ടീം ഇതു ഉപയോഗിക്കുമോ?',
 cap_en='All five key numbers on one screen. Will your team use it?',
 cap_mg='5 numbers on one screen. Use cheyyumo?')

