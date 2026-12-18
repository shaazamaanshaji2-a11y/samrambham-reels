# hire: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrt031', 'shop_staff', 'B', 'shop', '3 കാര്യം: കടയിലേക്ക്\nസ്റ്റാഫിനെ തിരഞ്ഞെടുക്കുമ്പോൾ!', [('A', 'wide', 'സുരേഷേ, കടയിലേക്ക് പുതിയ സ്റ്റാഫിനെ നിയമിക്കുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ബിനൂ, ആദ്യമായി അവരുടെ ഉത്തരവാദിത്തങ്ങളും സമയവും ജോലി ചെയ്യുന്ന സ്ഥലവും വ്യക്തമായി എഴുതി വെക്കണം.'), ('A', 'A', 'അഭിമുഖത്തിൽ എത്തരം കാര്യങ്ങളാണ് പ്രധാനമായി അറിയേണ്ടത്?'), ('V', 'wide', 'മുമ്പ് അവർ ചെയ്ത പ്രവൃത്തികളെക്കുറിച്ച് ചോദിക്കുക. ഒരു ചെറിയ പ്രായോഗിക ടാസ്ക് നൽകാം.'), ('V', 'V', 'ലേബർ കോഡ് പ്രകാരം എല്ലാ ജീവനക്കാർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമാണ്.'), ('A', 'wide', 'ശരിയാണ്, കൃത്യമായ നിബന്ധനകൾ നൽകി നിയമനം നടപ്പാക്കാം.')],
 'നിയമനങ്ങൾ കൃത്യ രേഖകളോടെ\nസുരക്ഷിതമായി നടത്തൂ', topics.CTAS['hire'][0], theme='tip',
 cap_ml='കേരളത്തിൽ ബിസിനസ്സ് തുടങ്ങുമ്പോൾ ജീവനക്കാരുടെ നിയമനങ്ങൾ നിയമപരമായി നടത്താം. കൃത്യമായ അപ്പോയിന്റ്മെന്റ് ലെറ്ററും തൊഴിൽ മാനദണ്ഡങ്ങളും പാലിക്കുന്നത് സ്ഥാപനത്തിന് സുരക്ഷിതത്വം നൽകുന്നു. കടയിലേക്ക് സ്റ്റാഫിനെ നിയമിക്കുന്നതിനെക്കുറിച്ച് സംശയമുണ്ടോ?',
 cap_en='Learn the essentials of hiring staff for your business in Kerala under current Labour Codes. Proper appointment letters and clear task details protect your business. Do you have questions about onboarding employees?',
 cap_mg='Keralathil business thudangumbol staffine edukkunnathine kurichu ariyaamo? Proper appointment letterum rulesum paalikkunnath safe aanu. Ningalkku hiring gurinchi doubts undo?')

