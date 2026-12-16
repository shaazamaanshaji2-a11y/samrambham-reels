# dpr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd002', 'pmegp_dpr', 'A', 'office', 'പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോർട്ട്\nഎങ്ങനെ തയ്യാറാക്കണം?', [('A', 'wide', 'രാഹുലേ, പിഎംഇജിപി വായ്പക്ക് അപേക്ഷിക്കുമ്പോൾ പ്രോജക്ട് റിപ്പോർട്ടിൽ എന്തൊക്കെയാണ് ഉൾപ്പെടുത്തേണ്ടത്?'), ('V', 'V', 'നേഹേ, സംരംഭകന്റെ വിവരങ്ങൾ, ബിസിനസ് സ്വഭാവം, ആവശ്യമുള്ള യന്ത്രങ്ങൾ എന്നിവ വ്യക്തമായി വേണം.'), ('A', 'A', 'സാമ്പത്തിക കണക്കുകൾ എങ്ങനെ എഴുതണം?'), ('V', 'wide', 'മൊത്തം ചിലവ്, സ്വന്തം നിക്ഷേപം, പ്രതീക്ഷിക്കുന്ന വിൽപ്പന, വരുന്ന വർഷങ്ങളിലെ ലാഭം എന്നിവ വേണം.'), ('V', 'V', 'അതുപോലെ ലോൺ തിരിച്ചടയ്ക്കാനുള്ള ശേഷിയും റിപ്പോർട്ടിൽ ബാങ്ക് പരിശോധിച്ച് ഉറപ്പുവരുത്തും.'), ('A', 'wide', 'എന്നാൽ ശരിയായ രീതിയിൽ റിപ്പോർട്ട് തയ്യാറാക്കി സമർപ്പിക്കാം.')],
 'ശരിയായ റിപ്പോർട്ട്\nവായ്പ എളുപ്പമാക്കും', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='കേരളത്തിൽ പിഎംഇജിപി ബാങ്ക് ലോൺ അപേക്ഷയ്ക്ക് പ്രോജക്ട് റിപ്പോർട്ട് വളരെ പ്രധാനമാണ്. യന്ത്രങ്ങളുടെ ചിലവും തിരിച്ചടവ് ശേഷിയും റിപ്പോർട്ടിൽ ഉണ്ടായിരിക്കണം. നിങ്ങളുടെ പ്രോജക്ട് റിപ്പോർട്ട് സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Detailed project report details for PMEGP bank loan applications in Kerala. Ensure realistic figures for sales and machinery setup. What are your project report queries?',
 cap_mg='Kerala-yil PMEGP bank loan aapekshakku project report valare pradhanamanu. Yanthrangalude chilavum thirichadavu sheshiyum report-il undayirikanam. Ningalude project report samshayangal enthokkeyanu?')

duo('dpd003', 'term_loan', 'A', 'cafe', 'പ്രോജക്ട് റിപ്പോർട്ട് റിജക്ട്\nആകുന്നതിന്റെ കാരണങ്ങൾ?', [('A', 'wide', 'റോഷാ, ബാങ്കിൽ കൊടുക്കുന്ന പ്രോജക്ട് റിപ്പോർട്ട് ചിലപ്പോൾ തള്ളിപ്പോകുന്നത് എന്തുകൊണ്ടാണ്?'), ('V', 'V', 'ആൽവിനേ, യാഥാർത്ഥ്യത്തിന് നിരക്കാത്ത അമിത വിൽപ്പന കണക്കുകൾ കാണിക്കുന്നതാണ് പ്രധാന കാരണം.'), ('A', 'A', 'കണക്കുകൾ മാത്രം കൃത്യമാക്കിയാൽ പോരേ?'), ('V', 'wide', 'പോരാ, റിപ്പോർട്ടിലെ എല്ലാ വിവരങ്ങളും ഒന്നിനൊന്ന് കൃത്യമായി ഒത്തുപോകണം.'), ('V', 'V', 'വർക്കിംഗ് ക്യാപിറ്റലും നിർദ്ദിഷ്ട തിരിച്ചടവ് ശേഷിയും വ്യക്തമല്ലെങ്കിലും സംശയങ്ങൾ വരാം.'), ('A', 'wide', 'എന്നാൽ കണക്കുകൾ കൂടുതൽ വ്യക്തമായി തയ്യാറാക്കാം.')],
 'പ്രവാസി സുഹൃത്തിന്\nഇത് അയച്ചുകൊടുക്കൂ', topics.CTAS['dpr'][0], theme='new',
 cap_ml='ബാങ്ക് ലോൺ അപേക്ഷയിൽ പ്രോജക്ട് റിപ്പോർട്ട് നിരസിക്കപ്പെടാതിരിക്കാൻ കൃത്യമായ സാമ്പത്തിക കണക്കുകൾ നൽകുക. ഗൾഫിൽ നിന്നും പുതിയ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ പ്രവാസി സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Common reasons for bank loan project report rejections in Kerala include unrealistic sales projections. Send this to a friend starting a business.',
 cap_mg='Bank loan aapekshayil project report nirasikkappadathirikkan krithyamaya sambathika kanakkukal nalkuka. Gulf-il ninnum puthiya business thudangan aagrahikkunna ningalude pravasi suhruthinu ithu ayachu kodukkoo.')

