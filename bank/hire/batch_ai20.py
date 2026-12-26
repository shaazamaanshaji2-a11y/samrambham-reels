# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd051', 'shop_staff', 'B', 'shop', 'കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ്\nലെറ്റർ വേണോ?', [('A', 'wide', 'സുരേഷേ, കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണോ?'), ('V', 'V', 'ബിനൂ, അതെ, പുതിയ ലേബർ കോഡ് അനുസരിച്ച് ഓരോ ജീവനക്കാരനും ഇത് നിർബന്ധമാണ്.'), ('A', 'A', 'പഴയ കടയാണെങ്കിലും ഇത് വേണോ?'), ('V', 'wide', 'തീർച്ചയായും, ജോലി സമയവും ശമ്പളവും വ്യക്തമാക്കുന്ന രേഖയാണിത്.'), ('V', 'V', 'ഇല്ലെങ്കിൽ ഭാവിയിൽ നിയമപരമായ പ്രശ്നങ്ങൾ വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ഇത് ശരിയാക്കാം.')],
 'ഓരോ സ്റ്റാഫിനും\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകുക', topics.CTAS['hire'][0], theme='faq',
 cap_ml='കേരളത്തിൽ കടകളിൽ പുതിയ സ്റ്റാഫിനെ വെക്കുമ്പോൾ നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം. അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകേണ്ടത് എങ്ങനെയെന്ന് നോക്കൂ.',
 cap_en='Know the rules when hiring staff for your shop in Kerala. Understand how to issue appointment letters.',
 cap_mg='Keralathil kadakalil puthiya staffine vekkumbol niyamangal arinjirikkanam. Appointment letter nalkendathu enganeyennu nokku.')

duo('hrd052', 'hiring_mistake', 'B', 'office', 'തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ എന്ത്\nചെയ്യും?', [('A', 'wide', 'രാഹുലേ, തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, എല്ലാ സ്ഥാനാർത്ഥികൾക്കും ഒരേ ചോദ്യങ്ങളും ഒരു ചെറിയ ജോലിയും നൽകുക.'), ('A', 'A', 'അത് എങ്ങനെ സഹായിക്കും?'), ('V', 'wide', 'അവർ മുൻപ് ചെയ്ത കാര്യങ്ങൾ ചോദിച്ചറിയുക, അനുമാനങ്ങൾ ഒഴിവാക്കാം.'), ('V', 'V', 'കൃത്യമായ റെഫറൻസും പരിശോധിക്കുന്നത് നന്നായിരിക്കും.'), ('A', 'wide', 'ഇനി മുതൽ ഞാൻ ഇത് പാലിക്കാം.')],
 'ശരിയായ ആളെ കണ്ടെത്താൻ\nകൃത്യമായ പരിശോധന വേണം', topics.CTAS['hire'][1], theme='new',
 cap_ml='ബിസിനസ്സിൽ തെറ്റായ നിയമനങ്ങൾ ഒഴിവാക്കാൻ ലളിതമായ വഴികൾ. ഇൻ്റർവ്യൂ സമയത്ത് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ അറിയൂ.',
 cap_en='Simple ways to avoid wrong hires in business. Know what to check during interviews.',
 cap_mg='Businessil thettaya niyamanangal ozhivakkan laliya vazhikal. Interview samayathu shraddikkenda karyangal ariyu.')

duo('hrt053', 'first_employee', 'B', 'teashop', '3 കാര്യം: ആദ്യത്തെ സ്റ്റാഫിനെ\nഎടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'അനൂ, ആദ്യം ജോലിയുടെ സമയവും ശമ്പളവും കൃത്യമായി എഴുതി തയ്യാറാക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'അടുത്തതായി പരിചയവും യോഗ്യതയും മാത്രം നോക്കി തിരഞ്ഞെടുക്കുക.'), ('V', 'V', 'പിന്നെ ഒപ്പുവെച്ച നിയമന ഉത്തരവും പ്രൊബേഷൻ കാലയളവും ഉറപ്പാക്കുക.'), ('A', 'wide', 'വളരെ ഉപകാരപ്രദമായ വിവരം തന്നെ.')],
 'പുതിയ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ\nഈ മൂന്ന് കാര്യം ശ്രദ്ധിക്കൂ', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ആദ്യമായി ഒരു ജീവനക്കാരനെ നിയമിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. ഈ റീൽ പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to know when hiring your first employee. Send this reel to your friend starting a new business.',
 cap_mg='Aadhyamayi oru jeevanakkarane niyamikumbol arinjirikkenda karyangal. Ee reel puthiya business thudangunna ningalude suhruthinu ayachu kodukku.')

