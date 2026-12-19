# dpr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd024', 'pmegp_dpr', 'B', 'office', 'പിഎംഇജിപി ലോണിന് പ്രോജക്ട് റിപ്പോർട്ട്\nഎവിടെ നിന്ന് കിട്ടും?', [('A', 'wide', 'രാഹുലേ, പിഎംഇജിപി സ്കീമിൽ ലോൺ അപ്ലൈ ചെയ്യാൻ പ്രോജക്ട് റിപ്പോർട്ട് നിർബന്ധമാണോ?'), ('V', 'V', 'നേഹേ, അതെ, ബിസിനസ് വിവരങ്ങളും ചെലവുകളും കാണിക്കുന്ന ഡിപിആർ ഇതിന് വേണം.'), ('A', 'A', 'ഇതിൽ എന്തൊക്കെ കാര്യങ്ങളാണ് പ്രധാനമായി എഴുതേണ്ടത്?'), ('V', 'wide', 'മെഷിനറി ചെലവ്, സ്വന്തം നിക്ഷേപം, പ്രതീക്ഷിക്കുന്ന വരിസംഖ്യയും ലാഭവും വേണം.'), ('V', 'V', 'പോർട്ടലിലെ മാതൃക അനുസരിച്ചുള്ള കൃത്യമായ കണക്കുകൾ നൽകണം.'), ('A', 'wide', 'എന്നാൽ അത് ശരിയാക്കി പോർട്ടൽ വഴി അപ്ലൈ ചെയ്യാം.')],
 'കൃത്യമായ വിവരങ്ങൾ നൽകിയാൽ\nഅപേക്ഷ വൈകില്ല', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='പിഎംഇജിപി പദ്ധതിക്ക് ബിസിനസ് പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. വ്യാജ കണക്കുകൾ ഒഴിവാക്കി കൃത്യമായ ഫോർമാറ്റിൽ സമർപ്പിക്കുക. സംരംഭം തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important points to remember while preparing a project report for PMEGP loan application in Kerala. Send this to a friend who is starting a business.',
 cap_mg='PMEGP loan project report tayarakkumbol sradhikkenda karyangal. Samrambham thudangan agrahikkunna koottukaranu ithu ayachu kodukkoo.')

duo('dpd025', 'term_loan', 'B', 'hotellobby', 'ബാങ്ക് നോക്കുന്ന തിരിച്ചടവ് ശേഷി\nഎങ്ങനെയറിയാം?', [('A', 'wide', 'ജെയ്സൺ, ബാങ്ക് ലോൺ അപേക്ഷയിൽ ഡിഎസ്\u200cസിആർ നോക്കും എന്ന് പറഞ്ഞാൽ എന്താണ്?'), ('V', 'V', 'നീതൂ, ബിസിനസ്സിൽ നിന്ന് കിട്ടുന്ന ലാഭം കൊണ്ട് ലോൺ തിരിച്ചടക്കാൻ പറ്റുമോ എന്ന പരിശോധനയാണത്.'), ('A', 'A', 'അത് പ്രോജക്ട് റിപ്പോർട്ടിൽ എങ്ങനെയാണ് കാണിക്കുന്നത്?'), ('V', 'wide', 'വരും വർഷങ്ങളിലെ വിൽപ്പനയും ചെലവും ലാഭവും കണക്കാക്കിയാണ് ഇത് കണ്ടെത്തുന്നത്.'), ('V', 'V', 'റിയലിസ്റ്റിക് ആയ കണക്കുകൾ പ്രോജക്ട് റിപ്പോർട്ടിൽ കൊടുക്കാൻ ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'എന്നാൽ കണക്കുകൾ കൂടുതൽ വ്യക്തമായി തയ്യാറാക്കാം.')],
 'ലാഭവും തിരിച്ചടവും\nകൃത്യമായി കണക്കാക്കൂ', topics.CTAS['dpr'][0], theme='crm',
 cap_ml='ബാങ്ക് ലോൺ ലഭിക്കാൻ പ്രോജക്ട് റിപ്പോർട്ടിലെ തിരിച്ചടവ് ശേഷി അല്ലെങ്കിൽ ഡിഎസ്\u200cസിആർ എത്രത്തോളം പ്രധാനമാണ്? സംരംഭകർ അറിയേണ്ട വിവരങ്ങൾ. പുതിയ ബിസിനസ് പ്ലാൻ ചെയ്യുന്നവർക്ക് അറിയാൻ ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Understand Debt Service Coverage Ratio (DSCR) in project reports for bank loans in Kerala. Comment your business loan doubts below.',
 cap_mg='Bank loan project reportil DSCR nthukondan pradhanapettath? Ningalude samseayangal comment cheyyu.')

duo('dpt026', 'mudra_dpr', 'B', 'cafe', '3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട്\nഉണ്ടാക്കുമ്പോൾ', [('A', 'wide', 'റോഷാ, ബാങ്കിൽ സമർപ്പിക്കാൻ പ്രോജക്ട് റിപ്പോർട്ട് ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആൽവിനേ, ഒന്നാമതായി ബിസിനസ് ചെലവുകളും മെഷിനറി വിവരങ്ങളും വ്യക്തമായിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'പ്രതീക്ഷിക്കുന്ന വിൽപ്പനയും ലാഭവും സ്വാഭാവികമായ രീതിയിൽ മാത്രം കൊടുക്കുക.'), ('V', 'V', 'മൂന്നാമതായി ബാങ്കിന്റെ ചെക്ക്\u200cലിസ്റ്റ് അനുസരിച്ചുള്ള ഫോർമാറ്റ് ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ച് റിപ്പോർട്ട് ശരിയാക്കാം.')],
 'വ്യക്തമായ വിവരങ്ങൾ\nപ്രോജക്ട് റിപ്പോർട്ടിന്റെ ശക്തി', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='ബാങ്ക് ലോൺ ആവശ്യങ്ങൾക്കായി പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സംരംഭക സുഹൃത്തുക്കൾക്കായി ഷെയർ ചെയ്യൂ.',
 cap_en='3 essential things to consider while creating a Detailed Project Report (DPR) for loans in Kerala. Share with fellow entrepreneurs.',
 cap_mg='Project report tayarakkumbol sradhikkenda 3 pradhana karyangal. Samrambhakaraya koottukarkku share cheyyu.')

