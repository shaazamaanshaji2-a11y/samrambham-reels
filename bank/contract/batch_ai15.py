# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd035', 'unpaid_dues', 'A', 'teashop', 'കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'വിഷ്ണൂ, കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'അനൂ, സാധനങ്ങളും തീയതിയും വ്യക്തമായ കരാർ ഉണ്ടെങ്കിൽ നിയമപരമായി നീങ്ങാം.'), ('A', 'A', 'വെറും വാക്ക് കൊടുത്ത ഡീൽ ആണെങ്കിലോ?'), ('V', 'wide', 'മെസ്സേജുകളും ബില്ലുകളും തെളിവായി ഉപയോഗിക്കാം.'), ('V', 'V', 'പക്ഷേ എഴുതി തയ്യാറാക്കിയ കരാറാണ് എപ്പോഴും കൂടുതൽ സുരക്ഷിതം.'), ('A', 'wide', 'ഇനി മുതൽ കൃത്യമായ കരാർ വെച്ച് മാത്രം ഡീൽ ചെയ്യാം.')],
 'കൃത്യമായ കരാർ\nപണം തടയും', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ബിസിനസ്സിൽ പണമിടപാടുകൾ സുരക്ഷിതമാക്കാൻ കൃത്യമായ കരാർ ഉണ്ടാക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം. ഇതുപോലെ ബിസിനസ് സംശയങ്ങൾ ഉള്ള കൂട്ടുകാർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how to secure your business payments with proper agreements. Send this to fellow business owners who need to see it.',
 cap_mg='ബിസിനസ്സിൽ പണമിടപാടുകൾ സുരക്ഷിതമാക്കാൻ കൃത്യമായ കരാർ ഉണ്ടാക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം. Send this to your friend starting a new shop.')

duo('ctd036', 'client_deal', 'B', 'office', 'വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി\nകണക്കാക്കുമോ?', [('A', 'wide', 'രാഹുലേ, വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി കണക്കാക്കുമോ?'), ('V', 'V', 'നേഹേ, ചാറ്റുകൾ തെളിവായി എടുക്കാം, പക്ഷെ കരാറിന് പകരം നിൽക്കില്ല.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'വിലയും ഡെലിവറി സമയവും കൃത്യമായി രേഖപ്പെടുത്തിയ ഒപ്പിട്ട പേപ്പർ വേണം.'), ('V', 'V', 'തർക്കം വന്നാൽ എഴുതിയ കരാറാണ് കോടതിയിൽ കൂടുതൽ ശക്തമാകുന്നത്.'), ('A', 'wide', 'മനസ്സിലായി, ഇനി ചാറ്റ് മാത്രം ആശ്രയിക്കില്ല.')],
 'ചാറ്റുകൾ മാത്രമെങ്കിൽ\nപ്രശ്നം ഉറപ്പ്', topics.CTAS['contract'][0], theme='faq',
 cap_ml='വാട്സ്ആപ്പ് സന്ദേശങ്ങൾ ബിസിനസ് കരാറിന് പകരമാകുമോ എന്ന് അറിയാമോ? ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഈ വീഡിയോ ഷെയർ ചെയ്തു കൊടുക്കൂ.',
 cap_en='Do you know if WhatsApp chats count as legal business agreements? Share this reel with your business friends.',
 cap_mg='വാട്സ്ആപ്പ് സന്ദേശങ്ങൾ ബിസിനസ് കരാറിന് പകരമാകുമോ എന്ന് അറിയാമോ? Send this to your brother in the Gulf who runs a business.')

duo('ctt037', 'vendor_deal', 'A', 'shop', '3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത്', [('A', 'wide', 'സുരേഷേ, 3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'ബിനൂ, സാധനങ്ങളുടെ ഗുണനിലവാരവും കൃത്യമായ വിലയും ആദ്യം എഴുതണം.'), ('A', 'A', 'പിന്നെ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ഡെലിവറി സമയപരിധിയും പണം കൊടുക്കുന്ന രീതിയും വ്യക്തമാക്കണം.'), ('V', 'V', 'കേടുപാടുകൾ ഉണ്ടായാൽ ആര് ഉത്തരവാദി എന്നതും കരാറിൽ ചേർക്കണം.'), ('A', 'wide', 'ഇത്രയും കാര്യങ്ങൾ ഇനി മുതൽ ശ്രദ്ധിക്കാം.')],
 'വെണ്ടർ കരാർ\nവളരെ പ്രധാനം', topics.CTAS['contract'][1], theme='tip',
 cap_ml='വെണ്ടറുമായി കരാർ ഉണ്ടാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ബിസിനസ് കൂട്ടുകാർക്ക് ഈ വിവരം അയച്ചു കൊടുക്കൂ.',
 cap_en='Key things to include in every vendor agreement for your business. Send this to a friend starting a shop.',
 cap_mg='വെണ്ടറുമായി കരാർ ഉണ്ടാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? Send this to your business partner.')

