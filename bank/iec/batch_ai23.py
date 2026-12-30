# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied053', 'first_exporter', 'B', 'office', 'ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി\nവേണോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി വേണോ?'), ('V', 'V', 'നേഹേ, അതെ, പാൻ കാർഡിനൊപ്പം 10 അക്ക ഐഇസി കോഡ് വേണം.'), ('A', 'A', 'ഇത് എന്തിനാണ് പ്രധാനമായി ചോദിക്കുന്നത്?'), ('V', 'wide', 'കസ്റ്റംസും ബാങ്കുകളും ഇടപാടുകൾക്ക് ഇത് ചോദിക്കും.'), ('V', 'V', 'ഇത് പാനിനോട് ലിങ്ക് ചെയ്ത ഡിജിഎഫ്ടി പോർട്ടലിൽ നിന്നാണ്.'), ('A', 'A', 'ഇത് എപ്പോഴെങ്കിലും തീർന്നുപോകുമോ?'), ('V', 'wide', 'ഇല്ല, പക്ഷെ വർഷം തോറും ഏപ്രിൽ-ജൂൺ മാസത്തിനുള്ളിൽ അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'wide', 'ഇത് ഉടൻ തന്നെ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'ഐഇസി പുതുക്കാൻ മറക്കരുത്,\nഇല്ലെങ്കിൽ ഡീആക്റ്റിവേറ്റ് ആകും.', topics.CTAS['iec'][1], theme='crm',
 cap_ml='കേരളത്തിൽ നിന്ന് പുതിയ ബിസിനസ് ഉടമകൾ ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യുമ്പോൾ ഐഇസി കോഡ് എങ്ങനെ എടുക്കണം എന്ന് നോക്കാം.',
 cap_en='Important steps for new exporters in Kerala regarding IEC code and DGFT update.',
 cap_mg='Kerala business owners aadyamayi export cheyymbol IEC code edukkendathu engane ennu nokkam. Send this to a friend starting export!')

duo('ied054', 'spice_trade', 'A', 'shop', 'ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'സുരേഷേ, ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ബിനൂ, ഐഇസി കോഡും അനുബന്ധ ലൈസൻസുകളും നിർബന്ധമാണ്.'), ('A', 'A', 'ഇത് എവിടെ നിന്നാണ് ലഭിക്കുന്നത്?'), ('V', 'wide', 'ഡിജിഎഫ്ടി പോർട്ടലിൽ നിന്ന് പാൻ വഴി ഇത് ലഭിക്കും.'), ('V', 'V', 'കസ്റ്റംസ് ക്ലിയറൻസിന് കൊമേർഷ്യൽ ഇൻവോയ്സ് വേണം.'), ('A', 'A', 'ഇത് ഓരോ വർഷവും പുതുക്കേണ്ടതുണ്ടോ?'), ('V', 'wide', 'തീർച്ചയായും, വർഷം തോറും ഏപ്രിൽ ജൂൺ മാസത്തിൽ അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'wide', 'ഈ വിവരം ഗൾഫിലേക്ക് സാധനങ്ങൾ അയക്കുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')],
 'മസാല കയറ്റി അയക്കാൻ\nഐഇസി കോഡ് നിർബന്ധമാണ്.', topics.CTAS['iec'][0], theme='faq',
 cap_ml='കേരളത്തിലെ കടകളിൽ നിന്ന് ഗൾഫിലേക്ക് മസാല സാധനങ്ങൾ കയറ്റി അയക്കാൻ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Essential export guidelines for sending spices from Kerala to Gulf markets.',
 cap_mg='Kerala shop owners Gulf-ilekku masala export cheyymbol ശ്രദ്ധിക്കേണ്ട rixam. Send this to your friend exporting spices!')

duo('iet055', 'first_import', 'B', 'cafe', '3 കാര്യം: ആദ്യ ഇംപോർട്ടിൽ\nശ്രദ്ധിക്കേണ്ടത്!', [('A', 'wide', 'റോഷാ, ആദ്യ ഇംപോർട്ടിൽ ശ്രദ്ധിക്കേണ്ടത് എന്ത്?'), ('V', 'V', 'ആൽവിനേ, 3 കാര്യം: എച്ച്എസ് കോഡ്, ബിഐഎസ് പരിശോധന, ജിഎസ്ടി രജിസ്ട്രേഷൻ.'), ('A', 'A', 'ഇവയെല്ലാം എന്തിനാണ് പരിശോധിക്കുന്നത്?'), ('V', 'wide', 'കസ്റ്റംസ് ക്ലിയറൻസിന് ഇത് വളരെ പ്രധാനമാണ്.'), ('V', 'V', 'ഐസ്ഗേറ്റ് പോർട്ടലിൽ ബിൽ ഓഫ് എൻട്രി ഫയൽ ചെയ്യണം.'), ('A', 'A', 'വൈകിയാൽ എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('V', 'wide', 'തുറമുഖത്ത് കിടക്കുന്നതിന് അധിക തുക നൽകേണ്ടി വരും.'), ('A', 'wide', 'ഇംപോർട്ട് ചെയ്യുന്ന എന്റെ ബിസിനസ് സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കാം.')],
 'ആദ്യ ഇംപോർട്ടിൽ കസ്റ്റംസ്\nനിയമങ്ങൾ\nകൃത്യമായി പാലിക്കുക.', topics.CTAS['iec'][0], theme='tip',
 cap_ml='കേരളത്തിൽ ബിസിനസിനായി വിദേശത്ത് നിന്ന് സാധനങ്ങൾ ഇറക്കുമതി ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട നിയമങ്ങൾ.',
 cap_en='Important import guidelines and customs clearance tips for Kerala businesses.',
 cap_mg='Kerala business owner aadyamayi import cheyymbol arinjirikkenda karyangal. Send this to your friend importing goods!')

