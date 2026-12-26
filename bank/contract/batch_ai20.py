# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd050', 'unpaid_dues', 'B', 'office', 'സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റ്\nകോടതിയിൽ സ്വീകാര്യമാണോ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റ് കോടതിയിൽ സ്വീകാര്യമാണോ?'), ('V', 'V', 'നേഹേ, ഇല്ല, കേരള സ്റ്റാമ്പ് ആക്ട് അനുസരിച്ച് ഇത് തടയാം.'), ('A', 'A', 'പിന്നെ ഇത് ശരിയാക്കാൻ എന്താണ് വഴി?'), ('V', 'wide', 'കുറവ് വന്ന ഡ്യൂട്ടിയും പിഴയും ഒടുക്കണം.'), ('V', 'V', 'അതിന് ശേഷം മാത്രമേ ഇത് തെളിവായി സ്വീകരിക്കൂ.'), ('A', 'wide', 'ശരി, ഞാൻ ഇനി മുതൽ ഇത് ശ്രദ്ധിക്കാം.')],
 'സ്റ്റാമ്പ് പ്രധാനം\nനിയമപ്രകാരം ചെയ്യുക', topics.CTAS['contract'][0], theme='faq',
 cap_ml='കേരളത്തിൽ സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റുകളുടെ നിയമസാധുത എന്താണെന്ന് നോക്കാം. ബിസിനസ് കരാറുകൾ ചെയ്യുമ്പോൾ ഈ നിയമങ്ങൾ അറിഞ്ഞിരിക്കുക. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Understand the legal validity of unstamped agreements in Kerala. Keep these business contract rules in mind. Send this to your friends.',
 cap_mg='Keralathil stamp illatha agreementsnte niyamasadhuha enthanu nokkam. Business kararangal cheymbol ee niyamangal arinjirikuka. Ith aniyutharku ayachu kodukku.')

duo('ctt051', 'vendor_deal', 'B', 'shop', '3 കാര്യം: വെണ്ടർ കരാറിൽ\nനിർബന്ധമായുള്ളത്', [('A', 'wide', 'സുരേഷേ, 3 കാര്യം: വെണ്ടർ കരാറിൽ നിർബന്ധമായുള്ളത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'ബിനൂ, സാധനങ്ങളുടെ അളവ്, വില, തീയതി എന്നിവ വ്യക്തമാക്കണം.'), ('A', 'A', 'മറ്റെന്തെങ്കിലും പ്രധാനപ്പെട്ട കാര്യം ഉണ്ടോ?'), ('V', 'wide', 'തർക്കങ്ങൾ ഉണ്ടായാൽ എങ്ങനെ പരിഹരിക്കണം എന്ന് വെക്കണം.'), ('V', 'V', 'ഇത് പിന്നീട് വരുന്ന വലിയ കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'ഇനി മുതൽ ഇത് കരാറിൽ ചേർക്കാം.')],
 'വെണ്ടർ കരാർ\nകൃത്യമായി തയ്യാറാക്കുക', topics.CTAS['contract'][1], theme='tip',
 cap_ml='വെണ്ടർ കരാറുകളിൽ നിർബന്ധമായും ഉണ്ടാവേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? ബിസിനസ് ചെയ്യുന്ന പുതിയ ഷോപ്പ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know what is mandatory in vendor agreements? Send this to a friend starting a new shop.',
 cap_mg='Vendor kararangalil nirbandhamayum undavenda pradhana karyangal enthennanu ariamo? Business cheyyunna puthiya shop thudangunna kuttukaranu ayachu kodukku.')

duo('ctd052', 'client_deal', 'A', 'teashop', 'വാട്സ്ആപ്പ് സന്ദേശങ്ങൾ മാത്രം വെച്ച്\nഡീൽ ഉറപ്പിക്കാമോ?', [('A', 'wide', 'വിഷ്ണൂ, വാട്സ്ആപ്പ് സന്ദേശങ്ങൾ മാത്രം വെച്ച് ഡീൽ ഉറപ്പിക്കാമോ?'), ('V', 'V', 'അനൂ, ഇവ സഹായകരമാകും എന്നാൽ പൂർണ്ണമല്ല.'), ('A', 'A', 'പിന്നെ ഒപ്പിട്ട കരാർ തന്നെ വേണമോ?'), ('V', 'wide', 'അതെ, ഒപ്പിട്ട രേഖയാണ് എപ്പോഴും ഏറ്റവും ഉറപ്പുള്ളത്.'), ('V', 'V', 'ഇൻവെസ്റ്റർമാർ പരിശോധന സമയത്ത് ഇത് നോക്കാറുണ്ട്.'), ('A', 'wide', 'മനസ്സിലായി, ഇനി മുതൽ രേഖകൾ സൂക്ഷിക്കാം.')],
 'രേഖകൾ സൂക്ഷിക്കുക\nസുരക്ഷിതമായി ബിസിനസ് ചെയ്യുക', topics.CTAS['contract'][0], theme='new',
 cap_ml='വാട്സ്ആപ്പ് ചാറ്റുകൾ ബിസിനസ് കരാറിന് എത്രത്തോളം ഉപയോഗപ്രദമാണെന്ന് നോക്കൂ. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Look at how useful WhatsApp chats are for business contracts. Send this info to your business friends.',
 cap_mg='Whatsapp chats business kararanu ethraThol upayopradamanu nokku. Ee vivaram ningalude business cheyyunna koottukarkku ayachu kodukku.')

