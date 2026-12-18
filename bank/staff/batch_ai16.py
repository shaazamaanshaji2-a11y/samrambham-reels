# staff: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd033', 'staff_left', 'B', 'office', 'സ്റ്റാഫ് ജോലി വിട്ട്\nമറ്റ് ബിസിനസ് തുടങ്ങിയാൽ തടയാൻ\nപറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ സ്ഥാപനത്തിൽ ജോലി ചെയ്തയാൾ ഇതേ ബിസിനസ് തുടങ്ങിയാൽ കേസ് കൊടുക്കാമോ?'), ('V', 'V', 'നേഹേ, ഇന്ത്യൻ കോൺട്രാക്ട് ആക്ട് സെക്ഷൻ 27 പ്രകാരം പോസ്റ്റ് എംപ്ലോയ്മെന്റ് നോൺ കോംപീറ്റ് നടപ്പിലാക്കാൻ കഴിയില്ല.'), ('A', 'A', 'അപ്പോൾ സ്റ്റാഫ് കസ്റ്റമറെ കൊണ്ടുപോയാൽ എങ്ങനെ തടയും?'), ('V', 'wide', 'ജോലിയിലുള്ളപ്പോൾ കോൺഫിഡൻഷ്യാലിറ്റിയും ഡാറ്റ സംരക്ഷണവും കരാറിൽ വ്യക്തമായി ഉൾപ്പെടുത്തണം.'), ('V', 'V', 'സ്ഥാപനത്തിന്റെ ഐപി അസൈൻമെന്റും ഡാറ്റ തിരിച്ചേൽപ്പിക്കുന്നതും നിർബന്ധമാക്കാം.'), ('A', 'wide', 'അപ്പോ സ്റ്റാഫിന് ശരിയായ അഗ്രിമെന്റ് ഉണ്ടാക്കുകയാണ് വഴി അല്ലേ?')],
 'ബിസിനസ് നടത്തുന്ന കൂട്ടുകാരന്\nഈ വിവരം അയച്ചു കൊടുക്കൂ.', topics.CTAS['staff'][0], theme='faq',
 cap_ml='കേരളത്തിൽ ബിസിനസ് നടത്തുമ്പോൾ സ്റ്റാഫ് അഗ്രിമെന്റ് കൃത്യമായി തയ്യാറാക്കേണ്ടത് അത്യാവശ്യമാണ്. തൊഴിൽ കരാറുകളിലെ നിയമപരമായ കാര്യങ്ങൾ അറിയാൻ ഈ വീഡിയോ സഹായിക്കും. ബിസിനസ് നടത്തുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn about staff agreements and legal protections for businesses in Kerala. Share this with a friend running a business.',
 cap_mg='Kerala business nadathumbol staff agreement krithyamayi thayaarakkanam. Business nadathunna koottukaaranu ithu ayachu kodukkoo.')

duo('sft035', 'training_bond', 'A', 'office', '3 കാര്യം:\nസ്റ്റാഫിന് ബോണ്ട് വയ്ക്കുമ്പോൾ\nഅറിയേണ്ടത്', [('A', 'wide', 'രാഹുലേ, കമ്പനിയിലെ ട്രെയിനിംഗ് കഴിഞ്ഞു പോകുന്ന സ്റ്റാഫിൽ നിന്ന് വലിയ തുക വാങ്ങി വയ്ക്കാമോ?'), ('V', 'V', 'നേഹേ, ഇല്ല, സെക്ഷൻ 74 പ്രകാരം യഥാർത്ഥത്തിൽ ട്രെയിനിംഗിനായി ചിലവായ തുകയേ ഈടാക്കാൻ കഴിയൂ.'), ('A', 'A', 'അപ്പോ വലിയ തുക ബോണ്ടിൽ എഴുതിയാൽ കിട്ടില്ലേ?'), ('V', 'wide', 'കോടതികളിൽ ന്യായമായ നഷ്ടപരിഹാരം മാത്രമേ അനുവദിക്കൂ.'), ('V', 'V', 'അതുകൊണ്ട് കൃത്യമായ ചിലവുകളുടെ കണക്ക് രേഖപ്പെടുത്തി വയ്ക്കണം.'), ('A', 'wide', 'എന്നാൽ ഇനി ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ച് ബോണ്ട് തയ്യാറാക്കാം.')],
 'കൃത്യമായ കണക്കുകൾ\nനിയമപരമായ സംരക്ഷണം', topics.CTAS['staff'][0], theme='tip',
 cap_ml='കേരളത്തിൽ ബിസിനസ് സ്ഥാപനങ്ങളിൽ ട്രെയിനിംഗ് ബോണ്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട നിയമപരമായ കാര്യങ്ങൾ. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Important legal facts about training bonds for employee management in Kerala businesses. Do you have training bonds in your company?',
 cap_mg='Business-il training bond tayarakkumbol dhyanikkenda karyangal. Ningalude company-il training bond undo?')

