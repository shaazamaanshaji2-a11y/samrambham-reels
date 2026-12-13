# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd046', 'spices_export', 'B', 'office', 'ഓൺ സൈറ്റ് വേണോ മാർക്കറ്റ്പ്ലേസ്?', [('A', 'wide', 'രാഹുലേ, സ്വന്തം വെബ്സൈറ്റിൽ വിൽക്കുന്നത് നല്ലതാണോ'), ('V', 'V', 'നേഹേ, വലിയ പ്ലാറ്റ്\u200cഫോമുകൾ ഉപയോഗിച്ചാലോ?'), ('A', 'A', 'സ്വന്തം സൈറ്റിൽ കസ്റ്റമേഴ്സ് സ്വന്തമാകും'), ('V', 'wide', 'വ്യാപാരത്തിന് സ്വന്തം ബ്രാൻഡ് വേണം')],
 'സ്വന്തം ബ്രാൻഡ്\nഏറ്റവും പ്രധാനം', topics.CTAS['shop'][0], theme='crm',
 cap_ml='സ്വന്തം വെബ്സൈറ്റ് വേണോ അതോ മാർക്കറ്റ്പ്ലേസ് വേണോ? ബിസിനസ് വളർത്താൻ എന്ത് ചെയ്യണം? പുതിയതായി തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Own website or marketplace? What is better for business growth? Send this to a friend starting out.',
 cap_mg='Own website venam atho marketplace venam? Business valarthan enthu cheyyanam? Puthiyayi thudangunna koottukarkku ayachu kodukku.')
