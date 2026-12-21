# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd044', 'client_deal', 'A', 'office', 'കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, സാധാരണയായി കരാറിലെ വ്യവസ്ഥകൾ നോക്കിയാണ് ഇത് പരിഹരിക്കുന്നത്.'), ('A', 'A', 'പണം തിരികെ കിട്ടാൻ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'തർക്കങ്ങൾ പരിഹരിക്കാൻ കരാറിൽ വ്യവസ്ഥകൾ വെക്കണം.'), ('V', 'V', 'ഇൻവെസ്റ്റർമാർ കരാറുകൾ കൃത്യമായി പരിശോധിക്കാറുണ്ട്.'), ('A', 'wide', 'ഇനി മുതൽ കൃത്യമായ കരാർ ഉണ്ടാക്കാം.')],
 'കരാർ ഉണ്ടാക്കൂ\nപണം സുരക്ഷിതമാക്കൂ', topics.CTAS['contract'][0], theme='faq',
 cap_ml='കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ ബിസിനസ് ഉടമകൾ എന്ത് ചെയ്യണം? കൃത്യമായ കരാർ ഉണ്ടാക്കുക.',
 cap_en='What should business owners do if a customer delays payment? Use a proper contract.',
 cap_mg='Customer paisa tharunnillengil business udamakal enthu cheyyanam? Sthiramayitulla contract vekkuka.')

duo('ctd045', 'vendor_deal', 'A', 'shop', 'വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി\nകണക്കാക്കുമോ?', [('A', 'wide', 'സുരേഷേ, വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി കണക്കാക്കുമോ?'), ('V', 'V', 'ബിനൂ, ചാറ്റുകൾ തെളിവാകാം, പക്ഷെ ഒപ്പിട്ട കരാറാണ് ഏറ്റവും പ്രധാനം.'), ('A', 'A', 'മെസ്സേജുകൾ മാത്രം പോരേ?'), ('V', 'wide', 'സ്റ്റാമ്പ് ചെയ്ത രേഖകൾ നിയമപരമായി കൂടുതൽ ശക്തമാണ്.'), ('V', 'V', 'കേരള സ്റ്റാമ്പ് ആക്ട് അനുസരിച്ച് സ്റ്റാമ്പിംഗ് അത്യാവശ്യമാണ്.'), ('A', 'wide', 'ശരി, ഇനി മുതൽ എഴുതി തയ്യാറാക്കാം.')],
 'വാട്സ്ആപ്പ് ചാറ്റുകൾ മാത്രം\nപോരാവില്ല സുഹൃത്തേ', topics.CTAS['contract'][1], theme='new',
 cap_ml='വാട്സ്ആപ്പ് ചാറ്റുകൾ ബിസിനസ് കരാറായി കണക്കാക്കുമോ? അറിയാൻ ഇത് കാണൂ.',
 cap_en='Are WhatsApp chats considered valid business contracts? Watch this to know.',
 cap_mg='WhatsApp chats business contract aayi kanakkakkumo? Ariyan ithu kaanuka.')

duo('ctt046', 'vendor_deal', 'B', 'teashop', '3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത്', [('A', 'wide', 'വിഷ്ണൂ, വെണ്ടർ കരാർ ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അനൂ, മൂന്ന് പ്രധാന കാര്യങ്ങളാണ് ഇതിൽ നോക്കേണ്ടത്.'), ('A', 'A', 'ആദ്യം എന്താണ്?'), ('V', 'wide', 'വിലയും പണം നൽകുന്നതിനുള്ള വ്യവസ്ഥകളും.'), ('V', 'V', 'രണ്ടാമത് ഗുണനിലവാരവും ഡെലിവറി സമയവും.'), ('A', 'A', 'മൂന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'തർക്കങ്ങൾ ഉണ്ടായാൽ പരിഹരിക്കുന്നതിനുള്ള മാർഗ്ഗങ്ങൾ.'), ('A', 'wide', 'ഇത് വളരെ ഉപകാരപ്രദമാണ്.')],
 'വെണ്ടർ കരാർ\nകൃത്യമായി തയ്യാറാക്കൂ', topics.CTAS['contract'][1], theme='tip',
 cap_ml='വെണ്ടർ കരാറിൽ നിർബന്ധമായും ഉണ്ടാവേണ്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='What are the three essential things needed in a vendor contract?',
 cap_mg='Vendor contractil nirdanthamayum undavenda moonu karyangal enthengane?')

