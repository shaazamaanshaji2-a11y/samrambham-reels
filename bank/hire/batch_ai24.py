# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd063', 'first_employee', 'B', 'office', 'ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെയാണ്?', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, റോൾ കൃത്യമായി എഴുതി തയ്യാറാക്കണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് അതിൽ വേണ്ടത്?'), ('V', 'wide', 'ജോലികൾ, സമയം, സ്ഥലം, ശമ്പളം എന്നിവ വേണം.'), ('V', 'V', 'എല്ലാ ഉദ്യോഗാർത്ഥികളോടും ഒരേ ചോദ്യങ്ങൾ ചോദിക്കുക.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ തന്നെ നടപ്പിലാക്കാം.')],
 'കൃത്യമായ റോൾ നൽകുക\nതുടക്കത്തിൽ തന്നെ ശ്രദ്ധിക്കുക', topics.CTAS['hire'][0], theme='faq',
 cap_ml='കേരളത്തിൽ ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ റോൾ കൃത്യമായി എഴുതി തയ്യാറാക്കുക.',
 cap_en='When hiring your first employee in Kerala, prepare the role clearly.',
 cap_mg='Kerala-yil first staff-ine edukumpol role clear-ayi write cheyyuka.')

duo('hrd064', 'shop_staff', 'A', 'shop', 'കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ്\nലെറ്റർ വേണോ?', [('A', 'wide', 'സുരേഷേ, കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, ലേബർ കോഡ് അനുസരിച്ച് വേണം.'), ('A', 'A', 'എല്ലാ ജീവനക്കാർക്കും കൊടുക്കണോ?'), ('V', 'wide', 'അതെ, ജോലിയിൽ പ്രവേശിക്കുമ്പോൾ തന്നെ നൽകണം.'), ('V', 'V', 'ഒൺബോർഡിങ് എഴുതി തയ്യാറാക്കിയതായിരിക്കണം.'), ('A', 'wide', 'ഞാൻ നാളെ തന്നെ ലെറ്റർ നൽകാം.')],
 'അപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nനിർബന്ധം\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['hire'][1], theme='crm',
 cap_ml='കേരളത്തിലെ കടകളിൽ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമായി നൽകുക.',
 cap_en='Appointment letter is mandatory for shop staff in Kerala.',
 cap_mg='Kerala-yil shop staff-in appointment letter mandatorily kodukkuka.')

duo('hrt065', 'hiring_mistake', 'B', 'cafe', '3 കാര്യം: തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'റോഷാ, തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ എന്ത് ചെയ്യും?'), ('V', 'V', 'ആൽവിനേ, ചോദ്യങ്ങൾ ചോദിക്കുമ്പോൾ മുൻപ് ചെയ്തത് ചോദിക്കുക.'), ('A', 'A', 'അതായത് പുതിയ പ്ലാനുകൾ അല്ലേ?'), ('V', 'wide', 'അല്ല, അവർ യഥാർത്ഥത്തിൽ ചെയ്ത ജോലികൾ.'), ('V', 'V', 'ഒപ്പം മുൻ ജോലി സ്ഥലത്തെ റഫറൻസും പരിശോധിക്കുക.'), ('A', 'wide', 'ഈ വിവരം എന്റെ സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'മുൻകാല അനുഭവങ്ങൾ ചോദിക്കുക\nതെറ്റായ നിയമനങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ബിസിനസ്സിൽ തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ ഈ കാര്യം സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this to your friend to avoid wrong hires in business.',
 cap_mg='Business-il wrong hire avoid cheyyan ithu friend-inu send cheyyu.')

