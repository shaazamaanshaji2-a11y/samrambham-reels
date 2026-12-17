# fundfit: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fft013', 'partnership_raise', 'A', 'office', '3 കാര്യം: ലോൺ ആണോ ഇൻവെസ്റ്റർ ആണോ\nനല്ലത്?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് വലുതാക്കാൻ ഇൻവെസ്റ്ററെയാണോ ലോണിനെയാണോ നോക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, ആദ്യമായി, ഇക്വിറ്റി കൊടുത്താൽ ഭാവിയിലെ എല്ലാ ലാഭത്തിലും പങ്കുനൽകണം.'), ('A', 'A', 'ലോൺ ആണെങ്കിലോ?'), ('V', 'wide', 'രണ്ടാമത്, ലോൺ ആണെങ്കിൽ പലിശയടച്ച് തീർത്താൽ ഉത്തരവാദിത്തം കഴിഞ്ഞു.'), ('V', 'V', 'മൂന്നാമത്, പാർട്ണർഷിപ്പ് ഫേമിൽ പുതിയ ആളിൽ നിന്ന് ഫണ്ട് എടുക്കാൻ LLP അല്ലെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ് ആക്കേണ്ടിവരും.'), ('A', 'wide', 'ഇനി ബിസിനസ് ഘടന നോക്കി തീരുമാനം എടുക്കാം.')],
 'ബിസിനസ് ലാഭം കൊടുക്കും മുൻപ്\nഫണ്ടിങ് രീതി കൃത്യമായി\nതിരഞ്ഞെടുക്കൂ', topics.CTAS['fundfit'][0], theme='tip',
 cap_ml='ബിസിനസ്സിലേക്ക് ഇൻവെസ്റ്ററെ കൊണ്ടുവരുമ്പോഴും ലോൺ എടുക്കുമ്പോഴും ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ. ബിസിനസ് ടൈപ്പ് അനുസരിച്ച് വേണം ഫണ്ട് കണ്ടെത്താൻ. നിങ്ങളുടെ ബിസിനസ് ഫണ്ടിങ് പ്ലാൻ എന്താണ്?',
 cap_en='3 essential things to consider between equity investors and bank loans for your business. Choose the right funding structure based on your entity type. What is your funding plan?',
 cap_mg='Businessilekk investorukale konduvarumbolum loan edukkumbolum sradhikkenda 3 karyangal. Business type anusarichu venam fund kandethan. Ningalude business funding plan enthannu?')

