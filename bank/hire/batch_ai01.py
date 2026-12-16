# hire: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd001', 'first_employee', 'A', 'office', 'പുതിയ കട ഉടമയ്ക്ക്: ആദ്യത്തെ\nസ്റ്റാഫിനെ എടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'രാഹുലേ, പുതിയ കട ഉടമയ്ക്ക്: ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, അവരുടെ ജോലി, കഴിവ്, സമയമിടം, റിപ്പോർട്ടിംഗ് എന്നിവ സ്പഷ്ടമാക്കുക.'), ('A', 'A', 'എന്ത് ചോദിക്കണം, എവിടെ കണ്ടെത്താം?'), ('V', 'wide', 'റഫറലുകൾ, ജോബ് പോർട്ടലുകൾ, ലിങ്ക്ഡിൻ ഉപയോഗിച്ച് അന്വേഷിക്കുക; ചുരുങ്ങിയ പ്രവർത്തി ടെസ്റ്റ് ചേർക്കുക.'), ('V', 'V', 'ലേബർ കോഡുകൾ അനുസരിച്ച്, എല്ലാ ജീവനക്കാരക്കും നിയമപത്രം വേണം; 50% മേൽ അനുവദനീയത വേതനത്തിൽ ചേർക്കണം.'), ('A', 'wide', 'ഇപ്പോൾ ഞാൻ ജോബ് വിവരണം തയ്യാറാക്കി, റഫറലുകൾ ചോദിക്കും.')],
 'ശരിയായ സ്റ്റാഫ്, വിജയത്തിന്റെ കീ\nപേപ്പർവർക്കും നിയമം പാലിച്ച്', topics.CTAS['hire'][0], theme='crm',
 cap_ml='കേരളത്തിൽ ലൈസൻസ്, GST, FSSAI, ട്രേഡ്\u200cമാർക്ക്, ലോൺ എന്നിവയുടെ പ്രാധാന്യം അറിയുക. ആദ്യത്തെ ജീവനക്കാരെ നിയമിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ ഇതാ. നിങ്ങൾക്ക് എന്താണ് ഏറ്റവും വലിയ ചോദ്യമെന്ന് പറയൂ?',
 cap_en='Learn the importance of licence, GST, FSSAI, trademark, loan in Kerala. Here are the key points when hiring your first employee. What is your biggest question?',
 cap_mg='Kerala-il licence, GST, FSSAI, trademark, loan importance ariyuka. First employee hire cheyyumbol nokkenda points ivide. Ningalude biggest question entha?')

duo('hrd002', 'shop_staff', 'A', 'shop', 'പുതിയ കട ഉടമയ്ക്ക്: കടയിലെ സ്റ്റാഫിന്\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണോ?', [('A', 'wide', 'സുരേഷേ, പുതിയ കട ഉടമയ്ക്ക്: കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണോ?'), ('V', 'V', 'ബിനൂ, ലേബർ കോഡുകൾ പ്രകാരം, എല്ലാ ജീവനക്കാരക്കും നിയമപത്രം നിർബന്ധം.'), ('A', 'A', 'എന്ത് വിവരങ്ങൾ ഉൾപ്പെടുത്തണം?'), ('V', 'wide', 'പദവി, ജോലി സമയം, വേതനം, റിപ്പോർട്ടിംഗ്, നിയമാവകാശങ്ങൾ എന്നിവ വ്യക്തമാക്കുക.'), ('V', 'V', 'ഇത് ഒഴിവാക്കുമ്പോൾ, ശിക്ഷയും തൊഴിലാളി അവകാശങ്ങളും ബാധിക്കും.'), ('A', 'wide', 'ഇപ്പോൾ ഞാൻ ടെംപ്ലേറ്റ് ഡൗൺലോഡ് ചെയ്ത് ഉപയോഗിക്കും.')],
 'നിയമം പാലിക്കുക, പ്രശ്നം\nഒഴിവാക്കുക\nഅമ്മയുടെ കടയ്ക്ക് ഇതു അയക്കൂ', topics.CTAS['hire'][1], theme='faq',
 cap_ml='കേരളത്തിൽ ബിസിനസ് ലൈസൻസ്, GST, FSSAI, ട്രേഡ്\u200cമാർക്ക്, ലോൺ എന്നിവയുടെ ആവശ്യമുണ്ട്. കടയിലെ സ്റ്റാഫിനുള്ള അപ്പോയിന്റ്മെന്റ് ലെറ്റർ എന്തിന് വേണ്ടെന്ന് അറിയൂ. അമ്മയുടെ കടയ്ക്ക് ഇത് അയക്കൂ',
 cap_en='Kerala businesses need licence, GST, FSSAI, trademark, loan. Learn why a shop staff appointment letter is necessary. Send this to your mother’s shop.',
 cap_mg='Kerala business-ukku licence, GST, FSSAI, trademark, loan vendiyirikkunnu. Shop staff appointment letter vendi ariyuka. Ammaude shop-ine ithu send cheyyuka.')

duo('hrt003', 'hiring_mistake', 'B', 'cafe', 'കഫേ ഉടമയ്ക്ക്: തെറ്റായ ആളെ\nഎടുക്കാതിരിക്കാൻ എന്ത് ചെയ്യും?', [('A', 'wide', 'റോഷാ, കഫേ ഉടമയ്ക്ക്: തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ എന്ത് ചെയ്യും?'), ('V', 'V', 'ആൽവിനേ, മുൻപ് ചെയ്ത പ്രവർത്തനങ്ങൾ, റഫറൻസ്, ചെറിയ പ്രോജക്ട് ടെസ്റ്റ് പരിശോധിക്കുക.'), ('A', 'A', 'ഇത് സമയം എടുക്കുമോ?'), ('V', 'wide', 'ശരിയായ തിരഞ്ഞെടുപ്പ് ദീർഘകാലം ചെലവ് കുറക്കും; തെറ്റായ ആളെ നിയമിക്കുന്നത് നിയമവിവാദങ്ങളും നഷ്ടവും വരുത്തും.'), ('V', 'V', 'പശ്ചാത്തല പരിശോധന, എഴുത്തു സമ്മതപത്രം, തൊഴിലവകാശം ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഇപ്പോൾ ഞാൻ ഈ ചുവടുകൾ പാലിച്ച് തിരഞ്ഞെടുപ്പ് ചെയ്യും.')],
 'ശരിയായ തിരഞ്ഞെടുപ്പ്, ബിസിനസ്\nസ്ഥിരത\nപടി പിടിച്ചു മുന്നേറൂ', topics.CTAS['hire'][0], theme='tip',
 cap_ml='കേരളത്തിൽ ബിസിനസ് തുടങ്ങാൻ ലൈസൻസ്, GST, FSSAI, ട്രേഡ്\u200cമാർക്ക്, ലോൺ എന്നിവ ശ്രദ്ധിക്കുക. തെറ്റായ ആളെ ഒഴിവാക്കാൻ ഈ ചുവടുകൾ പാലിക്കുക. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='When starting a business in Kerala, consider licence, GST, FSSAI, trademark, loan. Follow these steps to avoid hiring the wrong person. What do you think?',
 cap_mg='Kerala-il business thudangumbol licence, GST, FSSAI, trademark, loan nokkuka. Wrong person hire cheyyaruthu enna steps follow cheyyuka. Ningalude opinion entha?')

