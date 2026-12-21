# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied037', 'first_exporter', 'A', 'shop', 'ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി\nവേണോ?', [('A', 'wide', 'സുരേഷേ, ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി വേണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, സാധനങ്ങൾ അയക്കാൻ ഐഇസി കോഡ് വേണം.'), ('A', 'A', 'ഇത് എന്തിനാണ് എടുക്കുന്നത്?'), ('V', 'wide', 'ഇത് പത്ത് അക്ക നമ്പർ ആണ്.'), ('V', 'V', 'ബിസിനസ് പാൻ കാർഡുമായി ഇത് ലിങ്ക് ചെയ്യണം.'), ('A', 'wide', 'ഇത് കാലാവധി കഴിയുമോ?')],
 'ഐഇസി കോഡ് എടുക്കൂ\nവർഷം തോറും അപ്ഡേറ്റ് ചെയ്യുക', topics.CTAS['iec'][0], theme='faq',
 cap_ml='കേരളത്തിൽ നിന്ന് വിദേശത്തേക്ക് സാധനങ്ങൾ അയക്കുന്ന ബിസിനസുകാർക്ക് ഐഇസി കോഡ് എങ്ങനെ ബാധകമാകുന്നു എന്ന് നോക്കാം. കസ്റ്റംസ് പരിശോധനയ്ക്ക് ഇത് അത്യാവശ്യമാണ്. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how the Import Export Code applies to businesses in Kerala sending goods abroad. Essential for customs clearance. Send this to your business friend.',
 cap_mg='Keralathil ninnu videshathekku sadhanangal ayakkunna businessukarukku IEC code engane badhakamakunnu ennu nokkam. Customs parishodhanakkithu athyavashyamanu. Ee vivaram ningalude business kuttukaranu ayachu kodukku.')

duo('ied038', 'spice_trade', 'A', 'teashop', 'ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'വിഷ്ണൂ, ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'അനൂ, ഐഇസി കോഡ് ഉണ്ടെങ്കിൽ മാത്രമേ സാധനങ്ങൾ അയക്കാൻ പറ്റൂ.'), ('A', 'A', 'ഇത് എവിടെ നിന്നാണ് കിട്ടുന്നത്?'), ('V', 'wide', 'ഡിജിഎഫ്ടി പോർട്ടൽ വഴി ഓൺലൈനായി ഇത് നേടാം.'), ('V', 'V', 'കസ്റ്റംസ് ക്ലിയറൻസിന് ഇത് നിർബന്ധമാണ്.'), ('A', 'wide', 'ഇത് പുതുക്കേണ്ടത് എപ്പോഴാണ്?')],
 'ഏപ്രിൽ മുതൽ ജൂൺ വരെ\nഓൺലൈൻ വഴി അപ്ഡേറ്റ് ചെയ്യുക', topics.CTAS['iec'][1], theme='crm',
 cap_ml='ഗൾഫിലേക്ക് മസാലപ്പൊടികളും മറ്റ് ഉൽപ്പന്നങ്ങളും അയക്കാൻ ആഗ്രഹിക്കുന്ന കേരളത്തിലെ സംരംഭകർ അറിയാൻ. കസ്റ്റംസും ബാങ്കുകളും ഇത് ചോദിക്കും. എക്സ്പോർട്ട് ചെയ്യാൻ തയ്യാറെടുക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important for Kerala entrepreneurs looking to export spices and other products to the Gulf. Customs and banks will ask for this. Send this to a friend preparing for export.',
 cap_mg='Gulfilhekku masalappodikalum matru ulpannangalum ayakkan agrahikkunna Keralathile samrambhakar ariyan. Customsum bankukalum ithu chodikkum. Export cheyyan thayyaredunna suhruthinu ithu ayachu kodukku.')

duo('iet039', 'first_import', 'A', 'office', '3 കാര്യം: ആദ്യ ഇംപോർട്ടിൽ\nശ്രദ്ധിക്കേണ്ടത്!', [('A', 'wide', 'രാഹുലേ, ആദ്യ ഇംപോർട്ടിൽ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'നേഹേ, ഐഇസി മാത്രം പോരാ, എച്ച്എസ് കോഡ് കണ്ടെത്തണം.'), ('A', 'A', 'മറ്റെന്താണ് പ്രധാനമായും പരിശോധിക്കേണ്ടത്?'), ('V', 'wide', 'ബിഎസ്ഐ ക്വാളിറ്റി കൺട്രോൾ ഉത്തരവുകൾ ബാധകമാണോ എന്ന് നോക്കണം.'), ('V', 'V', 'കൂടാതെ കസ്റ്റംസ് ക്ലിയറൻസിനായി ബിൽ ഓഫ് എൻട്രി സമർപ്പിക്കണം.'), ('A', 'wide', 'ഇത് എപ്പോഴാണ് ഫയൽ ചെയ്യേണ്ടത്?')],
 'കപ്പൽ എത്തുന്നതിന് മുൻപ്\nബിൽ ഓഫ് എൻട്രി നൽകുക', topics.CTAS['iec'][0], theme='tip',
 cap_ml='കേരളത്തിൽ ആദ്യമായി വിദേശത്തു നിന്നും ഉൽപ്പന്നങ്ങൾ ഇംപോർട്ട് ചെയ്യുന്നവർ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. കസ്റ്റംസ് ക്ലിയറൻസും നികുതിയും കൃത്യമായി മനസ്സിലാക്കുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to know for those importing products from abroad for the first time in Kerala. Understand customs clearance and taxes properly. Send this to your business friend.',
 cap_mg='Keralathil adhyamayi videshathu ninnu ulpannangal import cheyyunnavar arinjirikkenda karyangal. Customs clearanceum nikuthiyum krithyamayi manassilakku. Ee vivaram ningalude business kuttukaranu ayachu kodukku.')

