# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd035', 'pmegp_dpr', 'B', 'teashop', 'പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോർട്ട്\nഎങ്ങനെ?', [('A', 'wide', 'വിഷ്ണൂ, പിഎംഇജിപി പദ്ധതിക്ക് പ്രോജക്ട് റിപ്പോർട്ട് സമർപ്പിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'അനൂ, വ്യവസായത്തിന്റെ വിവരങ്ങളും മെഷിനറി ചെലവും കൃത്യമായി അതിൽ ചേർക്കണം.'), ('A', 'A', 'സ്വന്തം നിലയ്ക്ക് ഇത് തയ്യാറാക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പദ്ധതിയുടെ നിർദ്ദേശങ്ങൾ അനുസരിച്ച് കൃത്യമായ ഫോർമാറ്റിൽ വേണം ഇത് തയ്യാറാക്കാൻ.'), ('V', 'V', 'വരുമാന കണക്കുകൾ കൂട്ടിപ്പെരുപ്പിച്ചാൽ ബാങ്ക് സംശയിക്കാൻ ഇടയുണ്ട്.'), ('A', 'wide', 'ഞാൻ ഈ വിവരം പുതിയ സംരംഭം തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'കൃത്യമായ കണക്കുകൾ നൽകി\nപദ്ധതി റിപ്പോർട്ട് തയ്യാറാക്കൂ', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='പിഎംഇജിപി പദ്ധതിക്ക് പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ എതെല്ലാം കാര്യങ്ങൾ ശ്രദ്ധിക്കണം? സംരംഭം തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What points should be kept in mind while preparing a project report for PMEGP? Send this to a friend starting a business.',
 cap_mg='PMEGP padhathikku project report thayarakkumbol ethellam karyangal shraddhikkanam? Samrambham thudangunna suhruthinu ithu ayachu kodukkoo.')

duo('dpt036', 'expansion', 'B', 'shop', '3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട്\nറിജക്ട് ആകാതിരിക്കാൻ', [('A', 'wide', 'സുരേഷേ, പ്രോജക്ട് റിപ്പോർട്ട് ബാങ്ക് തള്ളിക്കളയാതിരിക്കാൻ എന്തൊക്കെയാണ് പ്രധാനമായി നോക്കേണ്ടത്?'), ('V', 'V', 'ബിനൂ, ഒന്ന്, മെഷിനറി ചെലവും പ്രവർത്തന മൂലധനവും കൃത്യമായി രേഖപ്പെടുത്തുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, സ്വന്തം നിക്ഷേപവും ലോൺ തുകയും തമ്മിലുള്ള അനുപാതം കൃത്യമായി പാലിക്കുക.'), ('V', 'V', 'മൂന്ന്, വിൽപ്പന കണക്കുകൾ യാഥാർത്ഥ്യത്തോട് അടുപ്പിച്ചു മാത്രം കാണിക്കുക.'), ('A', 'wide', 'ഞാൻ ഈ കാര്യങ്ങൾ മനസ്സിലാക്കി റിപ്പോർട്ട് ശരിയാക്കാം.')],
 'കൃത്യമായ കണക്കുകൾ നൽകി\nപ്രോജക്ട് റിപ്പോർട്ട് നൽകൂ', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ബാങ്കുകൾ തള്ളിക്കളയാതിരിക്കാൻ ശ്രദ്ധിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='What are the three main things to keep in mind so banks do not reject your project report?',
 cap_mg='Project report thayarakkumbol bankukal thallikkalayatirikkan shraddhikkanamoo? Ee moonnu karyangal ariyamoo?')

