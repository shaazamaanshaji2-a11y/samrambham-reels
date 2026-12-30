# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd063', 'staff_left', 'B', 'office', 'സ്റ്റാഫ് ജോലി വിട്ട് കസ്റ്റമറെ\nകൊണ്ടുപോയാൽ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫ് ജോലി വിട്ട് പോകുമ്പോൾ കസ്റ്റമറെ കൊണ്ടുപോയാൽ തടയാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, പോസ്റ്റ് എംപ്ലോയ്മെന്റ് നോൺ കോംപീറ്റ് ക്ലോസുകൾ പൊതുവെ നിയമപരമായി നിലനിൽക്കില്ല.'), ('A', 'A', 'അപ്പോൾ പിന്നെ ബിസിനസ് എങ്ങനെയാണ് സുരക്ഷിതമായി സംരക്ഷിക്കുന്നത്?'), ('V', 'wide', 'ജോലിയിലുള്ള സമയത്തെ നോൺ സോളിസിറ്റേഷൻ ക്ലോസുകളും കോൺഫിഡൻഷ്യാലിറ്റിയും വഴിയാണ്.'), ('V', 'V', 'കൂടാതെ കമ്പനിയ്ക്കായി ചെയ്യുന്ന വർക്കുകളുടെ ഐപി അസൈൻമെന്റും വളരെ പ്രധാനമാണ്.'), ('A', 'wide', 'വ്യക്തമായ കരാറുകൾ ഉണ്ടെങ്കിൽ ഈ പ്രശ്നം കുറയ്ക്കാൻ സാധിക്കുമല്ലേ.')],
 'കരാറുകൾ കൃത്യമാക്കുക\nബിസിനസ് സുരക്ഷിതമാക്കുക', topics.CTAS['staff'][0], theme='crm',
 cap_ml='കേരളത്തിലെ ബിസിനസുകളിൽ സ്റ്റാഫ് ജോലി വിട്ട് പോകുമ്പോൾ കസ്റ്റമറെ കൊണ്ടുപോയാൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Important things to know about staff leaving and client data in Kerala businesses.',
 cap_mg='Kerala business owner aayirikkuvanel, staff joli vittu pokumbol undakunna karyangal.')

duo('sfd064', 'training_bond', 'B', 'shop', 'ട്രെയിനിംഗ് ബോണ്ട് നടക്കുമോ?', [('A', 'wide', 'സുരേഷേ, ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിച്ചാൽ മുഴുവൻ തുകയും ഈടാക്കാനാകുമോ?'), ('V', 'V', 'ബിനൂ, ഇല്ല, മുഴുവൻ തുകയും കോടതി അനുവദിക്കണമെന്നില്ല.'), ('A', 'A', 'പിന്നെ എന്താണ് ഇതിന്റെ നിയമപരമായ രീതി അറിയാമോ?'), ('V', 'wide', 'യഥാർത്ഥ പരിശീലന ചെലവ് പോലുള്ള ന്യായമായ നഷ്ടപരിഹാരം മാത്രമെ അനുവദിക്കൂ.'), ('V', 'V', 'ഇന്ത്യൻ കോൺട്രാക്റ്റ് ആക്ട് സെക്ഷൻ 74 പ്രകാരമാണ് ഇത് തീരുമാനിക്കുന്നത്.'), ('A', 'wide', 'ബോണ്ട് ഉണ്ടാക്കുമ്പോൾ ഈ നിയമം അറിഞ്ഞിരിക്കേണ്ടത് അത്യാവശ്യമാണ്.')],
 'യഥാർത്ഥ ചെലവ് മാത്രം\nകോടതികൾ അനുവദിക്കൂ', topics.CTAS['staff'][1], theme='faq',
 cap_ml='കേരളത്തിൽ സ്റ്റാഫുകൾക്ക് ട്രെയിനിംഗ് ബോണ്ട് വയ്ക്കുമ്പോൾ അറിയേണ്ട നിയമപരമായ കാര്യങ്ങൾ.',
 cap_en='Legal rules about training bonds for employees in Kerala business.',
 cap_mg='Training bond vekkumbol ariyendi varunna legal karyangal.')

duo('sfd065', 'consultant_intern', 'B', 'teashop', 'കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nമതിയോ?', [('A', 'wide', 'വിഷ്ണൂ, കൺസൾട്ടന്റുകൾക്കും ഫ്രീലാൻസർമാർക്കും സാധാരണ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ മതിയോ?'), ('V', 'V', 'അനൂ, പോര, അവർക്കായി പ്രത്യേകം കൺസൾട്ടന്റ് കരാർ തന്നെ വേണം.'), ('A', 'A', 'അതിൽ എന്തൊക്കെയാണ് പ്രധാനമായും ഉൾപ്പെടുത്തേണ്ടത്?'), ('V', 'wide', 'ജോലിയുടെ വ്യാപ്തി, പേയ്മെന്റ് രീതി, ഐപി അസൈൻമെന്റ് എന്നിവ വ്യക്തമായിരിക്കണം.'), ('V', 'V', 'ലേബർ കോഡുകൾ പ്രകാരം ജീവനക്കാർക്കും കൺസൾട്ടന്റുകൾക്കും വ്യത്യാസങ്ങളുണ്ട്.'), ('A', 'wide', 'ഇനി മുതൽ കൺസൾട്ടന്റുകൾക്ക് പ്രത്യേക കരാർ നൽകാം.')],
 'വ്യത്യസ്ത കരാറുകൾ\nഉപയോഗിക്കുക', topics.CTAS['staff'][0], theme='new',
 cap_ml='കേരളത്തിലെ ബിസിനസുകളിൽ കൺസൾട്ടന്റുകൾക്ക് നൽകേണ്ട കരാറുകളെക്കുറിച്ചുള്ള അറിവുകൾ.',
 cap_en='Why consultants need separate agreements instead of appointment letters.',
 cap_mg='Consultants and freelancersinu vendi vekkendi varunna agreements.')

