# dpr: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd001', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് പ്രോജക്റ്റ്\nറിപ്പോര്ട്ടിൽ എന്തൊക്കെ വേണം?', [('A', 'wide', 'രാഹുലേ, DPR (ഡീറ്റെയ്ലഡ് പ്രോജക്റ്റ് റിപ്പോര്ട്ട്) തയ്യാറാക്കാന്\u200d ശ്രമിക്കുന്നു.'), ('V', 'V', 'നേഹേ, പ്രൊമോട്ടർ, ബിസിനസ്, മാർക്കറ്റ്, ചെലവ്, ഫിനാൻസ് ഉറവിടം, 3‑5 വർഷം വരുമാന‑ചെലവ്, DSCR എന്നിവ വേണം.'), ('A', 'A', 'എങ്കിൽ ഈ വിവരങ്ങൾ എവിടെ നിന്ന് ശേഖരിക്കും?'), ('V', 'wide', 'വ്യാപാര രേഖകൾ, മാർക്കറ്റ് സർവേ, യന്ത്രങ്ങളുടെ ക്വോട്ട്, ബാങ്കിന്റെ ചെക്ക്\u200cലൈസ്റ്റ്, എല്ലാ അക്കൗണ്ടുകൾക്കും യഥാർത്ഥ സംഖ്യകൾ വേണം.'), ('V', 'V', 'വളരെ കൂടുതലായി വിൽപ്പന കണക്കുകൾ കൂട്ടി നൽകിയാൽ റിപ്പോര്ട്ട് റിജക്ട് ആകാം, കാരണം ബാങ്ക് DSCR നോക്കും.'), ('A', 'wide', 'ഇപ്പൊൾ എന്റെ അക്കൗണ്ടുകൾ ക്രമപ്പെടുത്തി, ശരിയായ ഡാറ്റ ചേർക്കും.')],
 'വിവരങ്ങൾ സത്യമായിരിക്കണം\nറിപ്പോർത്തു അംഗീകാരം നേടൂ', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ലോൺ അപേക്ഷയിൽ DPR വളരെ പ്രധാനമാണ്, ലൈസൻസ്, GST, FSSAI രേഖകളും ചേർക്കണം. വിവരങ്ങൾ യാഥാർത്ഥ്യമായി, ബാങ്ക് DSCR പരിശോധിക്കും. നിങ്ങൾക്ക് ഇത് ഉപകാരപ്രദമെന്ന് തോന്നുമോ?',
 cap_en='A detailed project report is essential for loan applications, include licence and GST documents. Banks will check DSCR based on realistic sales. Do you find this helpful?',
 cap_mg='Loan apply cheyyan DPR important aanu, licence GST FSSAI documents add cheyyuka. Bank DSCR nokkum realistic sales data. Ith useful aano?')

