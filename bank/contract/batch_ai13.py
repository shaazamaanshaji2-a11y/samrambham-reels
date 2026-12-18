# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctt031', 'client_deal', 'B', 'office', '3 കാര്യം: ക്ലയന്റ് കരാറിൽ വേണ്ടത്', [('A', 'wide', 'രാഹുലേ, 3 കാര്യം: ക്ലയന്റ് കരാറിൽ വേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'നേഹേ, ജോലിയുടെ വ്യാപ്തി, പെയ്മെന്റ് നിബന്ധനകൾ, തർക്ക പരിഹാരം.'), ('A', 'A', 'ഇവ വേണമെന്നു പറയാൻ കാരണമെന്താണ്?'), ('V', 'wide', 'ഇവ ഇല്ലെങ്കിൽ ഭാവിയിൽ വലിയ തർക്കങ്ങൾ ഉണ്ടാകാം.'), ('V', 'V', 'ഇൻവെസ്റ്റർമാർ ഡ്യൂ ഡിലിജൻസ് സമയത്ത് ഇവ പരിശോധിക്കും.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ എന്റെ കരാർ പുതുക്കാം.')],
 'ശരിയായ കരാർ\nവലിയ പ്രശ്നങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['contract'][0], theme='tip',
 cap_ml='ക്ലയന്റ് കരാറിൽ നിർബന്ധമായും വേണ്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check out the three essential things needed in a client agreement. Send this information to your business-owner friend.',
 cap_mg='Client kararil nirbandhamayum venda moonu karyangal enthokkeyanennu nookku. Ee vivaram business cheyyunna ningalude suhruthinu ayachu kodukku.')

