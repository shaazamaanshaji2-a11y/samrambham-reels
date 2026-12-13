# care: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd035', 'domain_lost', 'B', 'office', 'ഡൊമെയ്ൻ പുതുക്കാൻ മറന്നാൽ \nഎന്ത് സംഭവിക്കും?', [('A', 'wide', 'രാഹുലേ, ഡൊമെയ്ൻ റിന്യൂ ചെയ്യാൻ താമസിച്ചാൽ വെബ്സൈറ്റ് വർക്ക് ആകില്ലേ?'), ('V', 'V', 'നേഹേ, അത് മാത്രമല്ല പ്രശ്നം, സൈറ്റിലെ ഇമെയിൽ ഐഡികളും നിൽക്കും.'), ('A', 'A', 'മറ്റാരെങ്കിലും ആ പേര് വാങ്ങിയാൽ പിന്നെ നമുക്ക് ഒന്നും ചെയ്യാൻ പറ്റില്ലല്ലോ.'), ('V', 'wide', 'കൃത്യമായ ഡേറ്റിൽ പുതുക്കിയില്ലെങ്കിൽ ബിസിനസ് പേര് തന്നെ പോകും.')],
 'ഡൊമെയ്ൻ ഡേറ്റുകൾ \nനോക്കി വെക്കുക', topics.CTAS['care'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് ഡൊമെയ്ൻ കൃത്യസമയത്ത് പുതുക്കിയില്ലെങ്കിൽ ബിസിനസ് പേര് നഷ്ടപ്പെടാൻ സാധ്യതയുണ്ട്. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Your business domain name could be lost forever if not renewed on time. Want to know more about domain management?',
 cap_mg='Website domain krithya samayathu renew cheyyan marannal business peru nashtappedaam. Ithinem kurichu kooduthal ariyano?')

duo('dmd036', 'old_website', 'B', 'shop', 'വെബ്സൈറ്റ് ബാക്ക്അപ്പ് ഉണ്ടോ എന്ന് \nഎങ്ങനെ പരിശോധിക്കും?', [('A', 'wide', 'സുരേഷേ, സൈറ്റ് ഹാക്ക് ചെയ്യപ്പെട്ടാൽ നമ്മൾ എന്ത് ചെയ്യും?'), ('V', 'V', 'ബിനൂ, അതുകൊണ്ടാണ് ഡാറ്റയുടെ ഒരു ബാക്ക്അപ്പ് എപ്പോഴും കയ്യിൽ കരുതുന്നത്.'), ('A', 'A', 'ഡെവലപ്പർ ബാക്ക്അപ്പ് തരുന്നുണ്ടോ എന്ന് ചോദിച്ച് ഉറപ്പാക്കണം.'), ('V', 'wide', 'ബാക്ക്അപ്പ് കയ്യിലുണ്ടെങ്കിൽ സൈറ്റ് എപ്പോൾ വേണമെങ്കിലും തിരിച്ചുപിടിക്കാം.')],
 'ബാക്ക്അപ്പ് ഉണ്ടോ എന്ന് \nഇന്ന് തന്നെ ചോദിക്കൂ', topics.CTAS['care'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റ് ഡാറ്റ സുരക്ഷിതമാണോ? ബാക്ക്അപ്പ് ഉണ്ടോ എന്ന് ഉറപ്പുവരുത്തേണ്ടത് ബിസിനസ് ഉടമയുടെ ഉത്തരവാദിത്തമാണ്.',
 cap_en='Is your website data safe? It is the responsibility of the business owner to ensure a backup exists.',
 cap_mg='Ningalude website data surakshithamaano? Backup undo ennu urappu varuthendathu business ownerude utharavaadithyam aanu.')

duo('dmd037', 'nri_business', 'B', 'gulfoffice', 'നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന \nപ്രവാസികൾ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ സൈറ്റ് നോക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഷഹാനേ, ഡൊമെയ്ൻ, ഹോസ്റ്റിംഗ് എന്നിവയുടെ ആക്സസ് കയ്യിൽ കരുതണം.'), ('A', 'A', 'പുതുക്കേണ്ട തീയതികൾ കലണ്ടറിൽ മാർക്ക് ചെയ്യുന്നത് നല്ലതാണ്.'), ('V', 'wide', 'വിദേശത്തിരുന്നും ബിസിനസ് നിയന്ത്രണം പൂർണ്ണമായും കയ്യിൽ വെക്കാം.')],
 'ഈ വീഡിയോ \nഗൾഫിലുള്ളവർക്ക് അയക്കൂ', topics.CTAS['care'][0], theme='crm',
 cap_ml='നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന പ്രവാസികൾക്ക് ഈ ടിപ്സ് ഉപകരിക്കും. ഇത് ഗൾഫിലുള്ള സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='These tips are useful for NRIs starting a business back home. Send this to a friend in the Gulf.',
 cap_mg='Naattil business thudangan aagrahikkunna pravasikalkku ee tips upakarikkum. Ithu Gulf-ilulla suhruthinu ayachu kodukkoo.')

duo('dmd038', 'email_problem', 'B', 'home', 'ഒരു ബിസിനസ് ഇമെയിൽ \nഎത്ര കാലം നിലനിൽക്കും?', [('A', 'wide', 'അരുണേ, നമ്മൾ വാങ്ങുന്ന ഇമെയിൽ ഐഡി സ്ഥിരമായി കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, ഡൊമെയ്ൻ പുതുക്കുന്ന കാലത്തോളം ആ ഇമെയിലും നിങ്ങൾക്ക് കിട്ടും.'), ('A', 'A', 'അപ്പോൾ ഡൊമെയ്ൻ പോയാൽ ഇമെയിലും കിട്ടില്ലേ?'), ('V', 'wide', 'അതെ, അതുകൊണ്ട് രണ്ടിന്റെയും റിന്യൂവൽ തീയതി ശ്രദ്ധിക്കണം.')],
 'ഡൊമെയ്ൻ ഉണ്ടെങ്കിൽ \nമാത്രമേ ഇമെയിൽ ഉള്ളൂ', topics.CTAS['care'][0], theme='faq',
 cap_ml='ബിസിനസ് ഇമെയിൽ നിലനിൽക്കുന്നത് നിങ്ങളുടെ ഡൊമെയ്ൻ കാലാവധിയെ ആശ്രയിച്ചാണ്. വെബ്സൈറ്റ് കാര്യങ്ങൾ കൃത്യമായി പ്ലാൻ ചെയ്യൂ.',
 cap_en="Your business email depends on your domain's validity. Plan your website management carefully.",
 cap_mg='Business email nilanirkkunnathu ningalude domain kaalavadhiye aashrayichaanu. Website karyangal krithyamaayi plan cheyyoo.')
