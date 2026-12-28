# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd060', 'staff_left', 'A', 'office', 'സ്റ്റാഫ് ജോലി വിട്ട് കസ്റ്റമറെ\nകൊണ്ടുപോയാൽ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫ് ജോലി വിട്ട് കസ്റ്റമറെ കൊണ്ടുപോയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, എംപ്ലോയ്മെന്റ് അഗ്രിമെന്റിൽ നോൺ സോളിസിറ്റേഷൻ ക്ലോസ് വയ്ക്കണം.'), ('A', 'A', 'അത് വെച്ചാൽ കസ്റ്റമർ പോകുന്നത് തടയാൻ പറ്റുമോ?'), ('V', 'wide', 'ജോലിയിൽ ഇരിക്കുമ്പോൾ കസ്റ്റമറെ കൊണ്ടുപോകുന്നത് നിയമപരമായി തടയാം.'), ('V', 'V', 'ഡാറ്റയും കോൺഫിഡൻഷ്യൽ വിവരങ്ങളും ചോരാതിരിക്കാൻ മുൻകരുതൽ വേണം.'), ('A', 'wide', 'ശരി, ഉടൻ തന്നെ അഗ്രിമെന്റ് അപ്ഡേറ്റ് ചെയ്യാം.')],
 'കസ്റ്റമർ വിവരങ്ങൾ സൂക്ഷിക്കുക,\nനിയമപരമായി നേരിടുക.', topics.CTAS['staff'][0], theme='faq',
 cap_ml='കേരളത്തിലെ ബിസിനസ് ഉടമകൾ അറിഞ്ഞിരിക്കേണ്ട സ്റ്റാഫ് മാനേജ്\u200cമെന്റ് നിയമങ്ങൾ.',
 cap_en='Important staff management guidelines for Kerala business owners.',
 cap_mg='Keralathile business ഉടമകൾ staff management നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം.')

duo('sfd061', 'training_bond', 'B', 'shop', 'ട്രെയിനിംഗ് ബോണ്ട് നടക്കുമോ?', [('A', 'wide', 'സുരേഷേ, ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിച്ചാൽ മുഴുവൻ തുകയും ഈടാക്കാനാകുമോ?'), ('V', 'V', 'ബിനൂ, കോടതികൾ മുഴുവൻ തുകയും തരാൻ ഉത്തരവിടണമെന്നില്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ഈ തുക കണക്കാക്കുന്നത്?'), ('V', 'wide', 'യഥാർത്ഥ ട്രെയിനിംഗ് ചെലവ് മാത്രമാണ് നിയമപ്രകാരം ഈടാക്കാൻ പറ്റുക.'), ('V', 'V', 'ന്യായമായ നഷ്ടപരിഹാരം മാത്രമേ കോടതി അനുവദിക്കൂ.'), ('A', 'wide', 'മനസ്സിലായി, ഇനി മുതൽ ഇത് ശ്രദ്ധിക്കണം.')],
 'ബോണ്ട് തുക ന്യായമായിരിക്കണം,\nകോടതികൾ അതാണ് നോക്കുന്നത്.', topics.CTAS['staff'][1], theme='crm',
 cap_ml='കേരളത്തിലെ സ്ഥാപനങ്ങളിൽ ട്രെയിനിംഗ് ബോണ്ട് വെക്കുമ്പോൾ അറിയേണ്ട നിയമങ്ങൾ.',
 cap_en='Things to know while setting training bonds in Kerala businesses.',
 cap_mg='Keralathile stapanangalil training bond vekkumbol ariyenda niyamangal.')

duo('sft062', 'consultant_intern', 'B', 'cafe', '3 കാര്യം: കൺസൾട്ടന്റിന്\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ മതിയോ?', [('A', 'wide', 'റോഷാ, കൺസൾട്ടന്റിന് സാധാരണ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ മതിയോ?'), ('V', 'V', 'ആൽവിനേ, ഇല്ല, കൺസൾട്ടന്റുകൾക്ക് പ്രത്യേക കൺസൾട്ടന്റ് അഗ്രിമെന്റാണ് വേണ്ടത്.'), ('A', 'A', 'അതിൽ എന്തൊക്കെയാണ് പ്രധാനമായി ഉൾപ്പെടുത്തേണ്ടത്?'), ('V', 'wide', 'ജോലിയുടെ വ്യാപ്തി, പ്രതിഫലം, ഐപി അസൈൻമെന്റ് എന്നിവ വ്യക്തമാക്കണം.'), ('V', 'V', 'സാധാരണ എംപ്ലോയ്മെന്റ് നിയമങ്ങൾ കൺസൾട്ടന്റുകൾക്ക് ബാധകമല്ല.'), ('A', 'wide', 'വ്യക്തമായ കരാർ തയ്യാറാക്കുന്നത് നന്നായിരിക്കും.')],
 'കൺസൾട്ടന്റിന് പ്രത്യേക കരാർ\nവേണം,\nശ്രദ്ധയോടെ കാര്യങ്ങൾ ചെയ്യുക.', topics.CTAS['staff'][0], theme='tip',
 cap_ml='കൺസൾട്ടന്റുകളെ നിയമിക്കുമ്പോൾ കേരളത്തിലെ ബിസിനസുകാർ അറിഞ്ഞിരിക്കേണ്ടത്.',
 cap_en='What Kerala business owners must know when hiring consultants.',
 cap_mg='Consultantsine niyamikkumbol Keralathile businessukar ariyendathu.')

