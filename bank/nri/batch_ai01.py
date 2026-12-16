# nri: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrd001', 'gulf_returnee', 'A', 'gulfoffice', 'ഗൾഫിൽ നിന്ന് വന്ന് ബിസിനസ് തുടങ്ങാൻ\nലോൺ ഉണ്ടോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിൽ നിന്ന് വന്ന് ബിസിനസ് തുടങ്ങാൻ ലോൺ ഉണ്ടോ?'), ('V', 'V', 'ഷഹാനേ, നോർക്ക NDPREM-ൽ 1 മുതൽ 30 ലക്ഷം വരെ, 15% ക്യാപിറ്റൽ സബ്സിഡി, 3% ഇന്ററെസ്റ്റ് സബ്സിഡി'), ('A', 'A', 'സബ്സിഡി എങ്ങനെ ലഭിക്കും?'), ('V', 'wide', 'ബാങ്ക് വഴി അപേക്ഷിക്കണം, തിരിച്ചു വരികയും 2 വർഷം വിദേശം കഴിഞ്ഞിരിക്കുകയും വേണം'), ('V', 'V', 'സ്കീം വിശദാംശങ്ങൾ പോർട്ടലിൽ പരിശോധിക്കൂ, സബ്സിഡി നൽകുന്ന സമയം ബാങ്ക് തീരുമാനിക്കും'), ('A', 'wide', 'ഇത് സുഹൃത്തുക്കൾക്കും പങ്കിടാം')],
 'നോർക്ക ലോൺ, 15% സബ്സിഡി\nസമയത്ത് തിരിച്ചടച്ചാൽ 3%\nഇന്ററെസ്റ്റ്', topics.CTAS['nri'][0], theme='crm',
 cap_ml='നോർക്ക ലോൺ സബ്സിഡി വിവരങ്ങൾ അറിയൂ. ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർ ശ്രദ്ധിക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് ചോദിക്കൂ?',
 cap_en='Learn about NORKA loan subsidies. Ideal for Gulf returnees starting businesses. Got questions?',
 cap_mg='NORKA loan subsidies about. For Gulf returnees wanting business. Any doubts?')

duo('nrd002', 'returnee_loan', 'A', 'home', 'നോർക്ക ലോൺ എങ്ങനെ?', [('A', 'wide', 'അരുണേ, നോർക്ക ലോൺ എങ്ങനെ?'), ('V', 'V', 'സ്നേഹേ, ബാങ്ക് അപേക്ഷ, 2 വർഷം വിദേശം കഴിഞ്ഞിരിക്കണം, 1 മുതൽ 30 ലക്ഷം വരെ'), ('A', 'A', 'സബ്സിഡി എപ്പോൾ ലഭിക്കും?'), ('V', 'wide', 'ബാങ്ക് തീരുമാനിക്കും, സബ്സിഡി നൽകുന്ന സമയം നിശ്ചയിച്ചിട്ടില്ല'), ('V', 'V', 'വേണം എങ്കിൽ പോർട്ടലിൽ അപേക്ഷിക്കാം, ക്യാപിറ്റൽ 15%, ഇന്ററെസ്റ്റ് 3%'), ('A', 'wide', 'ഇത് സുഹൃത്ത് ഷോപ്പിന് സഹായിക്കും')],
 'സഹോദരന് ഷോപ്പിനു വേണ്ട\nസബ്സിഡി ലഭിക്കാൻ നോർക്ക', topics.CTAS['nri'][1], theme='faq',
 cap_ml='നോർക്ക ലോൺ സബ്സിഡി വിശദാംശങ്ങൾ. സുഹൃത്തിനുള്ള ഷോപ്പിന് സഹായം. ഇങ്ങനെ അയക്കൂ?',
 cap_en='NORKA loan details. Helpful for a friend’s shop. Send this?',
 cap_mg='Ee sahodaran shopinu ayakkuka')

duo('nrt003', 'family_business_nri', 'B', 'office', 'പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ\nഇൻവെസ്റ്റ് ചെയ്യാമോ?', [('A', 'wide', 'രാഹുലേ, പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ ഇൻവെസ്റ്റ് ചെയ്യാമോ?'), ('V', 'V', 'നേഹേ, PMEGP-ൽ 10 ലക്ഷം മുതൽ 50 ലക്ഷം വരെ, 15% സബ്സിഡി'), ('A', 'A', 'എന്ത് നിബന്ധനകൾ?'), ('V', 'wide', 'ആവശ്യമായ പ്രായം 18+, നിർമ്മാണം 10 ലക്ഷം, സേവനം 5 ലക്ഷം'), ('V', 'V', 'സ്വന്തം സംഭാവന 10%, 1 കുടുംബം 1 പ്രോജക്റ്റ്'), ('A', 'wide', 'എവിടെ അപേക്ഷിക്കണം?')],
 'PMEGP, 15% സബ്സിഡി\nനിർമ്മാണം 10 ലക്ഷം മുതൽ', topics.CTAS['nri'][0], theme='tip',
 cap_ml='PMEGP സബ്സിഡി അറിയൂ. നിർമ്മാണം 10 ലക്ഷം മുതൽ. ചോദിക്കൂ?',
 cap_en='Know PMEGP subsidies. Starts at 10 lakh. Any queries?',
 cap_mg='PMEGP subsidies about. From 10 lakh. Any questions?')

