# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd062', 'unpaid_dues', 'B', 'office', 'സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റ്\nസാധുവാണോ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റ് കോടതിയിൽ സാധുവാണോ?'), ('V', 'V', 'നേഹേ, കേരള സ്റ്റാമ്പ് ആക്ട് അനുസരിച്ച് ഡ്യൂട്ടി അടയ്ക്കണം.'), ('A', 'A', 'അതുകൊണ്ടു എന്ത് പ്രശ്നമാണ് വരുന്നത്?'), ('V', 'wide', 'പണം അടയ്ക്കാത്ത കരാറുകൾ തെളിവായി സ്വീകരിക്കില്ല.'), ('V', 'V', 'പിഴയും ഡ്യൂട്ടിയും ഒടുക്കിയാൽ മാത്രമേ ഉപയോഗിക്കാനാകൂ.'), ('A', 'wide', 'ഇത് മുൻകൂട്ടി നോക്കേണ്ടതാണല്ലേ?')],
 'സ്റ്റാമ്പ് ഇല്ലാതെ ഒപ്പിടരുത്\nപിഴ വരാൻ സാധ്യതയുണ്ട്', topics.CTAS['contract'][0], theme='faq',
 cap_ml='സ്റ്റാമ്പ് ഇല്ലാത്ത കരാറുകൾക്ക് നിയമപരമായ ബുദ്ധിമുട്ടുകൾ ഉണ്ടാകാം. കേരള സ്റ്റാമ്പ് ആക്ട് നിയമങ്ങൾ അറിഞ്ഞിരിക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Are unstamped agreements valid? Know the Kerala Stamp Act rules before signing. Share this with your business friends.',
 cap_mg='Stamp illatha agreements valid ano? Kerala Stamp Act rules ariyuka. Share this with your business friends.')

duo('ctd063', 'vendor_deal', 'B', 'shop', 'വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി\nകണക്കാക്കുമോ?', [('A', 'wide', 'സുരേഷേ, വാട്സ്ആപ്പ് ചാറ്റ് മാത്രം വെച്ച് ഡീൽ ഉറപ്പിക്കാമോ?'), ('V', 'V', 'ബിനൂ, ചാറ്റുകൾ തെളിവായി സഹായിക്കും പക്ഷെ പോരാ.'), ('A', 'A', 'പിന്നെ എന്താണ് കൂടുതൽ നല്ലത്?'), ('V', 'wide', 'ഒപ്പിട്ട എഴുത്തുപൂര്വമായ കരാർ വേണം.'), ('V', 'V', 'ഇൻവെസ്റ്റേഴ്സ് പരിശോധിക്കുമ്പോൾ ഇത് നോക്കും.'), ('A', 'wide', 'ഇനി മുതൽ കൃത്യമായ കരാർ വെക്കാം.')],
 'ചാറ്റുകൾ മാത്രമായി പോരാ\nഎഴുതിയ കരാർ വേണം', topics.CTAS['contract'][0], theme='crm',
 cap_ml='വാട്സ്ആപ്പ് സന്ദേശങ്ങൾ മാത്രം വെച്ച് ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകാൻ ബുദ്ധിമുട്ടാണ്. രേഖാമൂലമുള്ള കരാർ എത്രത്തോളം പ്രധാനമാണെന്ന് നോക്കൂ. ഈ വിവരം ഒരു സംരംഭകന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can WhatsApp chats replace business contracts? Understand why written agreements matter. Send this to a business owner.',
 cap_mg='WhatsApp chats contract ayi കണക്കാക്കുമോ? Written agreements enthu கொண்டு pradhanaamennu nokku. Send this to a business owner.')

duo('ctt064', 'client_deal', 'A', 'cafe', '3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത്', [('A', 'wide', 'റോഷാ, വെണ്ടർ കരാർ ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ആൽവിനേ, മൂന്ന് പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'വില, പേയ്മെന്റ് രീതി, സമയപരിധി എന്നിവ വ്യക്തമാക്കണം.'), ('V', 'V', 'ജോലിയുടെ ഉടമസ്ഥതയും ഉത്തരവാദിത്തവും എഴുതി വെക്കണം.'), ('A', 'wide', 'ഇത് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കുമല്ലോ.')],
 'വ്യക്തമായ കരാർ തയ്യാറാക്കുക\nതർക്കങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['contract'][1], theme='tip',
 cap_ml='വെണ്ടർ കരാറുകളിൽ നിർബന്ധമായും ഉണ്ടാവേണ്ട മൂന്ന് കാര്യങ്ങൾ. ബിസിനസ് സുരക്ഷിതമാക്കാൻ ഇത് സഹായിക്കും. പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three things every vendor contract needs. Protect your business with clear terms. Send this to your friend starting a shop.',
 cap_mg='3 karyangal vendor contractil vendathu. Business safe akkan ithu sahayikkum. Send this to your friend starting a shop.')

