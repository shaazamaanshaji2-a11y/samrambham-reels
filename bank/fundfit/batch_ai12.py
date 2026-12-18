# fundfit: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd029', 'profitable_shop', 'A', 'office', 'ഷോപ്പിലേക്ക് ലോൺ എടുക്കണോ\nഅതോ ഇൻവെസ്റ്ററെ എടുക്കണോ?', [('A', 'wide', 'രാഹുലേ, ലാഭത്തിലുള്ള എന്റെ കട വികസിപ്പിക്കാൻ ലോൺ എടുക്കണോ ഇൻവെസ്റ്ററെ കാണണോ?'), ('V', 'V', 'നേഹേ, സ്ഥിരമായി ലാഭമുള്ള ബിസിനസിന് ബാങ്ക് ലോൺ അല്ലെങ്കിൽ വർക്കിംഗ് ക്യാപിറ്റൽ ആണ് നല്ലത്.'), ('A', 'A', 'ഇൻവെസ്റ്റർ ആകുമ്പോൾ തിരിച്ചടവ് ഭാരം ഉണ്ടാകില്ലല്ലോ?'), ('V', 'wide', 'പക്ഷേ ഭാവിയിലെ എല്ലാ ലാഭത്തിന്റെയും പങ്കു കൊടുക്കണം. അത് ലോൺ പലിശയേക്കാൾ വലുതാകും.'), ('V', 'V', 'വലിയ വളർച്ച നൽകുന്ന ബിസിനസുകളിലാണ് ഇൻവെസ്റ്റർമാർക്ക് താല്പര്യം.'), ('A', 'wide', 'മനസ്സിലായി, ലാഭമുള്ള കടയ്ക്ക് ബാങ്ക് ലോൺ നോക്കുന്നതാണ് ബുദ്ധി.')],
 'വളരുന്ന ബിസിനസിന്\nലോൺ ആണ് ഇൻവെസ്റ്ററേക്കാൾ ലാഭം', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='സ്ഥിരമായി ലാഭത്തിലുള്ള ബിസിനസിന് ബാങ്ക് loan വേണോ അതോ equity ഫണ്ട് വേണോ? ബിസിനസിന്റെ വികസനത്തിന് ഏറ്റവും അനുയോജ്യമായ വഴി കണ്ടെത്താം. ഗൾഫിലുള്ള സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Should you choose a bank loan or equity investor for an existing profitable business in Kerala? Learn the best way to raise funds. Send this to a friend planning a business.',
 cap_mg='Stahiramy labhathil ulla businessinu loan veno atho equity veno? Business vikasanathinu pattuva vazhi ariyam. Eethu aavasyamulla suhruthinu ayachu kodukkoo.')

duo('ffd030', 'partnership_raise', 'B', 'teashop', 'പാർട്ണർഷിപ്പ് ഫേമിൽ പുതിയ\nഇൻവെസ്റ്ററെ എങ്ങനെ എടുക്കാം?', [('A', 'wide', 'വിഷ്ണൂ, പാർട്ണർഷിപ്പ് ഫേമിലേക്ക് പുതിയ ഇൻവെസ്റ്ററെ എങ്ങനെ എടുക്കും?'), ('V', 'V', 'അനൂ, പാർട്ണർഷിപ്പിൽ ഷെയറുകൾ ഇല്ല. ഇൻവെസ്റ്റർ വരണമെങ്കിൽ പങ്കാളിയായി ചേരണം.'), ('A', 'A', 'അത് ബാധ്യതയും ഒപ്പം ഷെയർ ചെയ്യേണ്ടി വരുമല്ലോ?'), ('V', 'wide', 'അതെ, എല്ലാ പങ്കാളികളുടെയും സമ്മതത്തോടെ മാത്രമേ അത് സാധിക്കൂ.'), ('V', 'V', 'അല്ലെങ്കിൽ LLP അല്ലെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയാക്കി മാറ്റേണ്ടി വരും.'), ('A', 'wide', 'എന്നാൽ ബിസിനസ് ഘടന മാറ്റുന്നതിനെ കുറിച്ച് ആദ്യം ആലോചിക്കാം.')],
 'പാർട്ണർഷിപ്പിൽ നിക്ഷേപം\nഘടന മാറ്റി മാത്രം എടുക്കുക', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='പാർട്ണർഷിപ്പ് ബിസിനസിൽ പുതിയ നിക്ഷേപം കൊണ്ടുവരുമ്പോൾ ശ്രദ്ധിക്കേണ്ട നിയമവശങ്ങൾ. ബാധ്യതകളും പങ്കാളിത്തവും കൃത്യമായി മനസ്സിലാക്കൂ. ബിസിനസ് പങ്കാളിയുള്ള കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how to bring an investor into a partnership firm in Kerala. Understand legal structures and liability. Send this to your business partner.',
 cap_mg='Partnership firmil puthiya investorine edukkaan pattumo? Niyamavashangal ariyoo. Partnership business ulla suhruthinu ayachu kodukkoo.')
