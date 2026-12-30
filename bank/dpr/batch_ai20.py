# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpt046', 'expansion', 'B', 'teashop', '3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട്\nറിജക്ട് ആകാതിരിക്കാൻ', [('A', 'wide', 'വിഷ്ണൂ, പ്രോജക്ട് റിപ്പോർട്ട് റിജക്ട് ആകാതിരിക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അനൂ, 3 കാര്യം പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടതുണ്ട്.'), ('A', 'A', 'ആദ്യത്തെ കാര്യം എന്താണ് പറയാനുള്ളത്?'), ('V', 'wide', 'ഒന്ന്, ബിസിനസ് കണക്കുകൾ പെരുപ്പിച്ചു കാണിക്കാതിരിക്കുക.'), ('V', 'V', 'രണ്ട്, മെഷിനറി ചെലവുകളും സ്വന്തം നിക്ഷേപവും കൃത്യമായി ചേർക്കുക.'), ('A', 'A', 'മൂന്നാമത്തെ പ്രധാന കാര്യം എന്താണ് പറയുവാൻ ഉള്ളത്?'), ('V', 'wide', 'മൂന്ന്, ബാങ്ക് ആവശ്യപ്പെടുന്ന ചെക്ക്ലിസ്റ്റ് നോക്കി മാത്രം തയ്യാറാക്കുക.'), ('A', 'wide', 'ശരി, ഇനിമുതൽ ഈ കാര്യങ്ങൾ കൃത്യമായി പാലിക്കാം.')],
 'തകർച്ചകൾ ഒഴിവാക്കുക\nറിപ്പോർട്ടുകൾ കൃത്യമാക്കുക', topics.CTAS['dpr'][0], theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ഒഴിവാക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയുക. ഈ വിവരം ഒരു സംരംഭകനായ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know the key things to avoid when preparing a project report. Send this to a fellow entrepreneur friend.',
 cap_mg='Project report thayarakkumbol ozhivakkenda pradhana karyangal enthokke yennu ariyuka. Ee vivaram oru samrambhakanaya suhruthinu ayachu kodukku.')

