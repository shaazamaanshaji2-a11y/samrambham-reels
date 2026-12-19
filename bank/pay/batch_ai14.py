# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd028', 'twenty_staff', 'B', 'shop', 'എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?', [('A', 'wide', 'സുരേഷേ, എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?\nഞങ്ങളുടെ കടയിൽ ഇപ്പോൾ ഇരുപത് പേരുണ്ട്.'), ('V', 'V', 'ബിനൂ, ഇരുപത് ജീവനക്കാർ തികയുമ്പോൾ\nപിഎഫ് നിയമപ്രകാരം രജിസ്ട്രേഷൻ വേണം.'), ('A', 'A', 'ഇത് എപ്പോഴത്തെ കണക്കാണ്?'), ('V', 'wide', 'ശമ്പള പരിധി ഇരുപത്തയ്യായിരം രൂപയായി\nമാറിയിട്ടുണ്ട് പുതിയ നിയമപ്രകാരം.'), ('V', 'V', 'അ allowances അമ്പത് ശതമാനത്തിൽ അധികമായാൽ\nഅതും തുകയോടൊപ്പം കണക്കാക്കും.'), ('A', 'wide', 'ഇക്കാര്യം ഞാൻ ഉടനെ തന്നെ\nഅക്കൗണ്ട്സ് വിഭാഗത്തോട് പരിശോധിക്കാം.')],
 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക\nബിസിനസ് സുരക്ഷിതമാക്കുക', topics.CTAS['pay'][1], theme='faq',
 cap_ml='ഇരുപത് ജീവനക്കാർ ആയാൽ പിഎഫ് രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. പുതിയ ശമ്പള പരിധി എത്രയാണെന്ന് അറിയാമോ?',
 cap_en='EPF becomes mandatory when you reach twenty employees. Do you know the latest wage ceiling?',
 cap_mg='Irupathu jeevankar ayal PF registration nirbandamanu. Puthiya sambala paridhi ethrayanu ennu ariyamo?')

duo('pyd029', 'ten_staff', 'A', 'office', 'ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?', [('A', 'wide', 'രാഹുലേ, ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?\nപത്ത് സ്റ്റാഫ് ആകാൻ പോകുന്നു.'), ('V', 'V', 'നേഹേ, സ്ഥാപനത്തിൽ പത്ത് ജീവനക്കാർ ആയാൽ\nഇഎസ്ഐ രജിസ്ട്രേഷൻ എടുക്കണം.'), ('A', 'A', 'ഇതിന്റെ ശമ്പള പരിധി എത്രയാണ്?'), ('V', 'wide', 'ഇരുപത്തിഒന്നായിരം രൂപയാണ് ഇപ്പോഴത്തെ\nമാസ ശമ്പള പരിധി കണക്കാക്കുന്നത്.'), ('V', 'V', 'മാസം തോറും കൃത്യമായി തൊഴിലാളികളുടെയും\nഉടമയുടെയും വിഹിതം അടയ്ക്കണം.'), ('A', 'wide', 'ഞങ്ങൾ ഉടൻ തന്നെ ഇതിനായുള്ള\nനടപടികൾ ആരംഭിക്കാം.')],
 'പത്ത് സ്റ്റാഫ് ആയാൽ\nഇഎസ്ഐ മറക്കരുത്', topics.CTAS['pay'][0], theme='crm',
 cap_ml='പത്ത് ജീവനക്കാർ ആയാൽ സ്ഥാപനത്തിൽ ഇഎസ്ഐ രജിസ്ട്രേഷൻ എടുക്കണം. നിങ്ങളുടെ സ്ഥാപനത്തിൽ എത്ര പേരുണ്ട്?',
 cap_en='Establishments with ten or more employees need ESIC registration. How many staff do you have?',
 cap_mg='Pathu jeevankar ayal stapanathil ESI registration edakkanum. Ningalude stapanathil ethra perundu?')

duo('pyt030', 'new_hires_incentive', 'A', 'teashop', '3 കാര്യം: പുതിയ സ്റ്റാഫിനെ\nഎടുക്കുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: പുതിയ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ\nആനുകൂല്യം കിട്ടാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'അനൂ, പുതിയ ജീവനക്കാരെ നിയമിക്കുമ്പോൾ\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമാണ്.'), ('A', 'A', 'സർക്കാരിന്റെ ആനുകൂല്യം എങ്ങനെ കിട്ടും?'), ('V', 'wide', 'ഇപിഎഫ്ഒ രജിസ്റ്റർ ചെയ്ത സ്ഥാപനങ്ങൾക്ക്\nരണ്ടു വർഷം വരെ തുക ലഭിക്കാം.'), ('V', 'V', 'ജീവനക്കാരൻ ആറു മാസത്തിൽ കൂടുതൽ\nതുടർച്ചയായി ജോലിയിൽ ഉണ്ടാകണം.'), ('A', 'wide', 'ഈ വിവരം എന്റെ കൂട്ടുകാരന്\nഉടൻ അയച്ചു കൊടുക്കാം.')],
 'പുതിയ നിയമനങ്ങൾ നടത്തുമ്പോൾ\nഈ ആനുകൂല്യം അറിയുക', topics.CTAS['pay'][1], theme='tip',
 cap_ml='പുതിയ ജീവനക്കാരെ എടുക്കുമ്പോൾ സർക്കാർ ആനുകൂല്യങ്ങൾ ലഭിക്കാൻ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഇത് പുതിയതായി ബിസിനസ് തുടങ്ങിയ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to keep in mind regarding new hires and incentives. Send this to a friend who just started a business.',
 cap_mg='Puthiya jeevankare edukkumbol sarkaar anukoolyangal labhikan sradhikkenda karyangal. Ithu puthiyayi business thudangiya kootukarkku ayachu kodukoo.')

