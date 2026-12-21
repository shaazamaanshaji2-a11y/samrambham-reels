# fundfit: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd042', 'stock_credit', 'A', 'shop', 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ വലിയ\nനഷ്ടമോ?', [('A', 'wide', 'സുരേഷേ, ബാങ്ക് ലോൺ എടുക്കാതെ സപ്ലയർമാർ വഴി കടമായി സ്റ്റോക്ക് എടുക്കാൻ പോവുകയാണ്.'), ('V', 'V', 'ബിനൂ, ക്രെഡിറ്റിൽ സാധനം എടുക്കുമ്പോൾ വലിയ ഒരു ഒളിഞ്ഞ ചെലവുണ്ട്.'), ('A', 'A', 'എന്ത് ചെലവാണ് സപ്ലയർ നൽകുന്ന ക്രെഡിറ്റിൽ ഉള്ളത്?'), ('V', 'wide', 'ക്യാഷ് നൽകിയാൽ കിട്ടുന്ന ഡിസ്കൗണ്ടുകൾ നഷ്ടപ്പെടും.'), ('V', 'V', 'ചിലപ്പോൾ വർക്കിംഗ് ക്യാപിറ്റൽ ലോൺ പലിശയേക്കാൾ വലിയ തുകയാണ് ആ നഷ്ടം.'), ('A', 'wide', 'എന്നാൽ രണ്ടും കൂട്ടിനോക്കി മാത്രം തീരുമാനം എടുക്കാം.')],
 'ക്രെഡിറ്റ് വാങ്ങും മുൻപ്\nലാഭനഷ്ടം കണക്കാക്കൂ', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='ബിസിനസ്സ് വർക്കിംഗ് ക്യാപിറ്റൽ മാനേജ് ചെയ്യുമ്പോൾ സപ്ലയർ ക്രെഡിറ്റ് സൂക്ഷിച്ചു ഉപയോഗിക്കുക. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ?',
 cap_en='Understand the hidden costs of taking stock on credit. Got questions on working capital?',
 cap_mg='Stock credit-il edukkumbol ulle olinja chelavu ariyo? Comment cheyyoo.')

duo('fft043', 'profitable_shop', 'A', 'teashop', '3 കാര്യം: സെക്യൂരിറ്റി ഇല്ലാതെ ബിസിനസ്\nലോൺ', [('A', 'wide', 'വിഷ്ണൂ, കട വികസിപ്പിക്കാൻ ഈട് നൽകാൻ ഒന്നുമില്ലാതെ ലോൺ കിട്ടുമോ?'), ('V', 'V', 'അനൂ, സിജിടിഎംഎസ്ഇ പദ്ധതി വഴി ഈടോ ഗ്യാരന്റീയോ ഇല്ലാതെ ലോൺ കിട്ടും.'), ('A', 'A', 'അതിന് പ്രധാനമായും എന്തൊക്കെയാണ് വേണ്ടത്?'), ('V', 'wide', 'ഒന്നാമതായി മൈക്രോ അല്ലെങ്കിൽ സ്മാൾ എന്റർപ്രൈസ് യോഗ്യത ഉണ്ടാകണം.'), ('V', 'V', 'രണ്ടാമത് ബാങ്ക് അംഗീകാരം നൽകണം. മൂന്നാമത് കൃത്യമായ പ്രോജക്ട് റിപ്പോർട്ട് വേണം.'), ('A', 'wide', 'ഞാൻ ബാങ്കുമായി സംസാരിച്ച് പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കാം.')],
 'ഈടില്ലാതെ ലോൺ എടുക്കാം\nകൃത്യമായ റിപ്പോർട്ട് വേണം', topics.CTAS['fundfit'][0], theme='tip',
 cap_ml='ഈടില്ലാതെ ബിസിനസ്സ് ലോൺ ലഭിക്കാനുള്ള CGTMSE പദ്ധതിയെക്കുറിച്ച് അറിയൂ. പ്രോജക്ട് റിപ്പോർട്ട് ആവശ്യമുണ്ടോ?',
 cap_en='Know about collateral-free business loans under CGTMSE scheme. Need details?',
 cap_mg='Collateral illathulla CGTMSE business loan-ne kurichu ariyo? Comment cheyyoo.')

