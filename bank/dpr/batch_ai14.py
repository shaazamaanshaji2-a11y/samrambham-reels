# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd030', 'pmegp_dpr', 'B', 'shop', 'പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോർട്ട്\nഎങ്ങനെ?', [('A', 'wide', 'സുരേഷേ, പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോർട്ട് എങ്ങനെ നൽകും?'), ('V', 'V', 'ബിനൂ, ആ പദ്ധതിയുടെ മാനദണ്ഡങ്ങൾ അനുസരിച്ച വേണം തയ്യാറാക്കാൻ.'), ('A', 'A', 'യൂണിറ്റ് തുടങ്ങാൻ എന്ത് വിവരങ്ങളാണ് വേണ്ടത്?'), ('V', 'wide', 'മെഷിനറി വിലയും പ്രവർത്തന മൂലധനവും കൃത്യമായി ചേർക്കണം.'), ('V', 'V', 'തുക പെരുപ്പിച്ചു കാണിച്ചാൽ ബാങ്ക് സംശയിക്കാൻ ഇടയുണ്ട്.'), ('A', 'wide', 'ശരി, കണക്കുകൾ ഒക്കെ കൃത്യമായി തന്നെ നൽകാം.')],
 'യഥാർത്ഥ കണക്കുകൾ\nറിജക്ട് ആകുന്നത് തടയും', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='പിഎംഇജിപി പദ്ധതിക്ക് പ്രോജക്ട് റിപ്പോർട്ട് സമർപ്പിക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? സംരംഭം തുടങ്ങാൻ ഒരുങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to prepare a project report for PMEGP? Send this to a friend who is planning to start a business.',
 cap_mg='PMEGP padhathikku project report samarpikkumbol enthokke shraddikkanam? Sambhambham thudangan orungunna suhruthinu ithu ayachu kodukku.')

duo('dpt031', 'working_capital', 'B', 'teashop', '3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട്\nതയ്യാറാക്കാൻ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കാൻ'), ('V', 'V', 'അനൂ, ഒന്ന്, ബിസിനസ് പ്ലാനും വിപണിയെക്കുറിച്ചുള്ള വിവരങ്ങളും ചേർക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, മെഷിനറി ചിലവും സ്വന്തം തുകയും കൃത്യമായി രേഖപ്പെടുത്തുക.'), ('V', 'V', 'മൂന്ന്, വരുന്ന വർഷങ്ങളിലെ ലാഭനഷ്ട കണക്കുകൾ വ്യക്തമാക്കുക.'), ('A', 'wide', 'വളരെ ഉപകാരപ്രദമായ വിവരങ്ങൾ തന്നെ.')],
 'കൃത്യമായ കണക്കുകൾ\nബാങ്ക് അംഗീകാരം എളുപ്പമാക്കും', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? സംരംഭം തുടങ്ങുന്നവർ ഇത് അറിയുക.',
 cap_en='Three key things to keep in mind while preparing a project report for your business.',
 cap_mg='Project report tayarakkumbol arinjirikkatheea moonnu pradhana karyangal enthokke yanennu nokku.')

