# acc: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd003', 'nil_filer', 'A', 'office', 'സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി\nറിട്ടേൺ ഫയൽ ചെയ്യണോ?', [('A', 'wide', 'രാഹുലേ, ജിഎസ്ടി പോർട്ടലിൽ വിൽപ്പന ഇല്ല, എന്ത് ചെയ്യണം?'), ('V', 'V', 'നേഹേ, വില്പന ശൂന്യമായാലും, നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണം, നിയമം ആവശ്യപ്പെടുന്നു.'), ('A', 'A', 'പക്ഷേ, ഇതു ചെയ്യാതെ എന്ത് പ്രശ്നം?'), ('V', 'wide', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും, തിരുത്താൻ കഴിയില്ല.'), ('V', 'V', 'കൂടാതെ, GSTR‑1‑യിൽ നിന്നുള്ള സെയിൽ ഡാറ്റ GSTR‑3B‑യിലേക്ക് ലോക്ക് ആണ്, അതു പരിശോധിക്കണം.'), ('A', 'wide', 'ഇപ്പോൾ ഞാൻ നിൽ റിട്ടേൺ ഫയൽ ചെയ്ത് പരിശോധിക്കും.')],
 'നിൽ റിട്ടേൺ = നിയമം പാലിക്കൽ\nപിന്നീട് പ്രശ്നം ഒഴിവാക്കാം', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജിഎസ്\u200cടി നിൽ റിട്ടേൺ ഫയൽ ചെയ്യുന്നത് നിയമപരമാണ്. പോർട്ടൽ മൂന്ന് വർഷം കഴിഞ്ഞാൽ ബ്ലോക്ക് ചെയ്യും. നിങ്ങൾക്കും നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണോ?',
 cap_en='Filing a nil GST return is mandatory by law. The portal blocks after three years. Will you file yours?',
 cap_mg='GST nil return file cheyyuka mandatory aanu. Portal 3 varsham kazhinju block aakum. Neeyum file cheyyumo?')

duo('acd004', 'small_trader_acc', 'A', 'shop', 'അക്കൗണ്ടന്റ് ഇല്ലാതെ നിങ്ങളുടെ കണക്ക്\nഎങ്ങനെ സൂക്ഷിക്കാം?', [('A', 'wide', 'സുരേഷേ, കടയിൽ അക്കൗണ്ടന്റ് ഇല്ല, ഞാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ബിനൂ, ലളിതമായ അക്കൗണ്ട് ബുക്ക് അല്ലെങ്കിൽ ഡിജിറ്റൽ ആപ്പ് ഉപയോഗിക്കുക.'), ('A', 'A', 'പക്ഷേ, ഡാറ്റ സുരക്ഷിതമോ?'), ('V', 'wide', 'ക്ലൗഡ് അടിസ്ഥാനമാക്കിയ ആപ്പുകൾ സ്വയം ബാക്കപ്പ് എടുക്കും, നഷ്ടം ഇല്ല.'), ('V', 'V', 'മാസംതോറും വരുമാനം, ചെലവ്, നികുതി സംഗ്രഹം നോക്കാൻ എളുപ്പം.'), ('A', 'wide', 'ഇപ്പോൾ ഞാൻ ഒരു ആപ്പ് ഡൗൺലോഡ് ചെയ്ത് തുടങ്ങും.')],
 'കട തുടങ്ങുന്ന സുഹൃത്തിനേ അയക്കൂ\nഅവന്\u200d ഉടന്\u200d തുടങ്ങും', topics.CTAS['acc'][1], theme='crm',
 cap_ml='അക്കൗണ്ടന്റ് ഇല്ലാതെ സ്വയം കണക്കു സൂക്ഷിക്കാൻ മാർഗം. ഡിജിറ്റൽ ആപ്പുകൾ സുരക്ഷിതവും സൗകര്യവുമാണ്. കട തുടങ്ങുന്ന സുഹൃത്തിനേ ഇത് അയക്കൂ',
 cap_en='How to keep accounts without an accountant. Digital apps are safe and easy. Send this to a friend opening a shop.',
 cap_mg='Accountant illathe accounts manage cheyyan easy method. Digital apps safe aanu. Kad thudangunna suhruthine send cheyyu')

duo('act005', 'new_company_acc', 'A', 'classroom', '3 കാര്യം: ജിഎസ്ടി നിൽ ഫയൽ ചെയ്യേണ്ടത്', [('A', 'wide', 'ആദർശേ, ഞാൻ പുതിയ ബിസിനസ്, ജിഎസ്ടി നിൽ എന്ത് ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നിമ്മീ, മുതൽ, ശൂന്യ വിൽപ്പനയിലും റിട്ടേൺ ഫയൽ ചെയ്യുക, നിയമം ആവശ്യപ്പെടുന്നു.'), ('A', 'A', 'എന്താണ് ഏറ്റവും പ്രധാനപ്പെട്ടത്?'), ('V', 'wide', 'പോർട്ടലിൽ 3 വർഷം കഴിഞ്ഞാൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും, അതിനാൽ സമയംമുടങ്ങാതെ ഫയൽ ചെയ്യുക.'), ('V', 'V', 'GSTR‑1‑യിലെ സെയിൽ ഡാറ്റ GSTR‑3B‑യിലേക്ക് ലോക്ക് ആകുന്നതു പരിശോധിക്കുക, മാറ്റങ്ങൾ വേണ്ടെങ്കിൽ.'), ('A', 'wide', 'ഇപ്പോൾ ഞാൻ ഷെഡ്യൂൾ പരിശോധിച്ച് നിൽ റിട്ടേൺ സമർപ്പിക്കും.')],
 'നിൽ റിട്ടേൺ = നിയമം പാലിക്കൽ\nപിന്നീട് തടസ്സമില്ല', topics.CTAS['acc'][1], theme='tip',
 cap_ml='ജിഎസ്ടി നിൽ ഫയൽ ചെയ്യാൻ മൂന്ന് പ്രധാന കാര്യങ്ങൾ. സമയം പാലിച്ച് ബ്ലോക്ക് ഒഴിവാക്കുക. നിങ്ങൾക്ക് ഏത് കൂടുതൽ ഉപകാരപ്രദം?',
 cap_en='Three key points for filing a nil GST return. File on time to avoid portal block. Which tip helps you most?',
 cap_mg='GST nil return file cheyyan three key points. Timeil file cheythal portal block avoid cheyyam. Evide tip ninte help cheyyum?')

