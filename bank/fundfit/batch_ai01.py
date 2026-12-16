# fundfit: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fft001', 'profitable_shop', 'B', 'shop', 'മരിയ, എന്റെ ഷോപ്പിന് ലോൺ എടുക്കണോ\nഇൻവെസ്റ്ററെ എടുക്കണോ?', [('A', 'wide', 'സുരേഷേ, ലോൺ എടുക്കുന്നത് എളുപ്പമെന്ന് തോന്നുന്നു?'), ('V', 'V', 'ബിനൂ, ലോൺ പലിശയോടെ തിരിച്ചടയ്ക്കണം, പക്ഷേ ഷെയർ നൽകേണ്ടതില്ല.'), ('A', 'A', 'എങ്കിൽ സ്റ്റോക്ക് കടമെടുത്താൽ എത്ര ചെലവ്?'), ('V', 'wide', 'സപ്ലയർ ക്രെഡിറ്റിന് വിലയും ഡിസ്\u200cകൗണ്ട് നഷ്ടവും, ലോൺ ചെലവിനേക്കാൾ കൂടുതലാകാം.'), ('V', 'V', 'ബിസിനസ് സ്ഥിരതയുള്ളതാണെങ്കിൽ, ലോൺ ഉപയോഗിക്കുക ലാഭകരം.'), ('A', 'wide', 'ഇപ്പോൾ ലോൺ അപേക്ഷിക്കാം, ഷോപ്പിന്റെ വളർച്ചയ്ക്കായി.')],
 'ലോൺ = ഷെയറില്ല\nസ്റ്റോക്ക് ക്രെഡിറ്റ് = മറഞ്ഞ\nചെലവ്', topics.CTAS['fundfit'][0], theme='tip',
 cap_ml='ബിസിനസ് വളർച്ചയ്ക്ക് ലോൺ ഒരു മാർഗം. ഷെയർ നൽകാതെ ലാഭം നിലനിർത്താം. ഈ വിവരങ്ങൾ സുഹൃത്തുക്കളുമായി പങ്കിടൂ?',
 cap_en='Loans can grow your business without giving equity. Keep profits intact. Share this with your friends?',
 cap_mg='Loans can grow your business without giving equity. Keep profits intact. Share this with your friends?')

