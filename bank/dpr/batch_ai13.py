# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd027', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് പ്രോജക്ട് റിപ്പോർട്ടിൽ\nഎന്തൊക്കെ വേണം?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിന് പ്രോജക്ട് റിപ്പോർട്ടിൽ എന്തൊക്കെ വേണം?'), ('V', 'V', 'നേഹേ, സംരംഭകന്റെ വിവരങ്ങളും ബിസിനസ് പ്ലാനും വേണം.'), ('A', 'A', 'ഇതിൽ ചെലവുകൾ എങ്ങനെയാണ് ചേർക്കേണ്ടത്?'), ('V', 'wide', 'യന്ത്രങ്ങൾ, നടത്തിപ്പ് ചെലവുകൾ എന്നിവ വ്യക്തമാക്കണം.'), ('V', 'V', 'വരുമാന കണക്കുകൾ യാഥാർത്ഥ്യവുമായി ഒത്തുപോകണം.'), ('A', 'wide', 'ഇത് തയ്യാറാക്കാൻ ശ്രദ്ധിക്കേണ്ടത് എന്താണ്?')],
 'ശരിയായ കണക്കുകൾ നൽകുക\nബാങ്ക് ലോൺ എളുപ്പമാകും', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണിനായി പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ആവശ്യമായ വിവരങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. ഈ വീഡിയോ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check what is needed in a project report for a bank loan. Send this video to your friend starting a business.',
 cap_mg='Bank loan-ayi project report thayarakkumbol avasayamaaya vivarangal enthennanu nokkoo. ee video business thudangunna ningalude suhruthinu ayachu kodukkoo.')

duo('dpd028', 'pmegp_dpr', 'A', 'shop', 'പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോർട്ട്\nഎങ്ങനെ?', [('A', 'wide', 'സുരേഷേ, പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോർട്ട് എങ്ങനെ?'), ('V', 'V', 'ബിനൂ, പദ്ധതിയുടെ രൂപരേഖ കൃത്യമായി ചേർക്കണം.'), ('A', 'A', 'സബ്\u200cസിഡിക്ക് ഇത് ബാധകമാണോ?'), ('V', 'wide', 'അതെ, നിക്ഷേപവും വായ്പയും ഇതിൽ കാണിക്കണം.'), ('V', 'V', 'തുകയുടെ കണക്കുകൾ കൃത്യമായിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ ശരിയാക്കാം.')],
 'കൃത്യമായ കണക്കുകൾ\nഅംഗീകാരം നേടാൻ സഹായിക്കും', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='പിഎംഇജിപി പദ്ധതിക്കായി പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുന്നത് എങ്ങനെയെന്ന് അറിയൂ. ഈ വിവരം പുതിയ സംരംഭം തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know how to prepare a project report for the PMEGP scheme. Send this info to your friend starting a new venture.',
 cap_mg='PMEGP padhathikkayi project report thayarakunnathu enganeyennu ariyu. ee vivaram puthiya samrambham thudangunna suhruthinu ayachu kodukkoo.')

duo('dpt029', 'expansion', 'A', 'cafe', '3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട്\nറിജക്ട് ആകാതിരിക്കാൻ', [('A', 'wide', 'റോഷാ, 3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട് റിജക്ട് ആകാതിരിക്കാൻ'), ('V', 'V', 'ആൽവിനേ, ആദ്യം യഥാർത്ഥ കണക്കുകൾ മാത്രം നൽകുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ചെലവുകളും വരുമാനവും തമ്മിൽ പൊരുത്തം വേണം.'), ('V', 'V', 'മൂന്നാമതായി ബാങ്ക് ചോദിക്കുന്ന വിവരങ്ങൾ ഒഴിവാക്കരുത്.'), ('A', 'wide', 'ഇത് വളരെ ഉപകാരപ്രദമാണ്.')],
 'ശരിയായ രേഖകൾ നൽകുക\nഅപേക്ഷകൾ തള്ളപ്പെടില്ല', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ട് സമർപ്പിക്കുമ്പോൾ ഒഴിവാക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയൂ. ഈ വീഡിയോ ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know the key things to avoid when submitting a project report. Send this video to your friend doing business.',
 cap_mg='Project report samarpikkumbol ozhivakkenda pradhana karyangal enthennanu ennariyu. ee video business cheyyunna ningalude suhruthinu ayachu kodukkoo.')

