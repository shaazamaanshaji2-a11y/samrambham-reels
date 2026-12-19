# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd039', 'training_bond', 'A', 'office', 'ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിച്ചാൽ\nമുഴുവൻ തുകയും കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിച്ചാൽ മുഴുവൻ തുകയും ഈടാക്കാനാകുമോ?'), ('V', 'V', 'നേഹേ, അല്ല, മുഴുവൻ തുകയും ഒരിക്കലും ലഭിക്കില്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'യഥാർത്ഥ ട്രെയിനിംഗ് ചെലവ് മാത്രമാണ് കോടതികൾ അനുവദിക്കുന്നത്.'), ('V', 'V', 'ഇന്ത്യൻ കോൺട്രാക്റ്റ് ആക്ട് സെക്ഷൻ എഴുപത്തിനാല് പ്രകാരമാണിത്.'), ('A', 'wide', 'അപ്പൊ ബോണ്ട് വെക്കുമ്പോൾ ഇത് ശ്രദ്ധിക്കണം അല്ലേ.')],
 'ട്രെയിനിംഗ് ബോണ്ട് തുക\nന്യായമായത് ആയിരിക്കണം', topics.CTAS['staff'][0], theme='faq',
 cap_ml='കേരളത്തിൽ സ്റ്റാഫുകൾക്ക് ട്രെയിനിംഗ് ബോണ്ട് വെക്കുമ്പോൾ നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം. അപ്പോയിന്റ്മെന്റ് ലെറ്റർ ഒപ്പം കൃത്യമായ വ്യവസ്ഥകളും ഉണ്ടായിരിക്കണം. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important rules about training bonds and employee agreements for Kerala businesses. Send this to a friend who runs a business.',
 cap_mg='Kerala business owner aayi ulla friendinu ithu send cheyyu.')

duo('sfd040', 'consultant_intern', 'A', 'shop', 'കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nകൊടുത്താൽ മതിയോ?', [('A', 'wide', 'സുരേഷേ, കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുത്താൽ മതിയോ?'), ('V', 'V', 'ബിനൂ, പോരാ, കൺസൾട്ടന്റുകൾക്ക് പ്രത്യേകം കരാർ വേണം.'), ('A', 'A', 'അപ്പോയിന്റ്മെന്റ് ലെറ്ററും ഇതും തമ്മിൽ വ്യത്യാസമുണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, സേവനത്തിന്റെ പരിധിയും പ്രതിഫലവും അതിൽ വ്യക്തമാക്കണം.'), ('V', 'V', 'ഇന്റലക്ച്വൽ പ്രോപ്പർട്ടി അവകാശങ്ങളും കരാറിൽ ഉൾപ്പെടുത്തണം.'), ('A', 'wide', 'ശരി, ഇനി മുതൽ കൺസൾട്ടന്റ് കരാർ കൃത്യമായി ഉണ്ടാക്കാം.')],
 'കൺസൾട്ടന്റുകൾക്കായി\nప్రత్యേക കരാർ\nനിർബന്ധമാണ്', topics.CTAS['staff'][1], theme='new',
 cap_ml='ബിസിനസ്സിൽ കൺസൾട്ടന്റുകളെ വെക്കുമ്പോൾ നിയമപരമായ കരാർ ഉണ്ടായിരിക്കണം. ഇത് സ്ഥാപനത്തിന്റെ സുരക്ഷയ്ക്ക് വളരെ പ്രധാനമാണ്. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Why consultants need a separate agreement instead of a standard appointment letter. Send this to a business friend.',
 cap_mg='Business cheyyunna friendinu ithu send cheyyu.')

duo('sft041', 'staff_left', 'A', 'teashop', '3 കാര്യം: ജോലി വിട്ട സ്റ്റാഫ്\nമത്സരിച്ചാൽ', [('A', 'wide', 'വിഷ്ണൂ, ജോലി വിട്ടുപോകുന്ന സ്റ്റാഫുകൾ എതിരായി ബിസിനസ് തുടങ്ങിയാലോ?'), ('V', 'V', 'അനൂ, പോസ്റ്റ് എംപ്ലോയ്മെന്റ് നോൺ കോംപീറ്റ് ക്ലോസുകൾ നിലനിൽക്കില്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ബിസിനസ് ഡാറ്റ സുരക്ഷിതമാക്കുന്നത്?'), ('V', 'wide', 'രഹസ്യസ്വഭാവമുള്ള വിവരങ്ങളും ഐപിയും കൃത്യമായി സംരക്ഷിക്കണം.'), ('V', 'V', 'ജോലിയിലിരിക്കുമ്പോൾ തന്നെ ബാധകമായ നിബന്ധനകൾ വെക്കുക.'), ('A', 'wide', 'ഇക്കാര്യങ്ങൾ നിയമോപദേശത്തോടെ കരാറിൽ ഉൾപ്പെടുത്താം.')],
 'കോൺട്രാക്റ്റ് ആക്ട്\nസെക്ഷൻ ഇരുപത്തിയേഴ്\nശ്രദ്ധിക്കുക', topics.CTAS['staff'][0], theme='tip',
 cap_ml='സ്റ്റാഫുകൾ ജോലി വിട്ടുപോകുമ്പോൾ ബിസിനസ്സ് വിവരങ്ങളും ക്ലയന്റുകളെയും സംരക്ഷിക്കാൻ കരാറുകൾ സഹായിക്കും. ലേബർ ലോ വിദഗ്ധരുടെ സഹായം തേടുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential legal tips on handling staff exits and non-compete clauses in Kerala. Send this to your business friend.',
 cap_mg='Staffs aayi ulla agreementsine patti ariyan ithu send cheyyu.')

