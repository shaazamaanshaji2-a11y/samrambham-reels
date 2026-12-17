# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd014', 'term_loan', 'A', 'office', 'ബാങ്ക് നോക്കുന്ന തിരിച്ചടവ് ശേഷി\nഎന്താണ്?', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് ലോണിന് അപേക്ഷിക്കുമ്പോൾ ബാങ്ക് നോക്കുന്ന തിരിച്ചടവ് ശേഷി എന്താണ്?'), ('V', 'V', 'നേഹേ, വരുമാനവും ചെലവുകളും കഴിഞ്ഞ് ലോൺ തിരിച്ചടയ്ക്കാൻ ബാക്കി തുക ഉണ്ടോ എന്ന് നോക്കുന്നതാണ്.'), ('A', 'A', 'ഇത് എങ്ങനെയാണ് പ്രോജക്ട് റിപ്പോർട്ടിൽ കണക്കാക്കുന്നത്?'), ('V', 'wide', 'വരും വർഷങ്ങളിലെ പ്രൊജക്റ്റഡ് സെയിൽസും ചെലവുകളും കണക്കാക്കിയാണ് ഇത് തയ്യാറാക്കുന്നത്.'), ('V', 'V', 'ഡെറ്റ് സർവീസ് കവറേജ് റേഷ്യോ അതായത് ഡിഎസ്\u200cസിആർ ആണ് ബാങ്കുകൾ ഇതിനായി പ്രധാനമായും പരിശോധിക്കുന്നത്.'), ('A', 'wide', 'വരുമാന കണക്കുകൾ യാഥാർത്ഥ്യവുമായി പൊരുത്തപ്പെടണം അല്ലേ?')],
 'കൃത്യമായ കണക്കുകൾ നൽകുക\nബാങ്ക് ലോൺ എളുപ്പമാകും', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണിന് അപേക്ഷിക്കുമ്പോൾ തിരിച്ചടവ് ശേഷി എങ്ങനെ കണക്കാക്കുമെന്ന് അറിയാമോ? പ്രോജക്ട് റിപ്പോർട്ടിൽ ഇത് വ്യക്തമായി കാണിക്കണം. ഈ വിവരം ആവശ്യമായി വരുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Want to know how banks check your loan repayment capacity? Learn how it is calculated in your project report. Send this to a friend who needs it.',
 cap_mg='Bank loan-ൽ തിരിച്ചടവ് ശേഷി എങ്ങനെ കണക്കാക്കുമെന്ന് അറിയാമോ? Project report-ൽ ഇത് വളരെ പ്രധാനമാണ്. ഈ വിവരം ആവശ്യമായി വരുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.')
