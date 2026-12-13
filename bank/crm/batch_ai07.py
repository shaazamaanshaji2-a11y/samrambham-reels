# crm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd036', 'sales_team', 'A', 'office', 'സെയിൽസ് റെക്കോർഡ്\nഎക്സലിൽ വെച്ചാൽ\nഎന്താണ് കുഴപ്പം?', [('A', 'wide', 'രാഹുലേ, സെയിൽസ് വിവരങ്ങൾ എല്ലാം കൃത്യമായി എക്സലിൽ ടൈപ്പ് ചെയ്യുന്നുണ്ടല്ലോ.'), ('V', 'V', 'നേഹേ, പക്ഷേ പഴയ എൻക്വയറികൾ ഫോളോ അപ്പ് ചെയ്യാൻ ഇത് സഹായിക്കുമോ?'), ('A', 'A', 'ഇല്ല, കസ്റ്റമർ ലിസ്റ്റ് സിസ്റ്റം ഉണ്ടെങ്കിൽ മാത്രമേ ഓരോരുത്തർക്കും അലർട്ടുകൾ വരൂ.'), ('V', 'wide', 'ഡാറ്റ സുരക്ഷിതമായി ഒരിടത്ത് തന്നെ ഇരിക്കാൻ ഇത് സഹായിക്കും.')],
 'മാറ്റങ്ങൾ വരുത്താൻ\nസിസ്റ്റം സഹായിക്കും', topics.CTAS['crm'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് വിവരങ്ങൾ എക്സലിൽ മാത്രം സൂക്ഷിക്കുന്നത് സുരക്ഷിതമാണോ? ഒരു കസ്റ്റമർ ലിസ്റ്റ് സിസ്റ്റം എങ്ങനെ സഹായിക്കുമെന്ന് നോക്കാം. നിങ്ങളുടെ ടീമിന് ഇത് ആവശ്യമുണ്ടോ?',
 cap_en='Is keeping business data in Excel safe? See how a customer list system helps your sales team. Does your team need this?',
 cap_mg='Ningalude business vivarangal Excel-il mathram sookshikkunnath surakshithamaano? Oru customer list system engane sahayikkumennu nokkaam. Ningalude team-inu ithu aavashyamundo?')

duo('crd037', 'education_agent', 'A', 'classroom', 'സ്റ്റാഫ് മാറുമ്പോൾ\nപഴയ കസ്റ്റമർ\nവിവരങ്ങൾ പോകുമോ?', [('A', 'wide', 'ആദർശേ, പഴയ സ്റ്റാഫ് പോയപ്പോൾ അവരുടെ കയ്യിലായിരുന്ന എൻക്വയറികൾ കിട്ടുന്നില്ല.'), ('V', 'V', 'നിമ്മീ, വ്യക്തിഗത ഫോണുകളിൽ വിവരങ്ങൾ വെക്കുന്നത് കൊണ്ടാണോ ഇങ്ങനെ?'), ('A', 'A', 'അതെ, ഒരു സെൻട്രൽ സിസ്റ്റം ഉണ്ടെങ്കിൽ ആര് വന്നാലും ഡാറ്റ അവിടെ കാണും.'), ('V', 'wide', 'ബിസിനസ് വിവരങ്ങൾ സ്ഥാപനത്തിന്റെ നിയന്ത്രണത്തിൽ തന്നെ ഇരിക്കണം.')],
 'ഡാറ്റ സ്ഥാപനത്തിന്റെ\nസ്വത്തായിരിക്കണം', topics.CTAS['crm'][0], theme='new',
 cap_ml='സ്റ്റാഫ് മാറുമ്പോൾ നിങ്ങളുടെ ബിസിനസ് വിവരങ്ങൾ നഷ്ടപ്പെടാറുണ്ടോ? ഒരു സെൻട്രൽ സിസ്റ്റം വഴി ഇത് എങ്ങനെ തടയാമെന്ന് നോക്കാം. നിങ്ങളുടെ ഡാറ്റ സുരക്ഷിതമാണോ?',
 cap_en='Is your business data lost when staff leave? Learn how a central system prevents this. Is your data secure?',
 cap_mg='Staff maarumpol ningalude business vivarangal nashtappedaarundo? Oru central system vazhi ithu engane thadayaamennu nokkaam. Ningalude data surakshithamaano?')

