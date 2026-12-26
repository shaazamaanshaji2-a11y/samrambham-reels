# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd054', 'staff_left', 'B', 'office', 'സ്റ്റാഫ് ജോലി വിട്ട് കസ്റ്റമറെ\nകൊണ്ടുപോയാൽ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫ് ജോലി വിട്ട് കസ്റ്റമറെ കൊണ്ടുപോയാൽ? അപ്പോൾ എന്ത് ചെയ്യാൻ പറ്റും?'), ('V', 'V', 'നേഹേ, എംപ്ലോയ്മെന്റ് അഗ്രിമെന്റിൽ നോൺ സോളിസിറ്റേഷൻ ക്ലോസ് വയ്ക്കണം.'), ('A', 'A', 'അത് വെച്ചാൽ പിന്നെ കസ്റ്റമറെ കൊണ്ടുപോകില്ലേ?'), ('V', 'wide', 'ജോലിയിൽ ഉള്ളപ്പോൾ കമ്പനി വിവരങ്ങളും ക്ലയന്റുകളെയും സംരക്ഷിക്കാൻ ഇത് സഹായിക്കും.'), ('V', 'V', 'എന്നാൽ ജോലി വിട്ട ശേഷമുള്ള നിയന്ത്രണങ്ങൾ നിയമപരമായി നിലനിൽക്കാൻ ബുദ്ധിമുട്ടാണ്.'), ('A', 'wide', 'അപ്പോൾ കോൺഫിഡൻഷ്യാലിറ്റി അഗ്രിമെന്റ് കൂടി വെക്കുന്നത് നന്നായിരിക്കും അല്ലേ?')],
 'കസ്റ്റമർ ഡാറ്റ സുരക്ഷിതമാക്കാൻ\nശരിയായ കരാർ ഒപ്പിടുവിക്കുക', topics.CTAS['staff'][1], theme='crm',
 cap_ml='സ്റ്റാഫ് ജോലി വിട്ട് പോകുമ്പോൾ കസ്റ്റമർ ഡാറ്റ പോകാൻ സാധ്യതയുണ്ടോ? ഈ കാര്യം എല്ലാ ബിസിനസുകാരും അറിഞ്ഞിരിക്കണം. ബിസിനസ് വളർത്താൻ സഹായിക്കുന്ന ഇത്തരം വിവരങ്ങൾ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Worried about staff leaving and taking clients? Know how to protect your business legally. Share this with a business owner friend.',
 cap_mg='Staff joli vittu poyal customerne kondu pokumo? Ee karyam ellarum arinjirikkanam. Share this with your business owner friend.')

duo('sfd055', 'training_bond', 'B', 'shop', 'ട്രെയിനിംഗ് ബോണ്ട് നടക്കുമോ?', [('A', 'wide', 'സുരേഷേ, ട്രെയിനിംഗ് ബോണ്ട് നടക്കുമോ? മുഴുവൻ തുകയും ഈടാക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ബിനൂ, കോടതികൾ മുഴുവൻ തുകയും അനുവദിക്കാറില്ല, യഥാർത്ഥ പരിശീലന ചെലവ് മാത്രേ കിട്ടു.'), ('A', 'A', 'അപ്പോൾ ബോണ്ട് വെച്ചിട്ട് കാര്യമില്ലേ?'), ('V', 'wide', 'ന്യായമായ തുക മാത്രമേ നഷ്ടപരിഹാരമായി ചോദിക്കാൻ നിയമപരമായി സാധിക്കൂ.'), ('V', 'V', 'അതുകൊണ്ട് ബോണ്ട് തുക കണക്കാക്കുമ്പോൾ യഥാർത്ഥ ചെലവ് മാത്രം വെക്കുക.'), ('A', 'wide', 'ഇത് മനസ്സിലാക്കിയില്ലെങ്കിൽ നഷ്ടം നമ്മൾ സഹിക്കേണ്ടി വരും.')],
 'ബോണ്ട് തുക കണക്കാക്കുമ്പോൾ\nയഥാർത്ഥ ചെലവ് മാത്രം വെക്കുക', topics.CTAS['staff'][0], theme='faq',
 cap_ml='ട്രെയിനിംഗ് ബോണ്ട് വെക്കുമ്പോൾ എന്ത് ശ്രദ്ധിക്കണം? മുഴുവൻ തുകയും കിട്ടുമോ? പുതിയ വിവരങ്ങൾ അറിയാൻ പേജ് പിന്തുടരൂ.',
 cap_en='Are training bonds fully enforceable in Kerala businesses? Learn what the rules say about recovery costs.',
 cap_mg='Training bond vekkumbol muzhuvan thukayum kittumo? Ithu arinjirikkanam. Comment STAFF for more updates.')

duo('sft056', 'consultant_intern', 'B', 'teashop', '3 കാര്യം: കൺസൾട്ടന്റിന്\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ മതിയോ?', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ മതിയോ?'), ('V', 'V', 'അനൂ, കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ അല്ല നൽകേണ്ടത്, പകരം സെപ്പറേറ്റ് കരാർ വേണം.'), ('A', 'A', 'രണ്ടും തമ്മിൽ എന്താണ് വ്യത്യാസം?'), ('V', 'wide', 'സ്കോപ്പ്, പേയ്മെന്റ്, ഐപി അസൈൻമെന്റ് എന്നിവ കൺസൾട്ടന്റ് കരാറിൽ വ്യക്തമായിരിക്കണം.'), ('V', 'V', 'ഇത് തൊഴിൽ നിയമങ്ങൾക്ക് കീഴിലല്ല വരുന്നത്, പ്രൊഫഷണൽ സർവീസ് കരാറാണ്.'), ('A', 'wide', 'ഇനി മുതൽ കൺസൾട്ടന്റുകൾക്കായി പ്രത്യേക കരാർ തന്നെ ഉണ്ടാക്കാം.')],
 'കൺസൾട്ടന്റുകൾക്കായി എപ്പോഴും\nപ്രത്യേക കരാർ തയ്യാറാക്കുക', topics.CTAS['staff'][1], theme='tip',
 cap_ml='കൺസൾട്ടന്റുകളെ വെക്കുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ മതിയോ? ഈ നിയമം അറിഞ്ഞിരിക്കൂ. ഓഫീസിൽ പുതിയ ആളെ എടുക്കുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do consultants need appointment letters or a separate agreement? Find out now and share with someone starting a business.',
 cap_mg='Consultantin appointment letter mathiyo? Ee karyam arinjirikkanam. Share this with a friend starting a business.')

