# contract: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd025', 'client_deal', 'A', 'teashop', 'വാട്സ്ആപ്പ് സന്ദേശങ്ങൾ മാത്രം വെച്ച്\nബിസിനസ് തർക്കങ്ങൾ പരിഹരിക്കാമോ?', [('A', 'wide', 'വിഷ്ണൂ, വാട്സ്ആപ്പ് ചാറ്റ് മാത്രം പോരേ, കരാർ പേപ്പർ നിർബന്ധമാണോ?'), ('V', 'V', 'അനൂ, സന്ദേശങ്ങൾ തെളിവായി സഹായിക്കുമെങ്കിലും ഒപ്പിട്ട എഗ്രിമെന്റാണ് കൂടുതൽ ശക്തം.'), ('A', 'A', 'തർക്കം വന്നാൽ ചാറ്റ് കാണിച്ചാൽ പോരേ?'), ('V', 'wide', 'വ്യക്തമായ വ്യവസ്ഥകൾ ഒപ്പിട്ട കരാറിലാണെങ്കിൽ കോടതിയിൽ കാര്യങ്ങൾ എളുപ്പമാകും.'), ('V', 'V', 'ഇൻവെസ്റ്റർമാർ വരുമ്പോഴും നിങ്ങളുടെ പ്രധാന കരാറുകളാണ് പരിശോധിക്കുക.'), ('A', 'wide', 'എന്നാൽ വലിയ ഡീലുകൾക്ക് ഇനി ചാറ്റ് മാത്രം പോരാ, എഗ്രിമെന്റ് വെക്കാം.')],
 'ചാറ്റുകൾ മാത്രം പോരാ\nവ്യക്തമായ കരാറുകൾ വേണം', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ബിസിനസ് ഡീലുകൾ ഉറപ്പിക്കാൻ വാട്സ്ആപ്പ് ചാറ്റ് മാത്രം പോരാ. കൃത്യമായി ഒപ്പിട്ട കരാറുകൾ ബിസിനസിന് വലിയ സുരക്ഷ നൽകും. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='WhatsApp chats alone are not enough for major business deals. Signed contracts provide clear legal proof and business security. Send this to a friend starting a shop.',
 cap_mg='Business deals urappikkaan WhatsApp chat maathram pora. Oppitta karaarukal undenkil maathrame legal safety labhikkoo. Pudhiya kada thudangunna suhruthin ith ayachu kodukku.')

duo('ctt026', 'vendor_deal', 'B', 'shop', '3 കാര്യം: വെണ്ടർ കരാറുകളിൽ\nശ്രദ്ധിക്കേണ്ട വിവരങ്ങൾ ഏതെല്ലാം?', [('A', 'wide', 'സുരേഷേ, വെണ്ടർമാർക്കായി തയ്യാറാക്കുന്ന കരാറിൽ എന്തൊക്കെയാണ് പ്രധാനമായും വേണ്ടത്?'), ('V', 'V', 'ബിനൂ, വർക്കിന്റെ പരിധി, സാധനങ്ങളുടെ വിവരങ്ങൾ, തുക നൽകേണ്ട രീതി എന്നിവ വേണം.'), ('A', 'A', 'സമയപരിധിയും കരാർ അവസാനിപ്പിക്കുന്ന കാര്യവും എഴുതേണ്ടതുണ്ടോ?'), ('V', 'wide', 'ഉവ്വ്, സാധനം എത്തിക്കേണ്ട തീയതിയും ടെർമിനേഷൻ വ്യവസ്ഥകളും നിർബന്ധമാണ്.'), ('V', 'V', 'തർക്കങ്ങൾ ഉണ്ടായാൽ എങ്ങനെ പരിഹരിക്കും എന്നതും ഇതിൽ വ്യക്തമാക്കണം.'), ('A', 'wide', 'ഇനി വെണ്ടർ എഗ്രിമെന്റ് ഉണ്ടാക്കുമ്പോൾ ഈ കാര്യങ്ങൾ ഉറപ്പാക്കാം.')],
 'കൃത്യമായ വെണ്ടർ കരാറുകൾ\nസുരക്ഷിതമായ ബിസിനസ്സ്', topics.CTAS['contract'][1], theme='tip',
 cap_ml='സപ്ലയർമാരുമായും വെണ്ടർമാരുമായും കരാർ ഉണ്ടാക്കുമ്പോൾ ഡെലിവറി തീയതിയും പണമിടപാട് രീതിയും വ്യക്തമാക്കുക. ഇത് ബിസിനസ് തർക്കങ്ങൾ കുറയ്ക്കും. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ?',
 cap_en='When making vendor agreements, make sure to specify scope of work, payment terms, and delivery timelines. This prevents future disputes. Any questions on contracts?',
 cap_mg='Vendorsumaayi agreement undakkuimbol scope of work, payment terms, delivery date enniva krithyamaayi ezhuthanam. Ith tharkangal ozhivakkum. Ningalude doubt comment cheyyu?')

