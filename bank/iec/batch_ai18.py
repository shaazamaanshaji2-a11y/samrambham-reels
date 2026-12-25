# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied040', 'first_exporter', 'A', 'office', 'ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി\nവേണോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി വേണോ?'), ('V', 'V', 'നേഹേ, അതെ, സാധനങ്ങൾ വിദേശത്തേക്ക് അയക്കാൻ ഐഇസി കോഡ് വേണം.'), ('A', 'A', 'ഇത് ബിസിനസ് പാനിനാണോ കിട്ടുക?'), ('V', 'wide', 'അതെ, ഡിജിഎഫ്ടി പോർട്ടലിൽ ബിസിനസ് പാൻ ലിങ്ക് ചെയ്താണ് ഇത് എടുക്കുന്നത്.'), ('V', 'V', 'ഇത് ഒരിക്കൽ എടുത്താൽ തീരില്ല, എല്ലാ വർഷവും ഏപ്രിൽ ജൂൺ മാസത്തിനുള്ളിൽ ഓൺലൈൻ അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'wide', 'ശരി, ഞാൻ ഉടൻ തന്നെ അപ്ഡേറ്റ് ചെയ്തോളാം.')],
 'ഐഇസി കോഡ്\nവർഷം തോറും അപ്ഡേറ്റ് ചെയ്യുക.', topics.CTAS['iec'][0], theme='crm',
 cap_ml='സാധനങ്ങൾ വിദേശത്തേക്ക് അയക്കാൻ ഡിജിഎഫ്ടി പോർട്ടലിൽ നിന്ന് ഐഇസി കോഡ് എങ്ങനെ എടുക്കണം എന്ന് അറിയാമോ? ബിസിനസ് പാൻ ഉപയോഗിച്ച് ഇത് നേടാം. ഈ വിവരം കയറ്റുമതി ചെയ്യുന്ന ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know how to get an IEC code from the DGFT portal for exporting goods? It can be obtained using the business PAN. Share this info with a friend who exports.',
 cap_mg='Sadhanaangal videshathekk ayakkan DGFT portal-il ninn IEC code engane edukkanam ennu ariyamo? Business PAN upayogichu ithu nedam. Ee vivaram kayatumathi cheyyunna oru suhruthinu ayachu kodukkoo.')

duo('ied041', 'spice_trade', 'B', 'shop', 'ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'സുരേഷേ, ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ബിനൂ, മസാലകൾ അയക്കാൻ ആദ്യം ഐഇസി കോഡ് നിർബന്ധമാണ്.'), ('A', 'A', 'കസ്റ്റംസ് ക്ലിയറൻസിന് വേറെ എന്തെങ്കിലും ശ്രദ്ധിക്കണോ?'), ('V', 'wide', 'ഐഇസി മാത്രം പോരാ, കമ്മേർഷ്യൽ ഇൻവോയ്സും പാക്കിംഗ് ലിസ്റ്റും കൃത്യമായിരിക്കണം.'), ('V', 'V', 'കൂടാതെ കയറ്റുമതി ചെയ്യുന്ന ഉൽപ്പന്നത്തിന്റെ എച്ച് എസ് കോഡ് നോക്കി ബാക്കി നടപടികൾ ചെയ്യണം.'), ('A', 'wide', 'ഞാൻ ഈ രേഖകൾ എല്ലാം കൃത്യമായി പരിശോധിക്കാം.')],
 'രേഖകൾ എല്ലാം\nകൃത്യമായി സൂക്ഷിക്കുക.', topics.CTAS['iec'][1], theme='faq',
 cap_ml='ഗൾഫിലേക്ക് മസാല കയറ്റുമതി ചെയ്യുമ്പോൾ ഐഇസി കോഡും ഇൻവോയ്സും അടക്കം എന്തൊക്കെ രേഖകൾ വേണം എന്ന് നോക്കൂ. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check out what documents like IEC code and invoice are needed when exporting spices to the Gulf. Send this info to a friend who does business.',
 cap_mg='Gulf-ilekku masala kayatumathi cheyyumpol IEC code-um invoice-um adakkam entokke രേഖകൾ venam ennu nookkoo. Ee vivaram business cheyyunna oru suhruthinu ayachu kodukkoo.')

duo('iet042', 'first_import', 'A', 'teashop', '3 കാര്യം: ആദ്യ ഇംപോർട്ടിൽ\nശ്രദ്ധിക്കേണ്ടത്!', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: ആദ്യ ഇംപോർട്ടിൽ ശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'അനൂ, ആദ്യം ഉൽപ്പന്നത്തിന്റെ ശരിയായ എച്ച് എസ് കോഡ് കണ്ടെത്തുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'കസ്റ്റംസ് ഡ്യൂട്ടിയും ഐജിഎസ്റ്റും ഉൾപ്പെടെയുള്ള ലാൻഡഡ് കോസ്റ്റ് കണക്കാക്കണം.'), ('V', 'V', 'മൂന്നാമതായി, കപ്പൽ എത്തുന്നതിന് മുൻപ് ഐസ്ഗേറ്റ് പോർട്ടലിൽ ബിൽ ഓഫ് എൻട്രി ഫയൽ ചെയ്യണം.'), ('A', 'wide', 'വളരെ ഉപകാരപ്രദമായ വിവരങ്ങൾ, നന്ദി.')],
 'ഇംപോർട്ട് ചെയ്യുമ്പോൾ\nചെലവുകൾ മുൻകൂട്ടി കണക്കാക്കുക.', topics.CTAS['iec'][0], theme='tip',
 cap_ml='ആദ്യമായി സാധനങ്ങൾ ഇറക്കുമതി ചെയ്യുമ്പോൾ എച്ച് എസ് കോഡ്, ലാൻഡഡ് കോസ്റ്റ്, ബിൽ ഓഫ് എൻട്രി എന്നിവ എങ്ങനെ നോക്കണം? ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to check HS code, landed cost, and bill of entry when importing goods for the first time? Send this info to a friend starting a new business.',
 cap_mg='Aadhyamayi sadhanaangal irakkumathi cheyyumpol HS code, landed cost, bill of entry enniva engane nokkanam? Ee vivaram puthiya business thudangunna oru suhruthinu ayachu kodukkoo.')

