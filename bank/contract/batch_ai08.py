# contract: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd015', 'client_deal', 'B', 'office', 'സ്റ്റാമ്പ് പേപ്പറില്ലാത്ത കരാറിന്\nനിയമസാധുത ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, പേപ്പറിൽ ഒപ്പിട്ടു വാങ്ങിയ എഗ്രിമെന്റിൽ സ്റ്റാമ്പ് പതിച്ചിട്ടില്ല, പ്രശ്നമാവുമോ?'), ('V', 'V', 'നേഹേ, നിയമപരമായി തെളിവായി സ്വീകരിക്കാൻ സ്റ്റാമ്പ് ഡ്യൂട്ടി അടയ്ക്കേണ്ടി വരും.'), ('A', 'A', 'അപ്പോൾ ഇത് വെച്ച് തെളിവ് നൽകാൻ പറ്റില്ലേ?'), ('V', 'wide', 'കുടിശ്ശികയുള്ള സ്റ്റാമ്പ് തുകയും പിഴയും അടച്ചാൽ മാത്രമേ തെളിവായി എടുക്കൂ.'), ('V', 'V', 'ഇപ്പോൾ ഓൺലൈനായി ഇ-സ്റ്റാമ്പിംഗ് ചെയ്യാനുള്ള സൗകര്യവും ലഭ്യമാണ്.'), ('A', 'wide', 'പുതിയ എഗ്രിമെന്റുകൾ ചെയ്യുമ്പോൾ ഇ-സ്റ്റാമ്പിംഗ് തന്നെ ഉപയോഗിക്കാം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['contract'][0], theme='faq',
 cap_ml='കേരളത്തിലെ ബിസിനസ് കരാറുകളിൽ സ്റ്റാമ്പ് ഡ്യൂട്ടി വളരെ പ്രധാനമാണ്. കൃത്യമായി സ്റ്റാമ്പ് ചെയ്യാത്ത കരാറുകൾ തർക്കങ്ങൾ വരുമ്പോൾ തെളിവായി സമർപ്പിക്കാൻ പ്രയാസമാണ്. ഈ വിവരം പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ?',
 cap_en='Stamp duty is crucial for business agreements in Kerala. Unstamped agreements require penalty payment before being accepted as evidence. Send this to a friend starting a business?',
 cap_mg='Keralathile business agreementukalil stamp duty valare pradhanamanu. Unstamped agreementukal tharkangal varumbol thelivayi samarpikkan prayasamanu. Ee vivaram puthiyathayi business thudangunna ningalude koottukaranu ayachu kodukkoo?')

duo('ctd016', 'vendor_deal', 'B', 'teashop', 'വാട്സ്ആപ്പ് സന്ദേശം മാത്രം വെച്ച് ഡീൽ\nഉറപ്പിക്കാമോ?', [('A', 'wide', 'വിഷ്ണൂ, വെണ്ടറുമായി വാട്സ്ആപ്പിൽ സംസാരിച്ച വിവരങ്ങൾ വെച്ച് മാത്രം സാധനം വാങ്ങാമോ?'), ('V', 'V', 'അനൂ, സന്ദേശങ്ങൾ തെളിവാക്കാമെങ്കിലും ഒപ്പിട്ട കരാറാണ് ഏറ്റവും ശക്തം.'), ('A', 'A', 'ചാറ്റ് മാത്രം പോരേ, കരാർ നിർബന്ധമാണോ?'), ('V', 'wide', 'സാധനങ്ങളുടെ ഗുണനിലവാരം, ഡെലിവറി സമയം, തർക്ക പരിഹാരം എന്നിവ വ്യക്തമാകണം.'), ('V', 'V', 'നിക്ഷേപകർ പോലും ബിസിനസ് പരിശോധിക്കുമ്പോൾ വ്യക്തമായ കരാറുകളാണ് നോക്കുക.'), ('A', 'wide', 'എന്നാൽ വെണ്ടർമാർക്ക് ഇനി വ്യക്തമായ കരാർ തന്നെ നൽകാം.')],
 'വ്യക്തമായ കരാർ\nസുരക്ഷിതമായ ബിസിനസ്', topics.CTAS['contract'][1], theme='crm',
 cap_ml='ബിസിനസ് ഡീലുകളിൽ വാട്സ്ആപ്പ് സന്ദേശങ്ങൾ സഹായിക്കുമെങ്കിലും എഴുതി ഒപ്പിട്ട കരാറാണ് കൂടുതൽ സുരക്ഷിതം. സപ്ലൈയും വ്യവസ്ഥകളും കൃത്യമായി രേഖപ്പെടുത്തുന്നത് ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കും. നിങ്ങളുടെ ബിസിനസ് പങ്കാളിക്ക് ഇത് ഷെയർ ചെയ്യുമല്ലോ?',
 cap_en='While WhatsApp messages help prove a deal, a written agreement is far stronger. Clear written terms prevent future disputes with vendors. Will you share this with your business partner?',
 cap_mg='Business dealukalil WhatsApp messages sahayikkumengilum ezhuthi oppitta contract-anu kooduthal surakshitham. Clear terms bhaviyile tharkangal ozhivakkum. Ningalude business partner-kk ithu share cheyyumallo?')

duo('ctt017', 'freelance_service', 'A', 'cafe', '3 കാര്യം: ക്ലയന്റ് എഗ്രിമെന്റിൽ\nനിർബന്ധമായുള്ളത്', [('A', 'wide', 'റോഷാ, ഫ്രീലാൻസ് പ്രോജക്ടുകൾക്ക് കരാർ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആൽവിനേ, ചെയ്യേണ്ട ജോലിയുടെ അളവും തീർക്കേണ്ട സമയവും കൃത്യമായി എഴുതണം.'), ('A', 'A', 'മറ്റെന്തൊക്കെ വിവരങ്ങളാണ് കരാറിൽ വേണ്ടത്?'), ('V', 'wide', 'ഉണ്ടാക്കുന്ന വർക്കിന്റെ ഉടമസ്ഥാവകാശം ആർക്കാണെന്ന് വ്യക്തമാക്കണം.'), ('V', 'V', 'കരാർ അവസാനിപ്പിക്കുന്ന രീതിയും തർക്കം വന്നാൽ പരിഹരിക്കുന്ന വഴിയും എഴുതണം.'), ('A', 'wide', 'അതെ, ഇനി കരാറിൽ ഇവയെല്ലാം ഉറപ്പാക്കാം.')],
 'വ്യക്തമായ കരാർ\nസമാധാനമുള്ള ജോലി', topics.CTAS['contract'][0], theme='tip',
 cap_ml='സർവീസ് എഗ്രിമെന്റുകളിൽ ജോലിയുടെ പരിധി, സമയപരിധി, ഉടമസ്ഥാവകാശം എന്നിവ വ്യക്തമാക്കേണ്ടതുണ്ട്. കൃത്യമായ വ്യവസ്ഥകൾ ഉണ്ടെങ്കിൽ ക്ലയന്റുമായുള്ള തർക്കങ്ങൾ ഒഴിവാക്കാം. കൂടുതൽ വിവരങ്ങൾക്ക് പോസ്റ്റ് വായിക്കൂ?',
 cap_en='Service agreements must cover scope of work, timelines, and ownership rights. Having clear terms avoids client disputes. Read the post to know more?',
 cap_mg='Service agreementukalil joliyude paridhi, samayaparidhi, ownership rights enniva vyakthamakkendathundu. Karthyamaya vyavasthakal undenkil client-umayulla tharkangal ozhivakkam. Kooduthal vivarangalpperi post vayikkoo?')

