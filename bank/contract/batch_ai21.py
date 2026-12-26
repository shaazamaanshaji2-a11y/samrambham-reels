# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd053', 'client_deal', 'B', 'office', 'കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, സാധുവായ കരാർ ഉണ്ടെങ്കിൽ നിയമപരമായി നീങ്ങാം.'), ('A', 'A', 'ഡീൽ ഉറപ്പിക്കാൻ എഴുതി തയ്യാറാക്കിയ കരാർ വേണോ?'), ('V', 'wide', 'അതെ, ജോലി സമയവും തുകയും കൃത്യമായി എഴുതണം.'), ('V', 'V', 'കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം സ്റ്റാമ്പ് ചെയ്യേണ്ടതാണ്.'), ('A', 'wide', 'ഇനി മുതൽ കൃത്യമായി കരാർ ഉണ്ടാക്കാം.')],
 'കൃത്യമായ കരാർ ഉണ്ടാക്കൂ\nപരാതികൾ ഒഴിവാക്കൂ', topics.CTAS['contract'][0], theme='faq',
 cap_ml='കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും? ബിസിനസ് കരാറുകളുടെ പ്രാധാന്യം എന്താണെന്ന് നോക്കൂ. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to do if a customer does not pay? Learn the importance of business contracts. Send this information to your business friend.',
 cap_mg='Customer paisa tharunnillengil enthu cheyyum? Business kararangalude pradhanyam nokku. ee vivaram ningalude business kuttukaranu ayachu kodukku.')

duo('ctd054', 'vendor_deal', 'A', 'shop', 'വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി\nകണക്കാക്കുമോ?', [('A', 'wide', 'സുരേഷേ, വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി കണക്കാക്കുമോ?'), ('V', 'V', 'ബിനൂ, ചാറ്റുകൾ തെളിവ് തരും, എന്നാൽ ഒപ്പിട്ട കരാറാണ് മികച്ചത്.'), ('A', 'A', 'മെസ്സേജുകൾ മാത്രം മതിയോ ബിസിനസ് ഡീലിന്?'), ('V', 'wide', 'അല്ല, ഇൻവെസ്റ്റേഴ്സ് ഒപ്പിട്ട കരാറുകൾ പരിശോധിക്കും.'), ('V', 'V', 'വിലയും ഡെലിവറി സമയവും വ്യക്തമായി എഴുതണം.'), ('A', 'wide', 'ഇനി മെസ്സേജുകൾ മാത്രം പോരല്ലോ.')],
 'ചാറ്റുകൾ മാത്രം പോരാ\nകരാർ ഒപ്പിടുക', topics.CTAS['contract'][1], theme='new',
 cap_ml='വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി കണക്കാക്കുമോ? ബിസിനസ് ഡീലുകളിൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Will WhatsApp chat be considered a contract? Things to note in business deals. Send this information to your business friend.',
 cap_mg='WhatsApp chat kararayi kanakkumo? Business dealukalil shraddhikkenda karyangal. ee vivaram ningalude business kuttukaranu ayachu kodukku.')

duo('ctt055', 'staff_contract', 'A', 'teashop', '3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത്', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'അനൂ, ഒന്ന്: സാധനങ്ങളുടെ അളവും ഗുണനിലവാരവും.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്: തുകയും പണം നൽകേണ്ട തീയതിയും.'), ('V', 'V', 'മൂന്ന്: തർക്കങ്ങൾ പരിഹരിക്കേണ്ട വിധം.'), ('A', 'wide', 'ഇത് കരാർ ഉണ്ടാക്കാൻ സഹായിക്കും.')],
 'വെണ്ടർ കരാർ തയ്യാറാക്കുമ്പോൾ\nഈ മൂന്ന് കാര്യം ശ്രദ്ധിക്കൂ', topics.CTAS['contract'][0], theme='tip',
 cap_ml='3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത് എന്തൊക്കെയാണ്? കേരളത്തിലെ ബിസിനസ് ഉടമകൾ അറിഞ്ഞിരിക്കേണ്ടത്. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 things needed in a vendor contract. What business owners in Kerala should know. Send this information to your business friend.',
 cap_mg='3 karyam: Vendor kararil vendathu enthokkeyanu? Keralathile business udamakal arinjirikkendathu. ee vivaram ningalude business kuttukaranu ayachu kodukku.')