duo('crd039', 'trader', 'B', 'shop', 'റീഡിമെയ്ഡ് സിസ്റ്റം\nവേണോ അതോ\nകസ്റ്റം വേണോ?', [('A', 'wide', 'സുരേഷേ, ബിസിനസ് ആവശ്യങ്ങൾക്കായി ഒരു സോഫ്റ്റ്\u200cവെയർ വേണം, ഏതാണ് നല്ലത്?'), ('V', 'V', 'ബിനൂ, നിലവിലുള്ളവ മതിയോ അതോ നമ്മുടേതായ രീതിയിൽ മാറ്റം വരുത്തണോ?'), ('A', 'A', 'നിങ്ങളുടെ ബിസിനസ് രീതിയും ഫീച്ചറുകളും നോക്കി വേണം ഇത് തീരുമാനിക്കാൻ.'), ('V', 'wide', 'ആവശ്യങ്ങൾ വ്യക്തമായാൽ ഏത് വേണമെന്ന് എളുപ്പത്തിൽ കണ്ടെത്താം.')],
 'ആവശ്യങ്ങൾ അറിഞ്ഞ്\nമാത്രം തുടങ്ങുക', topics.CTAS['crm'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിന് അനുയോജ്യമായ സിസ്റ്റം ഏതാണെന്ന് എങ്ങനെ തീരുമാനിക്കാം? ഫീച്ചറുകൾ തീരുമാനിക്കുന്നതിന് മുൻപ് ഇത് കേൾക്കൂ. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='How to decide the right system for your business? Listen to this before deciding features. Want to know more?',
 cap_mg='Ningalude business-inu anuyojyamaya system ethaanennu engane theerumaanikkaam? Features theerumaanikkunnathinu munpu ithu kelkkoo. Ithinekkurichu kooduthal ariyano?')

duo('crd040', 'service_business', 'A', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ\nബിസിനസ് വിവരങ്ങൾ\nഎങ്ങനെ കാണാം?', [('A', 'wide', 'ആസിഫേ, നാട്ടിലെ ഷോപ്പിൽ എത്ര എൻക്വയറികൾ വരുന്നുണ്ടെന്ന് അറിയാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'ഷഹാനേ, അവിടെയുള്ള ടീമിന് ഡാറ്റ അപ്ഡേറ്റ് ചെയ്യാൻ ഒരു പോർട്ടൽ നൽകിയാലോ?'), ('A', 'A', 'ഓൺലൈൻ സിസ്റ്റം വഴി എവിടെയിരുന്നും കസ്റ്റമർ സ്റ്റാറ്റസ് ചെക്ക് ചെയ്യാം.'), ('V', 'wide', 'ബിസിനസ്സ് എവിടെയായാലും നിയന്ത്രണം നിങ്ങളുടെ കയ്യിലായിരിക്കും.')],
 'ഗൾഫിലുള്ള പ്രവാസി\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['crm'][0], theme='new',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് വിവരങ്ങൾ കൃത്യമായി അറിയാൻ ആഗ്രഹമുണ്ടോ? ഒരു ഓൺലൈൻ ലിസ്റ്റ് സിസ്റ്റം നിങ്ങളെ സഹായിക്കും. ഈ വീഡിയോ ഗൾഫിലുള്ള ഒരു സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Want to track your Kerala business from the Gulf? An online list system can help you. Send this video to a friend in the Gulf.',
 cap_mg='Gulf-ilirunnu naattile business vivarangal krithyamayi ariyaan aagrahamundo? Oru online list system ningale sahayikkum. Ee video Gulf-ilulla oru suhruthinu ayaykkoo.')

duo('crt041', 'trader', 'B', 'cafe', '3 കാര്യം:\nകസ്റ്റമർ സിസ്റ്റം\nതുടങ്ങുന്നതിന് മുൻപ്', [('A', 'wide', 'റോഷാ, പുതിയ സിസ്റ്റം തുടങ്ങുമ്പോൾ എന്തൊക്കെയാണ് ആദ്യം ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം നിങ്ങളുടെ ടീമിന്റെ ആവശ്യങ്ങളും ഡാറ്റയുടെ അളവും നോക്കണം.'), ('A', 'A', 'പിന്നെ ഫോളോ അപ്പ് നോട്ടിഫിക്കേഷനുകൾ എങ്ങനെ വേണമെന്ന് തീരുമാനിക്കണം.'), ('V', 'wide', 'കൃത്യമായ പ്ലാൻ ഉണ്ടെങ്കിൽ സിസ്റ്റം മികച്ച രീതിയിൽ പ്രവർത്തിക്കും.')],
 'പ്ലാനിംഗ് ആണ്\nഏറ്റവും പ്രധാനം', topics.CTAS['crm'][0], theme='tip',
 cap_ml='ഒരു കസ്റ്റമർ ലിസ്റ്റ് സിസ്റ്റം തുടങ്ങാൻ ആഗ്രഹമുണ്ടോ? ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ ഇതാ. നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Planning to start a customer list system? Here are 3 key things to notice. What are your business requirements?',
 cap_mg='Oru customer list system thudangaan aagrahamundo? Shradhikkenda 3 pradhaana karyangal ithaa. Ningalude business aavashyangal enthokke yaanu?')

