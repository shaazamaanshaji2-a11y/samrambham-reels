# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd032', 'term_loan', 'A', 'office', 'ബാങ്ക് നോക്കുന്ന തിരിച്ചടവ് ശേഷി\nഎന്താണ്?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിന് അപേക്ഷിക്കുമ്പോൾ ബാങ്ക് നോക്കുന്ന തിരിച്ചടവ് ശേഷി എന്താണ്?'), ('V', 'V', 'നേഹേ, ബിസിനസ്സിന് വരുന്ന വരവും ചെലവും നോക്കിയുള്ള തിരിച്ചടവ് ശേഷിയാണ് ബാങ്ക് പരിശോധിക്കുന്നത്.'), ('A', 'A', 'ഇത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'ഡിപിആർ അഥവാ ഡീറ്റെയിൽഡ് പ്രോജക്ട് റിപ്പോർട്ടിലെ കണക്കുകൾ വെച്ചാണ് ഇത് വിലയിരുത്തുന്നത്.'), ('V', 'V', 'വരുമാനവും ബാധ്യതകളും കൃത്യമായി പൊരുത്തപ്പെടണം.'), ('A', 'wide', 'ഞാൻ ഈ കണക്കുകൾ ഒന്നു കൂടി പരിശോധിക്കട്ടെ.')],
 'കൃത്യമായ കണക്കുകൾ നൽകുക\nലോൺ നടപടികൾ എളുപ്പമാക്കാം', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോണിന് അപേക്ഷിക്കുമ്പോൾ തിരിച്ചടവ് ശേഷി എങ്ങനെ കണക്കാക്കുന്നു എന്ന് അറിയാമോ? പ്രോജക്ട് റിപ്പോർട്ടിലെ വിവരങ്ങൾ ഇതിൽ വളരെ പ്രധാനമാണ്.',
 cap_en='Curious how banks check your repayment capacity for a term loan? See how project reports matter.',
 cap_mg='Bank loaninu apekshikkumbol thirichadava seshi enganeya kanakkunnathu? Project reportile vivarangal ithil valare pradhanamanu.')

duo('dpd033', 'pmegp_dpr', 'B', 'teashop', 'പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോർട്ട്\nഎങ്ങനെ?', [('A', 'wide', 'വിഷ്ണൂ, പിഎംഇജിപി ലോണിന് പ്രോജക്ട് റിപ്പോർട്ട് എങ്ങനെയാണ് തയ്യാറാക്കേണ്ടത്?'), ('V', 'V', 'അനൂ, പദ്ധതിയുടെ ചെലവ്, സ്വന്തം മുതൽമുടക്ക്, വായ്പ എന്നിവ വ്യക്തമാക്കുന്നതാണ് പ്രോജക്ട് റിപ്പോർട്ട്.'), ('A', 'A', 'ഇതിന് എന്തെങ്കിലും നിശ്ചിത മാതൃക ഉണ്ടോ?'), ('V', 'wide', 'ആർബിഐയുടെ പൊതുവായ മാതൃകയല്ല, മറിച്ച് പദ്ധതിയുടെ ചെക്ക്\u200cലിസ്റ്റ് അനുസരിച്ചാണ് തയ്യാറാക്കേണ്ടത്.'), ('V', 'V', 'യന്ത്രസാമഗ്രികളുടെ തുകയും പ്രവർത്തന മൂലധനവും ഇതിൽ കൃത്യമായി കാണിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇത് സ്കീം മാർഗ്ഗനിർദ്ദേശം നോക്കി തയ്യാറാക്കാം.')],
 'ശരിയായ കണക്കുകൾ നൽകുക\nപദ്ധതി റിപ്പോർട്ട് തയ്യാറാക്കുക', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='പിഎംഇജിപി പദ്ധതിക്കായി പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന വിവരങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='How to prepare a project report for the PMEGP scheme with correct estimates.',
 cap_mg='PMEGP padhathikkayi project report thayarakkumbol shraddikkenda pradhana vivarangal enthokkeyanu.')

duo('dpt034', 'expansion', 'A', 'shop', '3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട്\nതയ്യാറാക്കാൻ', [('A', 'wide', 'സുരേഷേ, ബിസിനസ്സ് വിപുലീകരണത്തിന് പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ഏതൊക്കെ കാര്യങ്ങൾ വേണം?'), ('V', 'V', 'ബിനൂ, ഒന്ന്, പ്രൊമോട്ടറെയും ബിസിനസ്സിനെയും കുറിച്ചുള്ള വിശദാംശങ്ങൾ.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, യന്ത്രസാമഗ്രികളും പ്രവർത്തന മൂലധനവും അടങ്ങുന്ന പദ്ധതി ചെലവ്.'), ('V', 'V', 'മൂന്ന്, വരും വർഷങ്ങളിലെ പ്രതീക്ഷിക്കുന്ന വിൽപ്പനയും ലാഭവും.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും കൃത്യമായി ഉൾപ്പെടുത്താം.')],
 'കൃത്യമായ കണക്കുകൾ ചേർക്കുക\nബിസിനസ്സ് വളർത്താം', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='ബിസിനസ്സ് വിപുലീകരണത്തിനായി പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ.',
 cap_en='3 key things to include in your project report when expanding your business.',
 cap_mg='Business vipulikaranathayi project report thayarakkumbol arinjirikkenda 3 pradhana karyangal.')

