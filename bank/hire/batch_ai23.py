# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd060', 'shop_staff', 'B', 'shop', 'കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ്\nലെറ്റർ വേണോ?', [('A', 'wide', 'സുരേഷേ, കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണോ?'), ('V', 'V', 'ബിനൂ, അതെ, പുതിയ ലേബർ കോഡ് അനുസരിച്ച് നിയമന ഉത്തരവ് നിർബന്ധമാണ്.'), ('A', 'A', 'പഴയ കടകളിൽ ജോലി ചെയ്യുന്നവർക്കും ഇത് നൽകണോ?'), ('V', 'wide', 'എല്ലാ ജീവനക്കാർക്കും ജോലിയിൽ പ്രവേശിക്കുമ്പോൾ ഇത് നൽകണം.'), ('V', 'V', 'ശമ്പളം, ജോലി സമയം, മറ്റ് ആനുകൂല്യങ്ങൾ എന്നിവ ഇതിൽ വ്യക്തമായിരിക്കണം.'), ('A', 'wide', 'ഇത് ഉടൻ തന്നെ എന്റെ സ്ഥാപനത്തിൽ നടപ്പാക്കണം.')],
 'ഓരോ സ്റ്റാഫിനും\nനിയമന ഉത്തരവ് ഉറപ്പാക്കൂ.', topics.CTAS['hire'][0], theme='faq',
 cap_ml='കേരളത്തിൽ കടകളിലും സ്ഥാപനങ്ങളിലും ജോലി ചെയ്യുന്ന എല്ലാ ജീവനക്കാർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകേണ്ടത് നിയമപരമായി നിർബന്ധമാണ്. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇത് കൃത്യമായി പാലിക്കുന്നുണ്ടോ? പുതിയ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ ശ്രദ്ധിക്കുന്ന കാര്യങ്ങൾ ഈ വീഡിയോ കണ്ടു മനസ്സിലാക്കൂ.',
 cap_en='In Kerala, providing an appointment letter to every shop or business employee is legally mandatory under labour guidelines. Does your business follow this correctly? Watch this video to understand key points when hiring new staff.',
 cap_mg='Kerala-yil kadakalilum stapanangalilum joli cheyyunna ella jeevankarukkum appointment letter nalkendathu niyamaparamaayi nirbandamanu. Ningalude business-il ithu krithyamaayi palikkunnundo? Puthiya staff-ine edukkumbol shraddikkunna karyangal ee video kandu manassilakoo.')

duo('hrd061', 'hiring_mistake', 'A', 'office', 'ഇന്റർവ്യൂവിൽ ചോദിക്കേണ്ട ചോദ്യങ്ങൾ\nഎന്തൊക്കെ?', [('A', 'wide', 'രാഹുലേ, ഇന്റർവ്യൂവിൽ ചോദിക്കേണ്ട ചോദ്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'നേഹേ, അവർ മുൻപ് ചെയ്ത ജോലികളെക്കുറിച്ച് വ്യക്തമായി ചോദിക്കണം.'), ('A', 'A', 'ഭാവിയിൽ ചെയ്യാൻ കഴിയുന്ന കാര്യങ്ങൾ ചോദിച്ചാൽ മതിയോ?'), ('V', 'wide', 'അതല്ല, അവർ മുൻപ് എന്തൊക്കെ ചെയ്തു എന്ന് ചോദിക്കുന്നതാണ് നല്ലത്.'), ('V', 'V', 'കൂടാതെ ചെറിയൊരു ജോലി സംബന്ധമായ ടാസ്ക് കൂടി നൽകി നോക്കാം.'), ('A', 'wide', 'തെറ്റായ ആളെ തിരഞ്ഞെടുക്കാതിരിക്കാൻ ഇത് സഹായിക്കുമല്ലേ.')],
 'മുൻകാല അനുഭവങ്ങൾ ചോദിക്കൂ,\nശരിയായ ആളെ കണ്ടെത്തൂ.', topics.CTAS['hire'][1], theme='new',
 cap_ml='ബിസിനസ്സിലേക്ക് പുതിയ ആളുകളെ തിരഞ്ഞെടുക്കുമ്പോൾ ഇന്റർവ്യൂവിൽ എന്ത് ചോദിക്കണം എന്ന് പലർക്കും സംശയമുണ്ട്. മുൻകാല അനുഭവങ്ങൾ ചോദിച്ചറിയുന്നതാണ് ഏറ്റവും നല്ല വഴി. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='When hiring new people for your business, many wonder what to ask during the interview. Asking about past experience is the best approach. Send this information to your business friends.',
 cap_mg='Business-ilekku puthiya aalukale thiranjedukkumbol interview-il enthu chodikkanam ennu palarkkum sanshyamundu. Munkala anubhavangal chodichariyunnathu ettavum nalla vazhi. Ee vivaram ningalude business koottukarkku ayachu kodukoo.')

duo('hrt062', 'first_employee', 'A', 'cafe', '3 കാര്യം: ആദ്യത്തെ സ്റ്റാഫിനെ\nഎടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'റോഷാ, ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആൽവിനേ, ജോലിയുടെ ഉത്തരവാദിത്തങ്ങളും സമയവും ആദ്യം തന്നെ വ്യക്തമാക്കണം.'), ('A', 'A', 'ശമ്പളത്തിന്റെ കാര്യത്തിൽ എന്തെങ്കിലും നിയമങ്ങൾ ഉണ്ടോ?'), ('V', 'wide', 'അലവൻസുകൾ മാറ്റി നിർത്തി വേണം ശമ്പള ഘടന നിശ്ചയിക്കാൻ.'), ('V', 'V', 'തുടക്കത്തിൽ തന്നെ കൃത്യമായ കരാറും പ്രൊബേഷനും വെക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഇനി മുതൽ ഞാൻ തീർച്ചയായും ശ്രദ്ധിക്കാം.')],
 'ആദ്യ സ്റ്റാഫ് നിയമനം\nശരിയായ രീതിയിൽ ചെയ്യൂ.', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ബിസിനസ്സിലേക്ക് ആദ്യമായി ഒരു ജീവനക്കാരനെ നിയമിക്കുമ്പോൾ ജോലി സമയം, ശമ്പളം, കരാർ എന്നിവയിൽ പ്രത്യേക ശ്രദ്ധ നൽകണം. ഈ വിവരം പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='When hiring your first employee for the business, pay special attention to working hours, salary, and contract terms. Send this information to your friend starting a new business.',
 cap_mg='Business-ilekku aadyamaayi oru jeevankaraneyum niyamikkumbol joli samayam, sambalam, karar ennivil prathyeka shraddha nalkanam. Ee vivaram puthiya business thudangunna ningalude suhruthinu ayachu kodukoo.')

