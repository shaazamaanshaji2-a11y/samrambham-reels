# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied043', 'first_exporter', 'A', 'shop', 'ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി\nവേണോ?', [('A', 'wide', 'സുരേഷേ, ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി വേണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, വിദേശത്തേക്ക് സാധനങ്ങൾ അയക്കാൻ ഐഇസി വേണം.'), ('A', 'A', 'ഐഇസി എന്നാൽ എന്താണ്?'), ('V', 'wide', 'ഇത് ബിസിനസ് പാൻ കാർഡുമായി ബന്ധിപ്പിച്ച പത്ത് അക്ക കോഡാണ്.'), ('V', 'V', 'കസ്റ്റംസും ബാങ്കുകളും ഇത് പരിശോധിച്ച ശേഷമേ അനുമതി നൽകൂ.'), ('A', 'wide', 'ഇത് കാലാവധി കഴിയുന്നതാണോ?')],
 'ഐഇസി പുതുക്കാൻ മറക്കരുത്\nഎല്ലാ വർഷവും ഓൺലൈൻ വഴി', topics.CTAS['iec'][0], theme='faq',
 cap_ml='ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യുന്നവർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ബിസിനസ് പാൻ കാർഡ് ഉപയോഗിച്ച് എങ്ങനെ ഐഇസി നേടാം? ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential things to know for first-time exporters from Kerala. How to get IEC using business PAN card? Send this to your business friends.',
 cap_mg='Aadyamayi export cheyyunnavar arinjirikkenda karyangal. Business PAN card upayogichu engane IEC nedam? Ee vivaram ningalude business suhruthukalkku ayachu kodukku.')

duo('ied044', 'spice_trade', 'B', 'teashop', 'ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'വിഷ്ണൂ, ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'അനൂ, ആദ്യം ബിസിനസിന് ഐഇസി കോഡ് എടുക്കണം.'), ('A', 'A', 'മറ്റെന്തെങ്കിലും ലൈസൻസുകൾ വേണോ?'), ('V', 'wide', 'ഫുഡ് സേഫ്റ്റി ലൈസൻസും കയറ്റുമതിക്ക് ആവശ്യമാണ്.'), ('V', 'V', 'കസ്റ്റംസ് പരിശോധനയ്ക്കായി രേഖകൾ കൃത്യമായി സൂക്ഷിക്കണം.'), ('A', 'wide', 'ശരി, ഈ രേഖകൾ ഉടൻ ശരിയാക്കാം.')],
 'മസാല കയറ്റുമതിക്ക് വേണ്ടത്\nഐഇസി കോഡും അനുബന്ധ ലൈസൻസും', topics.CTAS['iec'][1], theme='crm',
 cap_ml='ഗൾഫിലേക്ക് മസാല കയറ്റുമതി ചെയ്യാൻ ആഗ്രഹിക്കുന്നവർക്ക് വേണ്ടിയുള്ള വിവരങ്ങൾ. ആവശ്യമായ ലൈസൻസുകളും രേഖകളും എന്തൊക്കെയാണ്? ഈ വിവരം ഗൾഫിൽ ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Information for those who want to export spices to Gulf. What are the required licenses and documents? Send this to your friend doing business in the Gulf.',
 cap_mg='Gulfilekku masala export cheyyan agrahikunnavarkku vendiyulla vivarangal. Avashyamaaya licensukalum rekhakalum entokkeyanu? Ee vivaram Gulf-il business cheyyunna kuttarkanu ayachu kodukku.')

duo('iet045', 'first_import', 'A', 'office', '3 കാര്യം: ആദ്യ ഇംപോർട്ടിൽ\nശ്രദ്ധിക്കേണ്ടത്!', [('A', 'wide', 'രാഹുലേ, 3 കാര്യം: ആദ്യ ഇംപോർട്ടിൽ ശ്രദ്ധിക്കേണ്ടത്!'), ('V', 'V', 'നേഹേ, ആദ്യം സാധനങ്ങളുടെ എച്ച് എസ് കോഡ് കണ്ടെത്തണം.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് പ്രയോജനം?'), ('V', 'wide', 'അത് വഴി ഡ്യൂട്ടി എത്രയെന്ന് കൃത്യമായി കണക്കാക്കാം.'), ('V', 'V', 'പിന്നെ കസ്റ്റംസ് ക്ലിയറൻസിനായി ഐഇസി നിർബന്ധമാണ്.'), ('A', 'wide', 'വളരെ നന്ദി, ഇത് വളരെ ഉപകാരപ്രദമാണ്.')],
 'ഇംപോർട്ട് ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കുക\nഎച്ച് എസ് കോഡ് നിർബന്ധം', topics.CTAS['iec'][0], theme='tip',
 cap_ml='ആദ്യമായി സാധനങ്ങൾ ഇറക്കുമതി ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. എച്ച് എസ് കോഡും കസ്റ്റംസ് നടപടികളും എങ്ങനെ മനസ്സിലാക്കാം? ഈ വിവരം പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three important things to know when importing goods for the first time. How to understand HS code and customs procedures? Send this to your friend starting a new business.',
 cap_mg='Aadyamayi sadhanangal irakkumathi cheyumbol arinjirikkenda moonnu pradhana karyangal. HS code-um customs nadapadikalum engane manassilakkam? Ee vivaram puthiyayi business thudangunna suhruthinu ayachu kodukku.')

