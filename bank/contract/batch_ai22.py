# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd056', 'client_deal', 'A', 'office', 'കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, രേഖാമൂലമുള്ള കരാർ ഉണ്ടെങ്കിൽ കാര്യങ്ങൾ എളുപ്പമാണ്.'), ('A', 'A', 'പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം സ്റ്റാമ്പ് ചെയ്ത കരാർ വേണം.'), ('V', 'V', 'ഇത് തർക്കങ്ങൾ പരിഹരിക്കാൻ കോടതിയിൽ തെളിവായി ഉപയോഗിക്കാം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ കരാർ തയ്യാറാക്കാം.')],
 'കരാർ ഉണ്ടെങ്കിൽ\nപണം സുരക്ഷിതം', topics.CTAS['contract'][0], theme='faq',
 cap_ml='കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ കരാർ എങ്ങനെ സഹായിക്കുമെന്ന് നോക്കാം. ഇത് നിങ്ങളുടെ ബിസിനസ് സുരക്ഷിതമാക്കാൻ സഹായിക്കും.',
 cap_en='Learn how proper agreements protect your business payments and customer deals.',
 cap_mg='Custumarku paisa tharunnillengil agremet enthu cheyyum. Business safe aakkan ithu share cheyyu.')

duo('ctd057', 'vendor_deal', 'A', 'shop', 'വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി\nകണക്കാക്കുമോ?', [('A', 'wide', 'സുരേഷേ, വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി കണക്കാക്കുമോ?'), ('V', 'V', 'ബിനൂ, ചാറ്റുകൾ ഡീൽ തെളിയിക്കാൻ സഹായിക്കും.'), ('A', 'A', 'എന്നാൽ ഇത് പര്യാപ്തമാണോ?'), ('V', 'wide', 'ഒപ്പിട്ട രേഖാമൂലമുള്ള കരാറാണ് കൂടുതൽ ശക്തമായ തെളിവ്.'), ('V', 'V', 'ഇൻവെസ്റ്റർമാർ ഡ്യൂ ഡിലീജൻസ് സമയത്ത് ഇത് പരിശോധിക്കാറുണ്ട്.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ കൃത്യമായ കരാർ വെക്കാം.')],
 'ഒപ്പിട്ട കരാറാണ്\nഏറ്റവും ശക്തമായ തെളിവ്', topics.CTAS['contract'][1], theme='new',
 cap_ml='വാട്സ്ആപ്പ് ചാറ്റുകൾ ബിസിനസ് ഡീലുകൾക്ക് എത്രത്തോളം സുരക്ഷിതമാണെന്ന് അറിയാമോ? ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Understand the legal validity of WhatsApp chats versus signed business contracts.',
 cap_mg='WhatsApp chat business dealinu ethramandram valid aanu ennu nokku. Business cheyyunna kuttukarkku send cheyyu.')

duo('ctt058', 'staff_contract', 'B', 'teashop', '3 കാര്യം: വെണ്ടർ കരാറിൽ നിർബന്ധമായത്', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: വെണ്ടർ കരാറിൽ നിർബന്ധമായത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'അനൂ, കക്ഷികളുടെ വിവരങ്ങളും ജോലിയുടെ വ്യാപ്തിയും വ്യക്തമായിരിക്കണം.'), ('A', 'A', 'മറ്റുള്ളവ എന്തൊക്കെയാണ്?'), ('V', 'wide', 'വില, പേയ്മെന്റ് രീതി, ഡെലിവറി സമയം എന്നിവ ചേർക്കണം.'), ('V', 'V', 'തർക്കങ്ങൾ പരിഹരിക്കുന്നതിനുള്ള വ്യവസ്ഥകളും ഉണ്ടായിരിക്കണം.'), ('A', 'wide', 'ഇവയെല്ലാം ഇനി മുതൽ കരാറിൽ ഉൾപ്പെടുത്താം.')],
 'വ്യക്തമായ കരാർ\nനല്ല ബന്ധങ്ങൾക്ക് അടിത്തറ', topics.CTAS['contract'][0], theme='tip',
 cap_ml='വെണ്ടർ കരാർ തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. പുതിയ ബിസിനസ്സുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three essential elements every business owner must include in vendor agreements.',
 cap_mg='Vendor agremetil nirbhandamayum undaavenda moonu karyangal. Shop thudanguna kuttukarkku send cheyyu.')

