# gtm: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmt003', 'local_shop_gtm', 'B', 'shop', 'പ്രോഡക്റ്റ് റെഡി, പക്ഷേ സെയിൽ ഇല്ല:\nഎന്താണ് തെറ്റ്?', [('A', 'wide', 'സുരേഷേ, പ്രോഡക്റ്റ് റെഡി, പക്ഷേ സെയിൽ ഇല്ല: എന്താണ് തെറ്റ്?'), ('V', 'V', 'ബിനൂ, ആദ്യമായി ലക്ഷ്യ ഉപഭോക്താവിന്റെ പ്രശ്നം തിരിച്ചറിയുക.'), ('A', 'A', 'പ്രശ്നം തിരിച്ചറിഞ്ഞാൽ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'അത് പരിഹരിക്കുന്നതിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കുക.'), ('V', 'V', 'ഒരു പ്രധാന ചാനൽ വഴി പരീക്ഷിച്ച് വിലയിരുത്തുക.'), ('A', 'wide', 'പ്രതികരണം എങ്ങനെ ശേഖരിക്കാം?')],
 'പ്രശ്നം തിരിച്ചറിയുക,\nപരിഹരിക്കുക\nചാനൽ പരീക്ഷിച്ച് പഠിക്കുക', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='പ്രോഡക്റ്റ് റെഡി, സെയിൽ ഇല്ല? പ്രശ്നം തിരിച്ചറിയുക.\nപരിഹാരത്തിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കുക.\nഇത് നിങ്ങളുടെ ബിസിനസ്സ് കൂട്ടുകാരനോട് അയയ്ക്കൂ?',
 cap_en='Product ready but no sales? Identify the problem.\nFocus on the solution.\nSend this to your business buddy?',
 cap_mg='Product ready but no sales? Identify problem.\nFocus solution.\nSend this to your business buddy?')

