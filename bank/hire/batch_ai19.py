# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd048', 'shop_staff', 'B', 'shop', 'കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ്\nലെറ്റർ വേണോ?', [('A', 'wide', 'സുരേഷേ, കടയിലേക്ക് പുതിയ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കൽ നിർബന്ധമാണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, ലേബർ കോഡ് അനുസരിച്ച് എല്ലാ ജീവനക്കാർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകണം.'), ('A', 'A', 'ഇത് ചെറിയ കടകൾക്കും ബാധകമാണോ?'), ('V', 'wide', 'അതെ, ജോലി സമയവും ശമ്പളവും വ്യക്തമാക്കുന്ന റിട്ടൺ ഓൺബോർഡിംഗ് എല്ലാ ജോലിക്കാർക്കും വേണം.'), ('V', 'V', 'കൂടാതെ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും പ്രൊബേഷനും കൃത്യമായി പാലിക്കേണ്ടതുണ്ട്.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ എല്ലാ സ്റ്റാഫിനും ലെറ്റർ നൽകാം.')],
 'എല്ലാ ജീവനക്കാർക്കും\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകുക', topics.CTAS['hire'][0], theme='crm',
 cap_ml='കടയിലെ ജീവനക്കാർക്ക് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകേണ്ടതിന്റെ നിയമങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ.',
 cap_en='Check out the appointment letter requirements for shop staff in Kerala businesses.',
 cap_mg='Kadayile staffinu appointment letter kodukunnathu eppozhum nallathaanu.')

duo('hrd049', 'hiring_mistake', 'B', 'office', 'ഇന്റർവ്യൂവിൽ ചോദിക്കേണ്ട ചോദ്യങ്ങൾ\nഎന്തൊക്കെ?', [('A', 'wide', 'രാഹുലേ, ശരിയായ ആളെ തിരഞ്ഞെടുക്കാൻ ഇന്റർവ്യൂവിൽ എന്തൊക്കെ ചോദ്യങ്ങളാണ് ചോദിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, എല്ലാ സ്ഥാനാർത്ഥികൾക്കും ഒരേ ചോദ്യങ്ങളും ഒരു ചെറിയ ജോലി സംബന്ധമായ ടാസ്കും നൽകുക.'), ('A', 'A', 'അവർ ഭാവിയിൽ എന്ത് ചെയ്യും എന്ന് ചോദിച്ചാൽ മതിയോ?'), ('V', 'wide', 'അല്ല, അവർ മുൻപ് സമാനമായ സാഹചര്യങ്ങളിൽ എന്ത് ചെയ്തു എന്ന് ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'V', 'അതോടൊപ്പം സ്ഥാനാർത്ഥിയുടെ എഴുതിയ സമ്മതത്തോടെ മാത്രം ബാക്ക്ഗ്രൗണ്ട് ചെക്ക് നടത്തുക.'), ('A', 'wide', 'ഇനി മുതൽ ഈ രീതിയിൽ തന്നെ ഇന്റർവ്യൂ നടത്താം.')],
 'കഴിവുകൾ പരിശോധിക്കാൻ\nകൃത്യമായ ചോദ്യങ്ങൾ ചോദിക്കുക', topics.CTAS['hire'][1], theme='faq',
 cap_ml='ഇന്റർവ്യൂ സമയത്ത് ശരിയായ രീതിയിൽ ചോദ്യങ്ങൾ ചോദിക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയാം.',
 cap_en='Learn how to ask the right questions during staff interviews.',
 cap_mg='Interviewil right questions chodichuyal correct aale thiranjedukkan pattum.')

duo('hrt050', 'first_employee', 'B', 'teashop', '3 കാര്യം: ആദ്യത്തെ സ്റ്റാഫിനെ\nഎടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'വിഷ്ണൂ, ബിസിനസ്സിലേക്ക് ആദ്യമായി ഒരാളെ ജോലിക്കെടുക്കുമ്പോൾ എന്തൊക്കെയാണ് പ്രധാനമായും നോക്കേണ്ടത്?'), ('V', 'V', 'അനൂ, റോൾ, ജോലി സമയങ്ങൾ, ശമ്പള ബാൻഡ് എന്നിവ വ്യക്തമായി ആദ്യം തന്നെ തയ്യാറാക്കണം.'), ('A', 'A', 'ആളുകളെ കണ്ടെത്താൻ ഏതൊക്കെ മാർഗങ്ങളാണ് ഉള്ളത്?'), ('V', 'wide', 'റെഫറലുകൾ, ജോബ് പോർട്ടലുകൾ, ലിങ്ക്ഡ്ഇൻ എന്നിവ വഴി മികച്ചവരെ കണ്ടെത്താം.'), ('V', 'V', 'കൂടാതെ നിയമപ്രകാരം ശമ്പള ഘടനയും അലവൻസുകളും കൃത്യമായി പാലിക്കേണ്ടതുണ്ട്.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഞാൻ ഇനി കൃത്യമായി പാലിക്കാം.')],
 'ബിസിനസ് വളർച്ചയ്ക്ക്\nശരിയായ സ്റ്റാഫ് കൂട്ടാക്കുക', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ആദ്യമായി ഒരു ജീവനക്കാരനെ നിയമിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Key factors to consider when hiring your very first business employee.',
 cap_mg='Puthiya staffine edukkumbol ariyendi varunna mukhyapetta karyangal.')

