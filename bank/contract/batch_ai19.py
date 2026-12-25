# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd047', 'unpaid_dues', 'B', 'office', 'കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, അതിന് വ്യക്തമായ ഒരു കരാർ ഉണ്ടായിരിക്കണം.'), ('A', 'A', 'വാട്സ്ആപ്പ് സന്ദേശങ്ങൾ മതിയോ?'), ('V', 'wide', 'മെസ്സേജുകൾ സഹായം ചെയ്യുമെങ്കിലും ഒപ്പിട്ട കരാറാണ് പ്രധാനം.'), ('V', 'V', 'പണം നൽകേണ്ട തിയതിയും ഡെലിവറിയും അതിൽ കൃത്യമായി കാണണം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ പുതിയ എഗ്രിമെന്റ് തയ്യാറാക്കാം.')],
 'കൃത്യമായ കരാർ തയ്യാറാക്കുക\nപണം ലഭിക്കാൻ സഹായിക്കും', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ബിസിനസ്സിൽ പണം തരാത്ത കസ്റ്റമർമാരെ നേരിടാൻ എന്ത് ചെയ്യണം? കേരളത്തിലെ സംരംഭകർക്കായി പ്രധാനപ്പെട്ട വിവരങ്ങൾ.',
 cap_en='How to handle customers who delay payments in Kerala businesses. Essential contract tips for owners.',
 cap_mg='Keralathile business ownerkalkulla tips. Customer paisa tharunnillenkil enthu cheyyum?')

duo('ctd048', 'client_deal', 'B', 'shop', 'വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി\nകണക്കാക്കുമോ?', [('A', 'wide', 'സുരേഷേ, വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി കണക്കാക്കുമോ?'), ('V', 'V', 'ബിനൂ, ചാറ്റുകൾ തെളിവായി എടുക്കാം, പക്ഷെ പൂർണ്ണ കരാറല്ല.'), ('A', 'A', 'പിന്നെ എന്താണ് വേണ്ടത്?'), ('V', 'wide', 'ഒപ്പിട്ട രേഖയാണ് നിയമപരമായി ഏറ്റവും ശക്തമായ തെളിവ്.'), ('V', 'V', 'ഇൻവെസ്റ്റർമാർ പരിശോധനയിൽ ഇത് പ്രത്യേകം നോക്കും.'), ('A', 'wide', 'ശരി, ഇനി മുതൽ എഴുതി തയ്യാറാക്കിയ കരാർ മാത്രം ഉപയോഗിക്കാം.')],
 'വാട്സ്ആപ്പ് ചാറ്റുകൾ മാത്രം പോരാ\nഒപ്പിട്ട കരാർ സൂക്ഷിക്കുക', topics.CTAS['contract'][0], theme='faq',
 cap_ml='വാട്സ്ആപ്പ് ചാറ്റുകൾ ബിസിനസ് കരാറായി കണക്കാക്കുമോ? അറിയേണ്ട കാര്യങ്ങൾ.',
 cap_en='Are WhatsApp chats considered valid business contracts? Important details for entrepreneurs.',
 cap_mg='WhatsApp chat business agreement aayi കണക്കാക്കുമോ? Ariyenda karyangal.')

duo('ctt049', 'vendor_deal', 'B', 'teashop', '3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത്', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: വെണ്ടർ കരാറിൽ വേണ്ടത്'), ('V', 'V', 'അനൂ, ഒന്നാമതായി കക്ഷികളുടെ വിവരങ്ങളും ജോലിയുടെ വ്യാപ്തിയും എഴുതുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'വിലയും പണം നൽകേണ്ട രീതിയും വ്യക്തമായി ചേർക്കണം.'), ('V', 'V', 'മൂന്നാമതായി തർക്കങ്ങൾ പരിഹരിക്കുന്ന വിധം കൂടി ഉൾപ്പെടുത്തുക.'), ('A', 'wide', 'ഇത് എൻ്റെ ബിസിനസ് പങ്കാളിക്ക് അയച്ചു കൊടുക്കാം.')],
 'വെണ്ടർ കരാർ തയ്യാറാക്കുമ്പോൾ\nഈ മൂന്ന് കാര്യം ശ്രദ്ധിക്കുക', topics.CTAS['contract'][1], theme='tip',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this video to your friend who is starting a new business in Kerala.',
 cap_mg='Puthiya business thudangunna nide suhruthinu ee video ayachu kodukku.')

