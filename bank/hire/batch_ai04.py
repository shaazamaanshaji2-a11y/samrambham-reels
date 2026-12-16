# hire: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd009', 'hiring_mistake', 'B', 'office', 'ബിസിനസ്സിലേക്ക് തെറ്റായ ആളെ\nഎടുക്കാതിരിക്കാൻ എന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫിനെ എടുത്തിട്ട് രണ്ട് മാസം കൊണ്ട് പണി പാളി, എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, ഇന്റർവ്യൂവിൽ ചോദ്യങ്ങൾ ചോദിക്കുന്ന രീതി മാറ്റണം.'), ('A', 'A', 'അതെങ്ങനെ മാറ്റണം?'), ('V', 'wide', 'ചെയ്യും എന്ന് പറയുന്നതിനേക്കാൾ മുൻപ് ചെയ്ത കാര്യങ്ങൾ ചോദിക്കണം.'), ('V', 'V', 'കൂടെ ഒരു ചെറിയ ടാസ്കും ചെയ്യിച്ച് നോക്കുക.'), ('A', 'wide', 'എന്നാൽ ആളുടെ കഴിവ് നേരത്തെ അറിയാം അല്ലേ?')],
 'ഇന്റർവ്യൂവിൽ ടാസ്ക് നൽകൂ\nനല്ല ജീവനക്കാരെ കണ്ടെത്തൂ', topics.CTAS['hire'][1], theme='crm',
 cap_ml='കേരളത്തിൽ ബിസിനസ് ചെയ്യുന്നവർ ആളെ എടുക്കുമ്പോൾ ഇന്റർവ്യൂവിൽ മുൻപ് ചെയ്ത ജോലിയെക്കുറിച്ച് ചോദിക്കുക. ചെറിയൊരു ടാസ്ക് നൽകുന്നത് തെറ്റായ നിയമനങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. ഈ വിവരങ്ങൾ കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ. ഇതിനെക്കുറിച്ച് സംശയമുണ്ടോ?',
 cap_en='When hiring staff for your business in Kerala, ask about past experience rather than hypothetical situations. Practical tasks help evaluate candidate skills accurately. Comment INTERVIEW for details. Do you have hiring queries?',
 cap_mg='Business-il aale edukkumbol interview-il munpu cheytha karyangal chodikkuka. Cheriya task nalkunnathu nallathaanu. Kooduthal ariyaan comment cheyyoo. Samshayam undo?')

duo('hrt011', 'first_employee', 'B', 'office', '3 കാര്യങ്ങൾ: ആദ്യത്തെ സ്റ്റാഫിനെ\nഎടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, ആദ്യമായി ഒരു ആളെ ജോലിക്ക് എടുക്കുകയാണ്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, മൂന്ന് കാര്യങ്ങൾ പ്രധാനമായി ശ്രദ്ധിക്കണം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'ആദ്യം ചെയ്യേണ്ട ജോലിയും സമയവും കൃത്യമായി എഴുതി തയ്യാറാക്കുക.'), ('V', 'V', 'രണ്ടാമത് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകുക, മൂന്നാമത് റഫറൻസ് ചെക്ക് ചെയ്യുക.'), ('A', 'wide', 'ഇത് ചെയ്താൽ വലിയ ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാം അല്ലേ?')],
 'വ്യക്തമായ നിയമനം നടത്തൂ\nസ്ഥാപനം സുരക്ഷിതമാക്കൂ', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ബിസിനസ്സിൽ ആദ്യത്തെ സ്റ്റാഫിനെ നിയമിക്കുമ്പോൾ ജോലി സ്വഭാവം, അപ്പോയിന്റ്മെന്റ് ലെറ്റർ, റഫറൻസ് പരിശോധന എന്നിവ ഉറപ്പാക്കുക. കേരളത്തിൽ ബിസിനസ് വളർത്താൻ ലേബർ കോഡ് നിയമങ്ങൾ പാലിക്കാം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Key steps when hiring your first employee in Kerala include clear job role definition, issuing appointment letters, and checking references. Proper onboarding ensures smooth operations. Want to know more about hiring?',
 cap_mg='Aadhyathe staff-ine edukkumbol job role, appointment letter, reference check enniva urappaakkuka. Ithykkuriya kooduthal kaaryangal ariyo?')

