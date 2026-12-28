# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrd055', 'gulf_returnee', 'A', 'office', 'തിരിച്ചു വന്ന പ്രവാസിക്ക് ഏതൊക്കെ\nസ്കീമുകൾ ഉണ്ട്?', [('A', 'wide', 'രാഹുലേ, തിരിച്ചു വന്ന പ്രവാസിക്ക് ഏതൊക്കെ സ്കീമുകൾ ഉണ്ട്?'), ('V', 'V', 'നേഹേ, നോർക്ക വകുപ്പിന്റെ എൻഡിപിആർഇഎം വഴി വായ്പ കിട്ടും.'), ('A', 'A', 'എത്ര തുക വരെ വായ്പയായി ലഭിക്കും?'), ('V', 'wide', 'ഒരു ലക്ഷം മുതൽ മുപ്പത് ലക്ഷം രൂപ വരെയാണ്.'), ('V', 'V', 'നാല് വർഷത്തേക്ക് മൂന്ന് ശതമാനം പലിശ സബ്\u200cസിഡിയും ഉണ്ട്.'), ('A', 'wide', 'ഇത് ഏത് ബാങ്ക് വഴിയാണ് ലഭിക്കുന്നത്?')],
 'തിരിച്ചു വന്ന പ്രവാസിക്ക്\nസഹായകരമായ പദ്ധതിയാണിത്', topics.CTAS['nri'][1], theme='faq',
 cap_ml='തിരിച്ചു വന്ന പ്രവാസിക്ക് ഏതൊക്കെ സ്കീമുകൾ ഉണ്ട് എന്ന് നോക്കാം. നോർക്ക ലോൺ വിവരങ്ങൾ.',
 cap_en='Schemes for Gulf returnees in Kerala. Norka loan details.',
 cap_mg='Thirichu vanna pravasikku ethenkilum scheemukal undo. Norka loan details.')

duo('nrd056', 'nri_investing', 'B', 'gulfoffice', 'പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ\nഇൻവെസ്റ്റ് ചെയ്യാമോ?', [('A', 'wide', 'ആസിഫേ, പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ ഇൻവെസ്റ്റ് ചെയ്യാമോ?'), ('V', 'V', 'ഷഹാനേ, തീർച്ചയായും സാധിക്കും, എന്നാൽ നിയമങ്ങൾ പാലിക്കണം.'), ('A', 'A', 'എന്തൊക്കെ കാര്യങ്ങളാണ് പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ഓഹരികൾ നൽകി മുപ്പത് ദിവസത്തിനകം എഫ്സി ജിപിആർ നൽകണം.'), ('V', 'V', 'മാറ്റങ്ങൾ വരുമ്പോൾ അറുപത് ദിവസത്തിനകം എഫ്സി ടിആർഎസും വേണം.'), ('A', 'wide', 'ഇത് വൈകിയാൽ എന്തെങ്കിലും പ്രശ്നം വരുമോ?')],
 'വിദേശ നിക്ഷേപ നിയമങ്ങൾ\nകൃത്യമായി പാലിക്കുക', topics.CTAS['nri'][0], theme='crm',
 cap_ml='പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ ഇൻവെസ്റ്റ് ചെയ്യാമോ? നിയമങ്ങൾ അറിയുക.',
 cap_en='Can NRIs invest in Kerala businesses? FEMA compliance.',
 cap_mg='Pravasiyayi naattile businessil invest cheyyamo. FEMA rules.')

duo('nrt057', 'returnee_loan', 'B', 'home', '3 കാര്യം: പ്രവാസി ബിസിനസ് വായ്പ\nഎടുക്കുമ്പോൾ', [('A', 'wide', 'അരുണേ, ഗൾഫിൽ നിന്ന് വന്ന് ബിസിനസ് തുടങ്ങാൻ ലോൺ ഉണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, ഉണ്ട്, കുറഞ്ഞത് രണ്ട് വർഷം വിദേശത്ത് ജോലി ചെയ്തവർക്ക്.'), ('A', 'A', 'എങ്ങനെയാണ് ഈ വായ്പക്ക് അപേക്ഷിക്കേണ്ടത്?'), ('V', 'wide', 'പങ്കാളി ബാങ്കുകൾ വഴി നോർക്ക സ്കീമിൽ അപേക്ഷിക്കാം.'), ('V', 'V', 'പതിനഞ്ച് ശതമാനം ക്യാപിറ്റൽ സബ്\u200cസിഡിയും ഇതിൽ ഉൾപ്പെടുന്നു.'), ('A', 'wide', 'ലോൺ തുക എത്ര കാലം കൊണ്ട് തിരിച്ചടക്കണം?')],
 'ഗൾഫ് പ്രവാസികൾക്കായി\nഉള്ള ലോൺ വിവരങ്ങൾ ഗൾഫിലുള്ള\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['nri'][1], theme='tip',
 cap_ml='ഗൾഫിൽ നിന്ന് വന്ന് ബിസിനസ് തുടങ്ങാൻ ലോൺ ഉണ്ടോ? പ്രവാസി ലോൺ വിവരങ്ങൾ.',
 cap_en='Business loans for Gulf returnees in Kerala.',
 cap_mg='Gulfnil ninnu vannu business thudangan loan undo.')

