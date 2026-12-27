# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd044', 'twenty_staff', 'B', 'office', 'എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?', [('A', 'wide', 'രാഹുലേ, എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?'), ('V', 'V', 'നേഹേ, ഇരുപതോ അതിൽ കൂടുതലോ ജീവനക്കാർ ആയാൽ ഇപിഎഫ് നിർബന്ധമാണ്.'), ('A', 'A', 'ശമ്പള പരിധി എത്രയാണ്?'), ('V', 'wide', 'ഇരുപത്തയ്യായിരം രൂപയാണ് ഇപ്പോഴത്തെ ശമ്പള പരിധി.'), ('V', 'V', 'നിയമം പാലിച്ചില്ലെങ്കിൽ വലിയ പ്രശ്നങ്ങൾ ഉണ്ടാകാം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ രജിസ്ട്രേഷൻ ശരിയാക്കാം.')],
 'ഇരുപത് സ്റ്റാഫ് ആയാൽ\nഇപിഎഫ് എടുക്കണം', topics.CTAS['pay'][1], theme='faq',
 cap_ml='ഇരുപത് ജീവനക്കാർ തികയുമ്പോൾ ഇപിഎഫ് എടുക്കാൻ ശ്രദ്ധിക്കുക. നിയമപരമായ കാര്യങ്ങൾ കൃത്യമായി പാലിക്കുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep EPF compliance in mind when staff count reaches twenty. Ensure proper registration. Send this to your business friend.',
 cap_mg='Irupathe jeevanakkar thikyumpol EPF edukkan sradhikkuka. Niyamaparamaaya karyangal krithyamayi palikkuka. Ee vivaram ningalude business kuttukaran ayakku kodukku.')

duo('pyd045', 'ten_staff', 'B', 'shop', 'ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?', [('A', 'wide', 'സുരേഷേ, ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?'), ('V', 'V', 'ബിനൂ, പത്തോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉള്ള സ്ഥാപനങ്ങളിൽ ഇത് വേണം.'), ('A', 'A', 'ആദ്യം തന്നെ ഇത് എടുക്കണോ?'), ('V', 'wide', 'ഉടമയും ജീവനക്കാരും നിശ്ചിത ശതമാനം അടയ്ക്കണം.'), ('V', 'V', 'മാസാവസാനം പത്ത് ദിവസത്തിനകം തുക ഒടുക്കണം.'), ('A', 'wide', 'ഞാൻ അടുത്ത ആഴ്ച തന്നെ ഇത് ചെയ്യാം.')],
 'പത്ത് സ്റ്റാഫ് ആയാൽ\nഇഎസ്ഐ നിർബന്ധം', topics.CTAS['pay'][0], theme='crm',
 cap_ml='പത്ത് ജീവനക്കാരായി കഴിഞ്ഞാൽ ഇഎസ്ഐ രജിസ്ട്രേഷൻ എടുക്കേണ്ടതുണ്ട്. തുക കൃത്യസമയത്ത് അടയ്ക്കുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='ESIC registration is required once you reach ten employees. Pay contributions on time. Send this to your business friend.',
 cap_mg='Pathu jeevanakkarayi kazhinjal ESIC registration edukkanam. Thuka krithyasamayath adaykkuka. Ee vivaram ningalude business kuttukaran ayakku kodukku.')

duo('pyt046', 'salary_split', 'B', 'teashop', 'ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?', [('A', 'wide', 'വിഷ്ണൂ, ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?'), ('V', 'V', 'അനൂ, അലവൻസുകൾ അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ അത് വേതനത്തിൽ കൂട്ടും.'), ('A', 'A', 'അതുകൊണ്ട് കണക്കുകൾ ശ്രദ്ധിക്കണം അല്ലേ?'), ('V', 'wide', 'അതെ, അലവൻസ് കണക്കാക്കുമ്പോൾ നിയമം പാലിക്കണം.'), ('V', 'V', 'ഇല്ലെങ്കിൽ പരിശോധനകളിൽ ബുദ്ധിമുട്ട് വരാം.'), ('A', 'wide', 'ഞാൻ അക്കൗണ്ടന്റിനോട് സംസാരിച്ച് ഇത് ശരിയാക്കാം.')],
 'ശമ്പള കണക്കുകൾ\nകൃത്യമായി സൂക്ഷിക്കുക', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ശമ്പള ഘടന തയ്യാറാക്കുമ്പോൾ അലവൻസുകൾ പരിശോധിക്കുക. നിയമപരമായ രീതികൾ മാത്രം പിന്തുടരുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check allowances carefully while structuring salary. Follow proper legal methods. Send this to your business friend.',
 cap_mg='Shambala ghatana thayarakkumbol allowances parishodhikkuka. Niyamaparamaaya reethikal mathram pinthurukkuka. Ee vivaram ningalude business kuttukaran ayakku kodukku.')

