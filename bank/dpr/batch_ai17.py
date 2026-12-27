# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd037', 'term_loan', 'B', 'office', 'ബാങ്ക് ലോണിന് പ്രോജക്ട് റിപ്പോർട്ടിൽ\nഎന്തൊക്കെ വേണം?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിന് പ്രോജക്ട് റിപ്പോർട്ട് കൊടുക്കുമ്പോൾ എന്തൊക്കെ വേണം?'), ('V', 'V', 'നേഹേ, ബിസിനസിനെക്കുറിച്ചും പ്രൊമോട്ടറെക്കുറിച്ചുമുള്ള വിവരങ്ങൾ ഇതിൽ വേണം.'), ('A', 'A', 'മറ്റു പ്രധാനപ്പെട്ട വിവരങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'wide', 'ചെലവുകൾ, സ്വന്തം നിക്ഷേപം, ലോൺ തുക എന്നിവ കൃത്യമായി കാണിക്കണം.'), ('V', 'V', 'വരുമാന കണക്കുകളും തിരിച്ചടവ് ശേഷിയും ബാങ്ക് പരിശോധിക്കും.'), ('A', 'wide', 'ഇതൊക്കെ കൃത്യമായി തന്നെ തയ്യാറാക്കാം.')],
 'കൃത്യമായ കണക്കുകൾ നൽകുക\nബാങ്ക് ലോൺ എളുപ്പമാകും', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='കേരളത്തിൽ ബാങ്ക് ലോണിനായി പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ബിസിനസ് വിവരങ്ങളും കണക്കുകളും എങ്ങനെ നൽകണം എന്ന് നോക്കൂ.',
 cap_en='Important points to include in a project report for bank loans in Kerala. Ensure all financial details are clear and accurate.',
 cap_mg='Kerala-yil bank loan-ayi project report thtayarakumbol sradhikkenda karyangal. Business vivarangal engane nalkanam ennu nokku.')

duo('dpd038', 'pmegp_dpr', 'A', 'shop', 'പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോർട്ട്\nഎങ്ങനെ?', [('A', 'wide', 'സുരേഷേ, പിഎംഇജിപി ലോണിന് പ്രോജക്ട് റിപ്പോർട്ട് എങ്ങനെയാണ് സമർപ്പിക്കേണ്ടത്?'), ('V', 'V', 'ബിനൂ, പദ്ധതിയുടെ വിശദാംശങ്ങൾ അടങ്ങിയ ഡിപിആർ ആണ് നൽകേണ്ടത്.'), ('A', 'A', 'ഇതിന് ആർബിഐയുടെ പ്രത്യേക ഫോർമാറ്റ് ഉണ്ടോ?'), ('V', 'wide', 'ഇല്ല, ബാങ്കിന്റെയോ സ്കീമിന്റെയോ ചെക്ക്ലിസ്റ്റ് ആണ് നോക്കേണ്ടത്.'), ('V', 'V', 'മെഷീനറി ചെലവും പ്രവർത്തന മൂലധനവും ഇതിൽ ഉൾപ്പെടുത്തണം.'), ('A', 'wide', 'ഇത് അനുയോജ്യരായ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.')],
 'പിഎംഇജിപി ലോൺ എടുക്കുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='പിഎംഇജിപി ലോണിനായി പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to prepare a project report for PMEGP loans. Send this to a friend who is starting a new business.',
 cap_mg='PMEGP loan-ayi project report thtayarakumbol enthandu sradhikkam? Sambrambam thudangunna kuttukarucarKKu ithu ayachu kodukku.')

duo('dpt039', 'expansion', 'B', 'teashop', '3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട്\nറിജക്ട് ആകാതിരിക്കാൻ', [('A', 'wide', 'വിഷ്ണൂ, പ്രോജക്ട് റിപ്പോർട്ട് റിജക്ട് ആകാതിരിക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അനൂ, ഒന്നാമതായി, കണക്കുകൾ പെരുപ്പിച്ചു കാണിക്കരുത്.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'റിപ്പോർട്ടിലെ എല്ലാ സംഖ്യകളും തമ്മിൽ പൊരുത്തമുണ്ടായിരിക്കണം.'), ('V', 'V', 'മൂന്നാമതായി, തിരിച്ചടവ് ശേഷി കൃത്യമായി കണക്കാക്കണം.'), ('A', 'wide', 'ഇനി ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചു ചെയ്യാം.')],
 'യഥാർത്ഥ കണക്കുകൾ നൽകുക\nറിജക്ട് ആകുന്നത് ഒഴിവാക്കാം', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ തെറ്റുകൾ ഒഴിവാക്കാൻ മൂന്ന് കാര്യങ്ങൾ. ബിസിനസ് വികസിപ്പിക്കാൻ ആഗ്രഹിക്കുന്നവർക്കായി ഇത് പങ്കുവെക്കൂ.',
 cap_en='Three things to keep in mind to avoid rejection of your project report. Share this with business owners.',
 cap_mg='Project report thtayarakumbol thettukal ozhivakkan moonu karyangal. Business vikasippikkan agrahikkunnavarkayi ithu pankuvekku.')

