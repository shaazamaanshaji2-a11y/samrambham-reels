# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd038', 'unpaid_dues', 'B', 'office', 'കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, ഉറപ്പുള്ള കരാർ ഉണ്ടെങ്കിൽ നിയമപരമായി നീങ്ങാം.'), ('A', 'A', 'മെസ്സേജുകൾ മതിയോ?'), ('V', 'wide', 'ചാറ്റുകൾ തെളിവാണ്, എന്നാൽ ഒപ്പിട്ട കരാർ വളരെ ശക്തമാണ്.'), ('V', 'V', 'ഡെലിവറി തീയതിയും പെയ്മെന്റ് വ്യവസ്ഥകളും അതിൽ വ്യക്തമായിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഒരു കരാർ തയ്യാറാക്കാം.')],
 'കരാർ ഉണ്ടാക്കൂ,\nപണം സുരക്ഷിതമാക്കൂ.', topics.CTAS['contract'][0], theme='crm',
 cap_ml='കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ ബിസിനസ് കരാർ എങ്ങനെ സഹായിക്കുമെന്ന് അറിയാമോ? വിശദമായി കാണൂ.',
 cap_en='Know how business contracts help when customers delay payment in Kerala.',
 cap_mg='Customer paisa tharunnillenkil business contract engane sahayikkum ennu ariyu.')

duo('ctd039', 'client_deal', 'B', 'shop', 'വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി\nകണക്കാക്കുമോ?', [('A', 'wide', 'സുരേഷേ, വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി കണക്കാക്കുമോ?'), ('V', 'V', 'ബിനൂ, ചാറ്റുകൾ ഡീൽ തെളിയിക്കാൻ സഹായിക്കും.'), ('A', 'A', 'അതുകൊണ്ട് മാത്രം പോരേ?'), ('V', 'wide', 'ഒപ്പിട്ട രേഖയാണ് എപ്പോഴും കൂടുതൽ ശക്തം.'), ('V', 'V', 'വിലയും സേവനങ്ങളും കൃത്യമായി എഴുതി വെക്കണം.'), ('A', 'wide', 'ഇനി മുതൽ രേഖാമൂലം ചെയ്യാം.')],
 'വാട്സ്ആപ്പ് തെളിവാണ്,\nകരാറാണ് ഉറപ്പ്.', topics.CTAS['contract'][1], theme='faq',
 cap_ml='വാട്സ്ആപ്പ് ചാറ്റുകൾ ബിസിനസ് കരാറായി കണക്കാക്കുമോ? അറിയാൻ ഈ വീഡിയോ കാണൂ.',
 cap_en='Are WhatsApp chats considered valid business contracts in Kerala?',
 cap_mg='WhatsApp chats business contract aayi kanakkakkumo? Ariyan ee video kanu.')

duo('ctt040', 'vendor_deal', 'A', 'teashop', '3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത്', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത്'), ('V', 'V', 'അനൂ, സാധനങ്ങളുടെ വിവരങ്ങളും ഗുണനിലവാരവും വ്യക്തമാക്കണം.'), ('A', 'A', 'വേറെ എന്തൊക്കെ വേണം?'), ('V', 'wide', 'വിലയും പെയ്മെന്റ് കാലാവടിയും കൃത്യമായി എഴുതുക.'), ('V', 'V', 'കൃത്യസമയത്ത് എത്തിച്ചില്ലെങ്കിൽ ഉള്ള നിയമങ്ങളും ചേർക്കണം.'), ('A', 'wide', 'ഇത് വെണ്ടറുമായി സംസാരിക്കുമ്പോൾ ശ്രദ്ധിക്കാം.')],
 'വെണ്ടർ കരാർ,\nബിസിനസ് സുരക്ഷിതം.', topics.CTAS['contract'][0], theme='tip',
 cap_ml='വെണ്ടർ കരാർ തയ്യാറാക്കുമ്പോൾ നിർബന്ധമായും അറിഞ്ഞിരിക്കേണ്ട 3 കാര്യങ്ങൾ.',
 cap_en='3 essential things to include in a vendor contract for Kerala businesses.',
 cap_mg='Vendor contract thayarakkumbol nirmandamayi arinjirikkenda 3 karyangal.')