duo('hrd032', 'fixed_term', 'B', 'teashop', 'ചെറിയ കടയിലെ സ്റ്റാഫിനും\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nവേണമെന്നുണ്ടോ?', [('A', 'wide', 'വിഷ്ണൂ, ചെറിയ കടയിൽ കുറച്ച് നാളത്തേക്ക് ആളുകളെ വെക്കുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കണോ?'), ('V', 'V', 'അനൂ, അതെ, ലേബർ കോഡ് പ്രകാരം ഏതൊരു ജീവനക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമാണ്.'), ('A', 'A', 'സ്ഥിരമല്ലാത്ത താൽക്കാലിക ജോലി ചെയ്യുന്നവർക്കും ഇത് ബാധകമാണോ?'), ('V', 'wide', 'ഫിക്സഡ് ടേം നിയമനം നടത്താം. എന്നാൽ അവർക്കും സമാന വേതനവും ആനുകൂല്യങ്ങളും നൽകണം.'), ('V', 'V', 'ഒരു വർഷം സേവനം പൂർത്തിയാക്കുന്ന ഫിക്സഡ് ടേം ജീവനക്കാർക്കും ഗ്രാറ്റുവിറ്റി ലഭിക്കാൻ അർഹതയുണ്ട്.'), ('A', 'wide', 'എന്നാൽ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ തയ്യാറാക്കി നൽകാം.')],
 'പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ വിവരങ്ങൾ അയച്ചു കൊടുക്കൂ', topics.CTAS['hire'][1], theme='faq',
 cap_ml='കേരളത്തിലെ കടകളിൽ സ്റ്റാഫിനെ വെക്കുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകുന്നത് ലേബർ കോഡ് പ്രകാരം നിർബന്ധമാണ്. താൽക്കാലിക ജോലിക്കാർക്കും സമാന ആനുകൂല്യങ്ങൾ നൽകേണ്ടതുണ്ട്. പുതിയ കട തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വിവരങ്ങൾ അയച്ചു കൊടുക്കൂ.',
 cap_en='Under Labour Codes in Kerala, providing an appointment letter is mandatory even for fixed-term staff. They are entitled to equal wages and benefits. Send this to a friend starting a new shop.',
 cap_mg='Kadakalil staffine edukkuvaan appointment letter nirbandham aanu. Fixed term employeeskum same benefits labhikkum. Puthiya kada thudangunna friendinu ithu ayachu kodukkoo.')

duo('hrd033', 'hiring_mistake', 'B', 'office', 'ബിസിനസ്സിൽ തെറ്റായ ആളെ\nഒഴിവാക്കാൻ എന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, ഇന്റർവ്യൂവിലൂടെ തെറ്റായ ആളെ തിരഞ്ഞെടുക്കാതിരിക്കാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'നേഹേ, അവർ എന്തൊക്കെ ചെയ്യും എന്നല്ല, മുമ്പ് എന്തൊക്കെ ചെയ്തു എന്നാണ് ഇന്റർവ്യൂവിൽ ചോദിക്കേണ്ടത്.'), ('A', 'A', 'അവരുടെ പ്രവർത്തി പരിചയം എങ്ങനെ ശരിയായി വിലയിരുത്താം?'), ('V', 'wide', 'സ്ഥാപനത്തിന് അനുയോജ്യമായ ചെറിയ ഒരു പ്രാക്ടിക്കൽ ടാസ്ക് ഇന്റർവ്യൂവിൽ നൽകാം.'), ('V', 'V', 'പൂർവ്വ സ്ഥാപനങ്ങളിൽ നിന്ന് റെഫറൻസ് ചെക്ക് നടത്തുമ്പോൾ ഉദ്യോഗാർത്ഥിയുടെ രേഖാമൂലമുള്ള സമ്മതം വേണം.'), ('A', 'wide', 'ഇനി ഇന്റർവ്യൂ രീതി മാറ്റി ശരിയായ ആളുകളെ കണ്ടെത്താം.')],
 'ശരിയായ ചോദ്യങ്ങളിലൂടെ\nനല്ല ജീവനക്കാരെ കണ്ടെത്തൂ', topics.CTAS['hire'][0], theme='crm',
 cap_ml='കേരളത്തിൽ സ്ഥാപനം നടത്തുമ്പോൾ ശരിയായ ജീവനക്കാരെ നിയമിക്കാൻ പ്രായോഗികമായ അഭിമുഖ രീതികൾ ഉപയോഗിക്കാം. റെഫറൻസ് പരിശോധനയ്ക്ക് ഉദ്യോഗാർത്ഥിയുടെ രേഖാമൂലമുള്ള സമ്മതം അത്യാവശ്യമാണ്. നിങ്ങളുടെ സ്ഥാപനത്തിലെ നിയമനങ്ങളെക്കുറിച്ച് എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en='Avoid hiring mistakes in your Kerala business by focusing on past actions and practical tasks. Always get written consent before doing background checks. What hiring challenges are you facing?',
 cap_mg='Hiringil mistake varathirikkaan interviewil practical tasks nalkaam. Background checkinu consent vaanganam. Ningalude businessil hiring doubts undo?')

