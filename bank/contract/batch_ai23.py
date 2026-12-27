# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd059', 'unpaid_dues', 'B', 'office', 'കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, സാധാരണ മെസ്സേജുകൾ തെളിവായി ഉപയോഗിക്കാം.'), ('A', 'A', 'അത് കോടതിയിൽ മതിയാകുമോ?'), ('V', 'wide', 'എങ്കിലും ഒപ്പിട്ട രേഖയാണ് ഏറ്റവും ശക്തമായ തെളിവ്.'), ('V', 'V', 'നിക്ഷേപകരും ഇത് പരിശോധിക്കാറുണ്ട്.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ കരാർ ഉറപ്പാക്കാം.')],
 'കരാർ ഇല്ലാതെ\nഡീൽ ചെയ്യരുത്', topics.CTAS['contract'][0], theme='crm',
 cap_ml='കസ്റ്റമർ പൈസ തരാത്ത സാഹചര്യത്തിൽ എന്ത് ചെയ്യണം എന്ന് നോക്കാം. മെസ്സേജുകൾ സഹായകരമാണ് എങ്കിലും എഴുതി തയ്യാറാക്കിയ കരാറാണ് ഏറ്റവും പ്രധാനം. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയച്ചു നൽകൂ.',
 cap_en='Learn how to handle payment delays safely. Written agreements matter more than messages. Send this to a business friend.',
 cap_mg='Customer paisa tharunnillenkil enthu cheyyum? Written agreement aanu mukhyam. Send this to a business friend.')

duo('ctt060', 'vendor_deal', 'A', 'shop', '3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത്', [('A', 'wide', 'സുരേഷേ, 3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത്'), ('V', 'V', 'ബിനൂ, വിലയും സമയവും വ്യക്തമായി എഴുതണം.'), ('A', 'A', 'മറ്റെന്തൊക്കെയാണ് പ്രധാനപ്പെട്ടത്?'), ('V', 'wide', 'ജോലിയുടെ പരിധിയും തർക്ക പരിഹാരവും ഉൾപ്പെടുത്തുക.'), ('V', 'V', 'കേരള സ്റ്റാമ്പ് ആക്ട് അനുസരിച്ച് സ്റ്റാമ്പ് ചെയ്യണം.'), ('A', 'wide', 'ഇനി ശ്രദ്ധയോടെ കരാർ ഉണ്ടാക്കാം.')],
 'വെണ്ടർ കരാർ\nശ്രദ്ധിച്ച് തയ്യാറാക്കൂ', topics.CTAS['contract'][1], theme='tip',
 cap_ml='വെണ്ടർ കരാറിൽ നിർബന്ധമായും ഉൾപ്പെടുത്തേണ്ട പ്രധാന കാര്യങ്ങൾ. നിയമപരമായ ബാധ്യതകൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയച്ചു നൽകൂ.',
 cap_en='Important points to include in a vendor agreement. Follow proper stamping rules. Send this to a business friend.',
 cap_mg='Vendor contractil vendatha 3 karyangal. Send this to a business friend.')

duo('ctd061', 'client_deal', 'B', 'cafe', 'സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റ്\nസാധുവാണോ?', [('A', 'wide', 'റോഷാ, സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റ് സാധുവാണോ?'), ('V', 'V', 'ആൽവിനേ, കേരളത്തിൽ സ്റ്റാമ്പ് ഇല്ലാത്ത കരാറുകൾക്ക് തടസ്സങ്ങൾ ഉണ്ടായേക്കാം.'), ('A', 'A', 'അത് കോടതിയിൽ സ്വീകരിക്കുമോ?'), ('V', 'wide', 'പിഴയും തുകയും അടച്ചാൽ മാത്രമേ തെളിവായി സ്വീകരിക്കൂ.'), ('V', 'V', 'ഇ-സ്റ്റാമ്പിംഗ് സംവിധാനവും ഇപ്പോൾ ലഭ്യമാണ്.'), ('A', 'wide', 'ഞാൻ ഇനി കൃത്യമായി സ്റ്റാമ്പ് ചെയ്യാം.')],
 'ശരിയായ സ്റ്റാമ്പിംഗ്\nവളരെ അത്യാവശ്യമാണ്', topics.CTAS['contract'][0], theme='faq',
 cap_ml='സ്റ്റാമ്പ് ഇല്ലാത്ത കരാറുകളുടെ നിയമപരമായ സ്ഥിതി എന്താണ്? ഈ നിയമങ്ങൾ അറിഞ്ഞിരിക്കുക. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയച്ചു നൽകൂ.',
 cap_en='Are unstamped agreements valid in court? Learn the rules of the Stamp Act. Send this to a business friend.',
 cap_mg='Stamp illatha agreement sadhuvano? Send this to a business friend.')

