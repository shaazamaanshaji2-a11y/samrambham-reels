# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd059', 'profitable_shop', 'A', 'shop', 'ലോൺ എടുക്കണോ അതോ ഇൻവെസ്റ്ററെ എടുക്കണോ?', [('A', 'wide', 'സുരേഷേ, ബിസിനസ് വികസിപ്പിക്കാൻ ലോൺ ആണോ ഇൻവെസ്റ്റർ ആണോ നല്ലത്?'), ('V', 'V', 'ബിനൂ, ലാഭമുള്ള ബിസിനസിന് ലോൺ ആണ് പലപ്പോഴും ലാഭകരം.'), ('A', 'A', 'അതിന്റെ കാരണം എന്താണ് ഒന്ന് പറയാമോ?'), ('V', 'wide', 'ഇൻവെസ്റ്റർക്ക് ഭാവിയിലെ ലാഭത്തിന്റെ വിഹിതം നൽകേണ്ടി വരും.'), ('V', 'V', 'ലോൺ ആണെങ്കിൽ പലിശ തീർന്നാൽ ആ ബാധ്യതയും തീർന്നു.'), ('A', 'wide', 'ഇത് മനസ്സിലാക്കി വേണം മുന്നോട്ട് പോകാൻ.')],
 'ലാഭവിഹിതം കൊടുക്കുന്നതിനേക്കാൾ\nഭേദം\nപലിശ നൽകി ലോൺ തീർക്കുന്നതാണ്.', topics.CTAS['fundfit'][1], theme='faq',
 cap_ml='കേരളത്തിൽ ബിസിനസിന് ലോൺ എടുക്കണോ അതോ ഇൻവെസ്റ്ററെ കണ്ടെത്തണോ എന്ന് സംശയമുണ്ടോ? ഇത് നിങ്ങളുടെ ബിസിനസ് പ്ലാനിനെ എങ്ങനെ ബാധിക്കും എന്ന് നോക്കാം.',
 cap_en='Confused between taking a business loan or bringing in an investor in Kerala? Here is what you need to consider before making a choice.',
 cap_mg='Keralathil business-nu loan edukkano atho investor-e kandethano ennu samshayam undo? Ithu ariyuka.')

duo('ffd060', 'stock_credit', 'A', 'teashop', 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ ഉള്ള\nഒളിഞ്ഞ ചെലവ്', [('A', 'wide', 'വിഷ്ണൂ, കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ എന്താണ് കുഴപ്പം?'), ('V', 'V', 'അനൂ, അതിന് വലിയൊരു ഒളിഞ്ഞ ചെലവ് വരുന്നുണ്ട്.'), ('A', 'A', 'അതൊരു പുതിയ അറിവാണല്ലോ.'), ('V', 'wide', 'സപ്ലൈയർ നൽകുന്ന വിലക്കുറവ് നഷ്ടമാകാം.'), ('V', 'V', 'ചിലപ്പോൾ വർക്കിംഗ് ക്യാപിറ്റൽ ലോൺ ആണ് ലാഭകരം.'), ('A', 'wide', 'ഞാൻ ഇനി ഇത് കണക്ക് കൂട്ടി നോക്കാം.')],
 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ\nനഷ്ടം\nകണക്കാക്കാൻ മറക്കരുത്.', topics.CTAS['fundfit'][0], theme='crm',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കുന്നതിന്റെ ഒളിഞ്ഞ ചെലവ് എന്താണെന്ന് അറിയാമോ? ബിസിനസ് അക്കൗണ്ട്സ് ചെയ്യുമ്പോൾ ഇത് വളരെ പ്രധാനമാണ്.',
 cap_en='Do you know the hidden cost of buying stock on credit for your business? Check this before your next purchase.',
 cap_mg='Kadamayi stock edukkarude olinja chelavu enthanennu ariyamo? Ithu business accountsil shradhikkuka.')

duo('fft061', 'partnership_raise', 'A', 'office', '3 കാര്യം: പാർട്ണർഷിപ്പ് ഫേമിൽ ഫണ്ട്', [('A', 'wide', 'രാഹുലേ, പാർട്ണർഷിപ്പ് ഫേമിൽ പുതിയ ഇൻവെസ്റ്ററെ എങ്ങനെ എടുക്കാം?'), ('V', 'V', 'നേഹേ, മൂന്ന് പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'അത് എന്തൊക്കെയാണെന്ന് പറയാമോ?'), ('V', 'wide', 'പാർട്ണർഷിപ്പിൽ പുതിയ ആൾ വരുമ്പോൾ ബാധ്യതകൾ മാറും.'), ('V', 'V', 'എല്ലാ പങ്കാളികളുടെയും സമ്മതം ഇവിടെ നിർബന്ധമാണ്.'), ('A', 'wide', 'ഇത് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.')],
 'പാർട്ണർഷിപ്പ് ബിസിനസ് നടത്തുന്ന\nനിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു\nകൊടുക്കൂ.', topics.CTAS['fundfit'][0], theme='tip',
 cap_ml='പാർട്ണർഷിപ്പ് ഫേമിൽ പുതിയ നിക്ഷേപകരെ എടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? ഈ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to know when bringing an investor into a partnership firm. Send this to a friend starting a partnership business.',
 cap_mg='Partnership firmil puthiya nakshepakare edukkuvanel ithuriyuka. ee business cheyyunna koottukarku ayachu kodukku.')

