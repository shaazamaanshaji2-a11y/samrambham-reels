# hire: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd015', 'shop_staff', 'A', 'shop', 'കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ്\nലെറ്റർ വേണോ?', [('A', 'wide', 'സുരേഷേ, കടയിൽ ഒരു പുതിയ സ്റ്റാഫിനെ വച്ചു, ഇവർക്ക് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും കൊടുക്കണം, പുതിയ ലേബർ കോഡ് അനുസരിച്ച് എല്ലാ ജീവനക്കാർക്കും ലെറ്റർ നിർബന്ധമാണ്.'), ('A', 'A', 'ചെറിയ കടകൾക്കും ഇത് ബാധകമാണോ?'), ('V', 'wide', 'അതെ, ജോലി സമയം, ശമ്പളം എന്നിവ വ്യക്തമാക്കുന്ന അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകണം.'), ('V', 'V', 'കടകൾക്ക് ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും ആവശ്യമാണ്.'), ('A', 'wide', 'പുതിയ കട തുടങ്ങുന്ന എന്റെ ഫ്രണ്ടിന് ഇത് അയച്ചു കൊടുക്കാം!')],
 'പുതിയ കട തുടങ്ങുന്ന ഫ്രണ്ടിന്\nഇത് അയച്ചു കൊടുക്കൂ!', topics.CTAS['hire'][0], theme='faq',
 cap_ml='കേരളത്തിൽ പുതിയ കട തുടങ്ങുമ്പോൾ ലേബർ നിയമങ്ങളും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും ശ്രദ്ധിക്കുക. നിങ്ങളുടെ കടയിലെ ജീവനക്കാർക്ക് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകാൻ മറക്കരുത്. പുതിയ കട തുടങ്ങുന്ന നിങ്ങളുടെ ഫ്രണ്ടിന് ഇത് അയച്ചു കൊടുക്കൂ!',
 cap_en='When starting a shop in Kerala, ensure compliance with Labour Codes and Shops Act registration. Always provide an appointment letter to staff. Share this with a friend starting a new shop!',
 cap_mg='Keralathil puthiya kada thudangubol labour niyamangalum Shops Act registrationum sradhikkuka. Staffin appointment letter nalkanam. Puthiya kada thudangunna ningalude friendinithu ayachu kodukkoo!')

duo('hrd016', 'tech_hire', 'A', 'office', 'ആളെ എടുക്കുമ്പോൾ ഇന്റർവ്യൂവിൽ എന്ത്\nചോദിക്കണം?', [('A', 'wide', 'രാഹുലേ, ഇന്റർവ്യൂവിൽ എന്തൊക്കെ കാര്യങ്ങളാണ് ചോദിക്കേണ്ടത് എന്ന് സംശയമുണ്ട്.'), ('V', 'V', 'നേഹേ, മുൻപ് ചെയ്ത കാര്യങ്ങളെക്കുറിച്ച് ചോദിക്കുക, ഇനി എന്ത് ചെയ്യും എന്നല്ല.'), ('A', 'A', 'ഒരു ചെറിയ ടാസ്ക് കൊടുക്കുന്നത് നല്ലതാണോ?'), ('V', 'wide', 'തീർച്ചയായും, ജോലിയുമായി ബന്ധപ്പെട്ട ചെറിയ ടാസ്ക് നൽകുന്നത് കാര്യങ്ങൾ വ്യക്തമാക്കും.'), ('V', 'V', 'എല്ലാ ഉദ്യോഗാർത്ഥികളോടും ഒരേ ചോദ്യങ്ങൾ ചോദിക്കാൻ ശ്രദ്ധിക്കുക.'), ('A', 'wide', 'ഇനി മുതൽ അങ്ങനെ തന്നെ ഇന്റർവ്യൂ നടത്താം!')],
 'വ്യക്തമായ ഇന്റർവ്യൂ\nനല്ല ജീവനക്കാരെ തരും!', topics.CTAS['hire'][1], theme='new',
 cap_ml='ബിസിനസ്സിലേക്ക് ആളുകളെ തെരഞ്ഞെടുക്കുമ്പോൾ കൃത്യമായ ഇന്റർവ്യൂ രീതികൾ പിന്തുടരുക. പ്രാക്ടിക്കൽ ടാസ്കുകൾ നൽകുന്നത് അനുയോജ്യരായ ആളുകളെ കണ്ടെത്താൻ സഹായിക്കും. നിങ്ങളുടെ ബിസിനസ്സ് സംശയങ്ങൾ കമന്റ് ചെയ്യുമല്ലോ?',
 cap_en='Follow proper interview techniques when hiring for your business. Practical tasks help in finding the right candidates. What hiring challenges do you face in your business?',
 cap_mg='Businessilekku aalukale theranjedukkumbol krithyamaya interview reethikal pinthudaruka. Practical taskukal nalkunnathu nallathaanu. Ningalude doubtukal comment cheyyumo?')

duo('hrt017', 'first_employee', 'B', 'cafe', '3 കാര്യം: ആദ്യമായി സ്റ്റാഫിനെ\nഎടുക്കുമ്പോൾ!', [('A', 'wide', 'റോഷാ, ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ പ്രധാനമായും എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യത്തേത്, ജോലി, സമയം, ചുമതലകൾ എന്നിവ വ്യക്തമായി എഴുതി തയ്യാറാക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'റഫറൻസുകൾ ചോദിക്കുക, ബാക്ക്ഗ്രൗണ്ട് ചെക്കിന് അവരുടെ എഴുതിയ അനുമതി വാങ്ങുക.'), ('V', 'V', 'മൂന്നാമതായി, പുതിയ ലേബർ കോഡ് പ്രകാരം അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമായും നൽകുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും ഞാൻ കൃത്യമായി ചെയ്യാം!')],
 'കൃത്യമായ ആസൂത്രണം\nബിസിനസ്സ് വളർത്തും!', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ആദ്യത്തെ ജീവനക്കാരനെ നിയമിക്കുമ്പോൾ തൊഴിൽ നിയമങ്ങളും ലിഖിത കരാറുകളും പാലിക്കേണ്ടതുണ്ട്. അപ്പോയിന്റ്മെന്റ് ലെറ്ററും പശ്ചാത്തല പരിശോധനയും കൃത്യമാക്കുക. നിങ്ങളുടെ ബിസിനസ്സിൽ ആദ്യത്തെ സ്റ്റാഫിനെ എടുത്ത അനുഭവം എങ്ങനെയായിരുന്നു?',
 cap_en='When hiring your first employee, adhere to labour laws and written agreements. Ensure appointment letters and background checks are done properly. How was your experience hiring your first employee?',
 cap_mg='Aadhyathe employee ne niyamikfumbol thozhil niyamangalum written agreementukalum paalikkuka. Appointment letterum background checkum urappaakkuka. Ningalude anubhavam enthaayirunnu?')

