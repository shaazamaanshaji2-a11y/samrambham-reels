# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd062', 'profitable_shop', 'A', 'shop', 'ലോൺ എടുക്കണോ ഇൻവെസ്റ്ററെ എടുക്കണോ\nബിസിനസിന്?', [('A', 'wide', 'സുരേഷേ, ലോൺ എടുക്കണോ ഇൻവെസ്റ്ററെ എടുക്കണോ ബിസിനസിന്?'), ('V', 'V', 'ബിനൂ, ലാഭമുള്ള ബിസിനസിന് ഓഹരി നൽകുന്നതിനേക്കാൾ നല്ലത് ലോൺ ആണ്.'), ('A', 'A', 'എന്നാൽ പലിശ കൂടുതൽ അല്ലേ?'), ('V', 'wide', 'ലോൺ തിരിച്ചടച്ചാൽ തീർന്നു, ഓഹരി കൊടുത്താൽ ലാഭം എന്നും പങ്കിടണം.'), ('V', 'V', 'ഇൻവെസ്റ്റർമാർ വലിയ വളർച്ചയും എക്സിറ്റും നോക്കുന്നവരാണ്.'), ('A', 'wide', 'ഞാൻ ബാങ്ക് ലോണിന്റെ കാര്യം നോക്കാം.')],
 'ലാഭമുള്ള ബിസിനസിന്\nഓഹരിയേക്കാൾ നല്ലത് ലോൺ', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='ബിസിനസിന് ലോൺ എടുക്കണോ അതോ ഇൻവെസ്റ്ററെ കണ്ടെത്തണോ എന്ന് ആശയക്കുഴപ്പമുണ്ടോ? ഓഹരിയും ലോണും തമ്മിലുള്ള വ്യത്യാസം അറിയൂ.',
 cap_en='Confused between taking a business loan or bringing in an investor? Understand how profit-sharing and loan repayments work.',
 cap_mg='Bussiness-inu loan edukkano atho investor-e edukkano enn ariyamo? ithu kootukarkk ayachukodukku.')

duo('fft063', 'stock_credit', 'A', 'office', '3 കാര്യം: കടമായി സ്റ്റോക്ക്\nഎടുക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, 3 കാര്യം: കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'നേഹേ, കടമായി സ്റ്റോക്ക് എടുത്താൽ വില കൂടുതൽ നൽകേണ്ടി വരാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് വരുന്നത്?'), ('V', 'wide', 'ക്രെഡിറ്റ് വിലയും ക്യാഷ് ഡിസ്കൗണ്ടും തമ്മിൽ വ്യത്യാസമുണ്ട്.'), ('V', 'V', 'ചിലപ്പോൾ സപ്ലൈയർ ക്രെഡിറ്റ് ചെലവ് വർദ്ധിപ്പിക്കും.'), ('A', 'wide', 'ഞാൻ ഇത് കണക്ക് കൂട്ടി നോക്കട്ടെ.')],
 'ക്രെഡിറ്റ് സ്റ്റോക്കിന്റെ വില\nലോണിനേക്കാൾ കൂടിയേക്കാം', topics.CTAS['fundfit'][1], theme='tip',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ സപ്ലൈയർ നൽകുന്ന വിലയും ഡിസ്കൗണ്ടും പരിശോധിക്കുക. ഇത് ബിസിനസ് ചെലവ് കുറയ്ക്കാൻ സഹായിക്കും.',
 cap_en='Understand the hidden costs of taking stock on credit, including lost cash discounts and higher supplier prices.',
 cap_mg='Kadamayi stock edukkuvanel hidden cost ariyuka. Ith aarkkellam anavo avarkk send cheyyu.')

duo('ffd064', 'partnership_raise', 'B', 'teashop', 'പാർട്ണർഷിപ്പ് ഫേമിൽ ഇൻവെസ്റ്ററെ\nഎടുക്കാമോ?', [('A', 'wide', 'വിഷ്ണൂ, പാർട്ണർഷിപ്പ് ഫേമിൽ പുതിയ ഇൻവെസ്റ്ററെ എടുക്കാമോ?'), ('V', 'V', 'അനൂ, പാർട്ണർഷിപ്പിൽ ഷെയറുകൾ ഇല്ല, പുതിയ ആൾ പാർട്ണർ ആയി വരണം.'), ('A', 'A', 'അപ്പോൾ നിയമപരമായ പ്രശ്നങ്ങൾ വരുമോ?'), ('V', 'wide', 'എല്ലാ പാർട്ണർമാരുടെയും സമ്മതം ഇതിന് ആവശ്യമാണ്.'), ('V', 'V', 'അല്ലെങ്കിൽ ഫേം എൽഎൽപി ആയി മാറ്റേണ്ടി വരും.'), ('A', 'wide', 'ഞങ്ങൾ പാർട്ണർമാരുമായി സംസാരിച്ചു നോക്കാം.')],
 'പാർട്ണർഷിപ്പിൽ പുതിയ ആൾ\nഎല്ലാവരുടെയും സമ്മതം വേണം', topics.CTAS['fundfit'][0], theme='crm',
 cap_ml='പാർട്ണർഷിപ്പ് ബിസിനസിൽ പുതിയ നിക്ഷേപകരെ എങ്ങനെ ചേർക്കാം എന്ന് നോക്കാം. എല്ലാവരുടെയും സമ്മതം വളരെ പ്രധാനമാണ്.',
 cap_en='Adding an investor to a partnership firm requires consent from all existing partners or restructuring the firm.',
 cap_mg='Partnership firm-il investor-e edukkunnath engane enn ariyuka. Ithu niranja kootukarkk send cheyyu.')

