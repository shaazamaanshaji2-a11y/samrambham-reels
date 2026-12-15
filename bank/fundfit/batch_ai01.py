# fundfit: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd001', 'profitable_shop', 'A', 'shop', 'ലോൺ എടുക്കണോ ഇൻവെസ്റ്റർ പോയ്ക്കണോ?', [('A', 'wide', 'സുരേഷേ, ഷോപ്പ് വിപുലമാക്കാൻ പണം വേണം. ലോൺ എടുക്കണോ ഇൻവെസ്റ്റർ പോയ്ക്കണോ?'), ('V', 'V', 'ബിനൂ, ലോൺ എടുത്താൽ ഇൻട്രസ്റ്റിൽ പേയ് ചെയ്ത് അതൊക്കെ. ഇൻവെസ്റ്റർ തന്നാൽ ഓഹരിയും മാസത്തെ ലാഭവും കിട്ടണം.'), ('A', 'A', 'എനിക്ക് മാസം സ്ഥിരം ലാഭം ഉണ്ട്. ഏതാണ് നല്ലത്?'), ('V', 'wide', 'സ്ഥിരമായ ബിസിനസിനാണെങ്കിൽ ലോൺ നല്ലതാണ്. ഇൻവെസ്റ്റർ വേറെ ഒന്നും വേണ്ട, മാത്രം വളർച്ചയും പലിശയും നോക്കും.'), ('V', 'V', 'പലിശയും ഓഹരിയും താരതമ്യം ചെയ്തിട്ട് തീരുമാനിക്കൂ. ഓഹരി തരുമ്പോൾ പൂർണ്ണ നിയന്ത്രണം നഷ്ടമാകും.'), ('A', 'wide', 'പലിശയും ഓഹരിയും താരതമ്യം ചെയ്ത് തീരുമാനിക്കാം.')],
 'ലോൺ എടുത്താൽ\nബിസിനസ് നിങ്ങളുടേതാണ്', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='ലോൺ എടുക്കണോ ഇൻവെസ്റ്റർ പോയ്ക്കണോ? സ്ഥിരമായ ലാഭമുള്ള ബിസിനസുകൾക്ക് ലോൺ തുല്യമാണ്. ഓഹരിയും പലിശയും താരതമ്യം ചെയ്യൂ.\nനിങ്ങളുടെ ബിസിനസിനായി ഏതാണ്?',
 cap_en='Loan or investor? For steady businesses, loans are often better. Compare interest vs equity share.\nWhat will you choose?',
 cap_mg='Loan edukkano investor poikkano? Steady business-ku loan thulyam. Interest vs equity compare cheyyu.\nNingalude business-ku etho?')

duo('fft007', 'returnee_expand', 'B', 'gulfoffice', '3 കാര്യം: ബിസിനസ് വിപുലമാക്കുമ്പോൾ', [('A', 'wide', 'ആസിഫേ, ബിസിനസ് വിപുലമാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യം എന്താണ്?'), ('V', 'V', 'ഷഹാനേ, ഒന്ന്: പ്രൊജക്റ്റ് റിപ്പോർട്ട് ശരിയാക്കി ഒരുക്കുക. ബാങ്കിനും സ്കീമിനും ഉപയോഗിക്കാം.'), ('A', 'A', 'രണ്ട് എന്താണ്?'), ('V', 'wide', 'രണ്ട്: സ്കീമിന്റെ യോഗ്യത പരിശോധിക്കുക. PMEGP പുതിയ യൂണിറ്റിനാണ്, വിപുലീകരണത്തിന് അല്ല.'), ('A', 'A', 'മൂന്ന് എന്താണ്?'), ('A', 'wide', 'മൂന്ന്: ലോൺ/ഇൻവെസ്റ്റർ തീരുമാനിക്കുമ്പോൾ ലാഭ ഓഹരിയും പലിശയും താരതമ്യം ചെയ്യുക.')],
 'വിപുലീകരണത്തിന്\nപ്രൊജക്റ്റ് റിപ്പോർട്ട്', topics.CTAS['fundfit'][0], theme='tip',
 cap_ml='ബിസിനസ് വിപുലമാക്കുമ്പോൾ 3 കാര്യം. പ്രൊജക്റ്റ് റിപ്പോർട്ട്, യോഗ്യത, പലിശ/ഓഹരി താരതമ്യം.\nനിങ്ങൾ വിപുലീകരിക്കുന്നുണ്ടോ?',
 cap_en='3 things for expansion. Project report, eligibility, interest/equity compare.\nAre you expanding?',
 cap_mg='Business vipulamaakkumbaari 3 kaaryam. Project report, yogyatha, interest/equity compare.\nNingal vipuleekarikkundo?')

