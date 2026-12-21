# iec: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied034', 'spice_trade', 'B', 'office', 'ഗൾഫിലേക്ക് മസാല എക്സ്പോർട്ട് ചെയ്യാൻ\nഎന്തൊക്കെ വേണം?', [('A', 'wide', 'രാഹുലേ, ഗൾഫിലേക്ക് കുറച്ച് മസാല പൊടികൾ അയക്കാൻ എന്തൊക്കെ ലൈസൻസ് വേണം?'), ('V', 'V', 'നേഹേ, പ്രധാനമായി ഡിജിഎഫ്റ്റി നൽകുന്ന 10 അക്ക ഐഇസി കോഡ് വേണം.'), ('A', 'A', 'ഇത് ബിസിനസ്സ് പാൻ കാർഡുമായി ലിങ്ക് ചെയ്ത ഒന്നാണോ?'), ('V', 'wide', 'അതെ, ഒരു പാനിന് ഒരു ഐഇസി മാത്രമേ ലഭിക്കൂ. കസ്റ്റംസിനും ബാങ്കിനും ഇത് വേണം.'), ('V', 'V', 'കൂടാതെ വർഷവും ഏപ്രിൽ-ജൂൺ മാസങ്ങളിൽ ഇത് ഓൺലൈനായി പുതുക്കണം.'), ('A', 'wide', 'ശരി, എങ്കിൽ ഐഇസി ഉടൻ തന്നെ അപ്ലൈ ചെയ്യാം.')],
 'എക്സ്പോർട്ട് തുടങ്ങാൻ\nഐഇസി നിർബന്ധമാണ്', topics.CTAS['iec'][1], theme='faq',
 cap_ml='ഗൾഫിലേക്ക് മസാല എക്സ്പോർട്ട് ചെയ്യാൻ ആഗ്രഹിക്കുന്നവർ ഐഇസി കോഡ് എടുത്തു എന്ന് ഉറപ്പാക്കുക. പാൻ കാർഡുമായി ലിങ്ക് ചെയ്യുന്ന ഈ കോഡ് കസ്റ്റംസ് പരിശോധനയ്ക്ക് വേണം. ഈ വിവരം എക്സ്പോർട്ട് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Learn the essential licensing required for exporting spices to Gulf countries. Get your 10-digit IEC code from DGFT linked with your PAN. Send this to a friend starting export business.',
 cap_mg='Gulf-ilekku masala export cheyyan ulla IEC licence kaaryangal ariyoo. Pan card link cheytha IEC code dft portal vazhi edukkaam. Ee video export thudangaon ulla koottukaaranu ayakkoo.')

duo('ied035', 'service_export', 'A', 'cafe', 'സർവീസ് എക്സ്പോർട്ടിന് ഐഇസി എപ്പോൾ\nവേണം?', [('A', 'wide', 'റോഷാ, വിദേശ ക്ലയന്റിന് ഡിസൈൻ സർവീസ് നൽകിയാൽ ഐഇസി നിർബന്ധമാണോ?'), ('V', 'V', 'ആൽവിനേ, ഫോറിൻ ട്രേഡ് പോളിസി ആനുകൂല്യങ്ങൾ എടുക്കുന്നുണ്ടെങ്കിൽ മാത്രം മതി.'), ('A', 'A', 'അത് ബിൽ നൽകിയ ശേഷം എടുത്താൽ പോരേ?'), ('V', 'wide', 'പോരാ, സർവീസ് നൽകുന്ന തീയതിയിൽ തന്നെ ഐഇസി കൈയ്യിൽ ഉണ്ടായിരിക്കണം.'), ('V', 'V', 'അല്ലെങ്കിൽ സാമ്പത്തിക ആനുകൂല്യങ്ങൾ ക്ലെയിം ചെയ്യാൻ കഴിയില്ല.'), ('A', 'wide', 'അയ്യോ, എങ്കിൽ ക്ലയന്റിന് ബിൽ കൊടുക്കും മുൻപ് ഐഇസി എടുക്കാം.')],
 'സർവീസ് എക്സ്പോർട്ടിനും\nഐഇസി സമയം പ്രധാനം', topics.CTAS['iec'][0], theme='crm',
 cap_ml='വിദേശത്തേക്ക് സർവീസ് എക്സ്പോർട്ട് ചെയ്യുമ്പോൾ ലൈസൻസ് നിയമങ്ങൾ ശ്രദ്ധിക്കുക. ഫോറിൻ ട്രേഡ് പോളിസി ആനുകൂല്യങ്ങൾക്ക് ഐഇസി നിർബന്ധമാണ്. ഗൾഫിലോ വിദേശത്തോ ജോലി ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Understand when service exporters need an Import Export Code. If claiming Foreign Trade Policy benefits, have your IEC active before service delivery. Send this to your NRI friend.',
 cap_mg='Service export cheyyunna aalkkarkku IEC niyamangal ariyoo. Foreign trade policy aanoogalyangal kittan bill nalkum munpu IEC edukkanam. Ee info Gulf-ilu ulla suhruthinu ayakkoo.')

duo('iet036', 'first_import', 'A', 'teashop', '3 കാര്യം: ആദ്യ ഇംപോർട്ടിൽ\nശ്രദ്ധിക്കേണ്ടവ!', [('A', 'wide', 'വിഷ്ണൂ, വിദേശത്ത് നിന്ന് സാധനങ്ങൾ ഇംപോർട്ട് ചെയ്യുമ്പോൾ ഐഇസി മാത്രം പോരേ?'), ('V', 'V', 'അനൂ, പോരാ, ആദ്യമായി ചെയ്യുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ഒന്നാമത്, സാധനത്തിന്റെ എച്ച്എസ് കോഡും മൊത്തം നികുതി ചെലവും കണക്കാക്കണം.'), ('V', 'wide', 'രണ്ടാമത്, ഗുണനിലവാര സർട്ടിഫിക്കറ്റ് വേണമോ എന്ന് ഓർഡറിന് മുൻപ് പരിശോധിക്കണം.'), ('V', 'V', 'മൂന്നാമത്, കസ്റ്റംസ് ഡ്യൂട്ടി ക്രമീകരിക്കാൻ ജിഎസ്ടി രജിസ്ട്രേഷൻ വേണം.'), ('A', 'wide', 'മനസ്സിലായി, വലിയ ഓർഡർ നൽകുന്നതിന് മുൻപ് ഇവ കൃത്യമാക്കാം.')],
 'ഇംപോർട്ടിന് മുൻപ്\nനിയമങ്ങൾ മനസ്സിലാക്കൂ', topics.CTAS['iec'][0], theme='tip',
 cap_ml='ആദ്യമായി വിദേശത്ത് നിന്ന് സാധനങ്ങൾ ഇംപോർട്ട് ചെയ്യുമ്പോൾ ഐഇസിക്ക് പുറമെ എച്ച്എസ് കോഡും ബിഐഎസ് നിയമങ്ങളും ജിഎസ്ടിയും അറിയണം. ബിസിനസ്സ് നടത്തുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 essential steps before importing goods using your IEC code. Check HS codes, quality control orders and GST credit rules. Send this to a friend starting an import business.',
 cap_mg='Aadhyamaayi import cheyyumpol ariyenda 3 kaaryangal. HS code, BIS rules, GST bill kaaryangal ariyoo. Ee video kachavadam thudangunna suhruthinu ayakkoo.')

