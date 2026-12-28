# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd040', 'term_loan', 'A', 'office', 'ബാങ്ക് നോക്കുന്ന തിരിച്ചടവ് ശേഷി\nഎന്താണ്?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിനായി പ്രോജക്ട് റിപ്പോർട്ട് നൽകുമ്പോൾ തിരിച്ചടവ് ശേഷി എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'V', 'നേഹേ, ബിസിനസ് ലോൺ തിരിച്ചടക്കാൻ ഉള്ള ശേഷിയാണ് ഡിഎസ്സിആർ വഴി ബാങ്ക് പരിശോധിക്കുന്നത്.'), ('A', 'A', 'അത് എന്താണ് കൃത്യമായി ഒന്ന് പറയാമോ?'), ('V', 'wide', 'വരുമാനവും ചെലവുകളും കണക്കാക്കി ലോൺ തുക തിരിച്ചടക്കാൻ ഉള്ള കഴിവ് വിലയിരുത്തുന്നു.'), ('V', 'V', 'കണക്കുകൾ തമ്മിൽ പൊരുത്തമില്ലെങ്കിൽ ബാങ്ക് സംശയിക്കും.'), ('A', 'wide', 'ശരി, ഇനിമുതൽ കണക്കുകൾ കൃത്യമായി നൽകാം.')],
 'കൃത്യമായ കണക്കുകൾ നൽകുക\nബാങ്ക് ലോൺ എളുപ്പമാക്കാം', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോൺ ലഭിക്കാൻ പ്രോജക്ട് റിപ്പോർട്ടിൽ തിരിച്ചടവ് ശേഷി എങ്ങനെ ബാങ്ക് നോക്കുന്നു എന്ന് അറിയാമോ? ഈ വിവരം ബിസിനസ് ലോൺ എടുക്കുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know how banks check debt service capacity in project reports? Send this to your friends taking business loans.',
 cap_mg='Bank loan edukkumbol project reportil thirichadavu seshi engane aanu nokkunnathu ennu ariyo? Ee vivaram business loan edukya koottukarkku ayachu kodukku.')

duo('dpd041', 'pmegp_dpr', 'B', 'teashop', 'പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോർട്ട്\nഎങ്ങനെ?', [('A', 'wide', 'വിഷ്ണൂ, പിഎംഇജിപി പദ്ധതിക്ക് അപേക്ഷിക്കുമ്പോൾ പ്രോജക്ട് റിപ്പോർട്ട് എങ്ങനെയാണ് സമർപ്പിക്കേണ്ടത്?'), ('V', 'V', 'അനൂ, പദ്ധതിയുടെ വിശദാംശങ്ങൾ അടങ്ങിയ ഡിപിആർ അപേക്ഷയോടൊപ്പം നൽകേണ്ടതുണ്ട്.'), ('A', 'A', 'അതിൽ എന്തൊക്കെ വിവരങ്ങളാണ് പ്രധാനമായും ചേർക്കേണ്ടത്?'), ('V', 'wide', 'യന്ത്രസാമഗ്രികൾ, നിർമ്മാണ ചെലവ്, പ്രൊമോട്ടറുടെ വിവരങ്ങൾ എന്നിവ വ്യക്തമായി ചേർക്കണം.'), ('V', 'V', 'വിൽപ്പന കണക്കുകൾ യാഥാർത്ഥ്യത്തിന് നിരക്കുന്നതായിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ഈ വിവരങ്ങൾ ശ്രദ്ധിച്ച് റിപ്പോർട്ട് തയ്യാറാക്കാം.')],
 'ശരിയായ കണക്കുകൾ നൽകുക\nപദ്ധതികൾ എളുപ്പമാക്കുക', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='പിഎംഇജിപി പദ്ധതിക്ക് പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? ഈ വിവരം പുതിയ സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to keep in mind while making a project report for PMEGP? Send this to friends starting new ventures.',
 cap_mg='PMEGP padhathikku project report thairakkumbol enthenkilum sredhikkanam? Ee vivaram puthiya samrambham thudangunna koottukarkku ayachu kodukku.')

duo('dpt042', 'expansion', 'A', 'shop', '3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട്\nറിജക്ട് ആകാതിരിക്കാൻ', [('A', 'wide', 'സുരേഷേ, പ്രോജക്ട് റിപ്പോർട്ട് ബാങ്ക് തള്ളിക്കളയാതിരിക്കാൻ പ്രധാനമായും എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ബിനൂ, ആദ്യം തന്നെ കണക്കുകൾ തമ്മിൽ പൊരുത്തക്കേടുകൾ ഉണ്ടാകാൻ പാടില്ല.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'മിച്ചം വരുന്ന തുകയും വായ്പ തുകയും കൃത്യമായി തിരിക്കണം.'), ('V', 'V', 'മൂന്നാമതായി, വിപണിയിലെ ഡിമാൻഡ് യാഥാർത്ഥ്യബോധത്തോടെ കാണിക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഇനി മുതൽ ശ്രദ്ധിക്കാം.')],
 'കണക്കുകൾ കൃത്യമാക്കുക\nറിപ്പോർട്ട് അംഗീകാരം നേടുക', topics.CTAS['dpr'][0], theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 key things to focus on while preparing a project report. Send this to your business friends.',
 cap_mg='Project report thairakkumbol sredhikkenda 3 pradhaana karyangal enthenkilum? Ee vivaram business cheyyunna koottukarkku ayachu kodukku.')

