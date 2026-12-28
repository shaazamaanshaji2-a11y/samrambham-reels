# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd043', 'term_loan', 'B', 'office', 'ബാങ്ക് ലോണിന് പ്രോജക്ട് റിപ്പോർട്ടിൽ\nഎന്തൊക്കെ വേണം?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിന് പ്രോജക്ട് റിപ്പോർട്ടിൽ എന്തൊക്കെ വേണം?'), ('V', 'V', 'നേഹേ, പ്രൊമോട്ടറെക്കുറിച്ചും ബിസിനസിനെക്കുറിച്ചും ഇതിൽ പറയണം.'), ('A', 'A', 'ചെലവുകളും വായ്പയും എങ്ങനെ ചേർക്കും?'), ('V', 'wide', 'യന്ത്രസാമഗ്രികളും മറ്റു ചെലവുകളും സ്വന്തം തുകയും വ്യക്തമാക്കണം.'), ('V', 'V', 'വരുമാനവും തിരിച്ചടവ് ശേഷിയും ബാങ്ക് പ്രത്യേകം പരിശോധിക്കും.'), ('A', 'wide', 'ഞാൻ ഇത് കൃത്യമായി ബാങ്കിൽ നൽകാം.')],
 'കൃത്യമായ കണക്കുകൾ നൽകുക\nബാങ്ക് ലോൺ എളുപ്പമാക്കാം', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണിനായി പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ എന്തൊക്കെ ഉൾപ്പെടുത്തണം എന്ന് അറിയാമോ? വിവരങ്ങൾ വ്യക്തമായി നൽകുക.',
 cap_en='Know what to include in a project report for a bank loan? Keep your details clear.',
 cap_mg='Bank loan aayi project report tharakkumbolekk enthokke include cheyyanam enn ariyamo? Details clear aayi kodukkuka.')

duo('dpd044', 'pmegp_dpr', 'B', 'teashop', 'പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോർട്ട്\nഎങ്ങനെ നൽകണം?', [('A', 'wide', 'വിഷ്ണൂ, പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോർട്ട് എങ്ങനെ നൽകണം?'), ('V', 'V', 'അനൂ, പദ്ധതിക്കായി കൃത്യമായ ഡിപിആർ തയ്യാറാക്കേണ്ടതുണ്ട്.'), ('A', 'A', 'റിപ്പോർട്ടിൽ എന്ത് വിവരങ്ങളാണ് വേണ്ടത്?'), ('V', 'wide', 'ബിസിനസ് പ്ലാനും ചെലവുകളും ഇതിൽ കാണിക്കണം.'), ('V', 'V', 'ലഭ്യമായ സ്കീം നിർദ്ദേശങ്ങൾ അനുസരിച്ച് ഇത് സമർപ്പിക്കുക.'), ('A', 'wide', 'ഞാൻ ഈ വിവരങ്ങൾ ചേർത്ത് തയ്യാറാക്കാം.')],
 'പദ്ധതി നിർദ്ദേശങ്ങൾ അറിയുക\nശരിയായ രീതിയിൽ സമർപ്പിക്കുക', topics.CTAS['dpr'][1], theme='new',
 cap_ml='പിഎംഇജിപി സ്കീമിനായി പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Things to keep in mind while preparing a project report for the PMEGP scheme.',
 cap_mg='PMEGP scheme aayi project report tharakkumbolekk shraddhikkenda karyangal enthokke aanu?')

duo('dpt045', 'expansion', 'A', 'shop', '3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട്\nറിജക്ട് ആകാതിരിക്കാൻ', [('A', 'wide', 'സുരേഷേ, 3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട് റിജക്ട് ആകാതിരിക്കാൻ'), ('V', 'V', 'ബിനൂ, കണക്കുകൾ ഒരിക്കലും കൂട്ടി കാട്ടരുത്.'), ('A', 'A', 'മറ്റെന്താണ് പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'എല്ലാ രേഖകളിലെയും വിവരങ്ങൾ ഒരേപോലെ ആയിരിക്കണം.'), ('V', 'V', 'ചെലവുകളും വരുമാനവും യാഥാർത്ഥ്യത്തോട് അടുത്ത് നിൽക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഞാൻ ഉറപ്പായും നോക്കാം.')],
 'യഥാർത്ഥ കണക്കുകൾ നൽകുക\nതള്ളപ്പെടുന്നത് ഒഴിവാക്കാം', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='ബിസിനസ് വിപുലീകരണത്തിന് പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this to a friend who is preparing a project report for business expansion.',
 cap_mg='Business expansion aayi project report tharakkunna friendinu ithu ayachu kodukku.')

