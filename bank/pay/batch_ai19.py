# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd041', 'twenty_staff', 'A', 'office', 'എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?', [('A', 'wide', 'രാഹുലേ, എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?'), ('V', 'V', 'നേഹേ, ഇരുപത് സ്റ്റാഫ് തികയുമ്പോഴാണ് പിഎഫ് നിർബന്ധമാകുന്നത്.'), ('A', 'A', 'ഇപ്പോൾ വേജ് സീലിംഗ് എത്രയാണ്?'), ('V', 'wide', 'ഇപ്പോൾ വേജ് സീലിംഗ് ഇരുപത്തിയയ്യായിരം രൂപയാണ്.'), ('V', 'V', 'നിയമം കൃത്യമായി പാലിക്കാൻ ശ്രദ്ധിക്കുക.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ അക്കൗണ്ടന്റ് വഴി പരിശോധിക്കാം.')],
 'നിയമങ്ങൾ അറിയുക\nസുരക്ഷിതമായി ബിസിനസ് നടത്തുക', topics.CTAS['pay'][1], theme='faq',
 cap_ml='ഇരുപത് ജീവനക്കാർ ആയാൽ പിഎഫ് നിർബന്ധമാണ്. കേരളത്തിലെ ബിസിനസ് ഉടമകൾ ഇത് ശ്രദ്ധിക്കുക. ഈ വിവരം ഒരു സംരംഭക സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='PF becomes mandatory when you reach twenty staff in your business. Share this with a business owner friend.',
 cap_mg='Irupathe jeevanakkar ayal PF nirbhandamanu. Keralathile business udamakal ithu sradhikkuka. Ee vivaram oru samrambhaka suhruthinu ayachu kodukku.')

duo('pyd042', 'ten_staff', 'B', 'shop', 'ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?', [('A', 'wide', 'സുരേഷേ, ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം എന്ന് അറിയാമോ?'), ('V', 'V', 'ബിനൂ, പത്ത് സ്റ്റാഫ് തി തികയുമ്പോൾ ഇഎസ്ഐ എടുക്കണം.'), ('A', 'A', 'ഇതിൽ വിഹിതം എത്രയാണ്?'), ('V', 'wide', 'തൊഴിലാളി പൂജ്യത്തിൻ്റെ പൂജ്യം ഏഞ്ച് അഞ്ച് ശതമാനവും സ്ഥാപനം മൂന്നിൻ്റെ രണ്ട് അഞ്ച് ശതമാനവും നൽകണം.'), ('V', 'V', 'മാസം തോറും കൃത്യമായി അടക്കാൻ മറക്കരുത്.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ തന്നെ പരിശോധിക്കാം.')],
 'കൃത്യസമയത്ത് അടക്കുക\nനടപടി നേരിടാതിരിക്കുക', topics.CTAS['pay'][0], theme='crm',
 cap_ml='പത്ത് ജീവനക്കാർ ആയാൽ ഇഎസ്ഐ എടുക്കേണ്ടതാണ്. കടകൾക്കും സ്ഥാപനങ്ങൾക്കും ഇത് ബാധകമാണ്. ഈ വിവരം പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='ESI registration is needed once you have ten staff. Send this to a friend who is starting a shop.',
 cap_mg='Pathu jeevanakkar ayal ESI edukkanathanu. Kadalkkum sthapanatalkkum ithu badhakamanu. Ee vivaram puthiya kada thudangunna suhruthinu ayachu kodukku.')

duo('pyt043', 'salary_split', 'A', 'cafe', 'ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?', [('A', 'wide', 'റോഷാ, ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?'), ('V', 'V', 'ആൽവിനേ, അലവൻസുകൾ അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ അത് ശമ്പളത്തോടൊപ്പം ചേർക്കും.'), ('A', 'A', 'അതുകൊണ്ട് കണക്കുകൾ ശ്രദ്ധിക്കണം അല്ലേ?'), ('V', 'wide', 'തീർച്ചയായും, നിയമം മാറുന്നത് അറിയണം.'), ('V', 'V', 'തെറ്റായ കണക്കുകൾ നൽകിയാൽ ബുദ്ധിമുട്ടാകും.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ശമ്പള ഘടന പരിശോധിക്കാം.')],
 'ശമ്പളം നൽകും മുൻപ്\nനിയമങ്ങൾ മനസ്സിലാക്കുക', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ശമ്പള വിഭജനം നടത്തുമ്പോൾ ലേബർ കോഡ് നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം. കേരളത്തിലെ സംരംഭകർക്കായി ഈ വിവരം പങ്കുവെക്കൂ. ഈ വീഡിയോ ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know the rules on salary split and allowances for your business. Share this video with a friend.',
 cap_mg='Shampala vibhajanam nadathumbol labor code niyamangal arinjirikkanam. Keralathile samrambhakarkayi ee vivaram pankuvekku. Ee video oru suhruthinu ayachu kodukku.')

