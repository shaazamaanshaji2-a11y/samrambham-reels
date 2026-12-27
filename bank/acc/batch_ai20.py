# acc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd047', 'notice_holder', 'B', 'office', 'കച്ചവടം പൂജ്യമാണെങ്കിലും ജിഎസ്ടി\nറിട്ടേൺ അയക്കണോ?', [('A', 'wide', 'രാഹുലേ, ഈ മാസം കച്ചവടം ഒന്നും നടന്നില്ല, ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതുണ്ടോ?'), ('V', 'V', 'നേഹേ, ഉണ്ട്, കച്ചവടം ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ കൃത്യമായി സമർപ്പിക്കണം.'), ('A', 'A', 'അയച്ചില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('V', 'wide', 'സമയത്ത് അയച്ചില്ലെങ്കിൽ ലെവി നൽകേണ്ടി വരും, തുടർന്ന് പോർട്ടൽ ബ്ലോക്കാകും.'), ('V', 'V', 'തുടർച്ചയായി മുടങ്ങിയാൽ ജിഎസ്ടി രജിസ്ട്രേഷൻ റദ്ദാക്കപ്പെടാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'എന്നാൽ ഇപ്പോൾ തന്നെ അത് ഫയൽ ചെയ്യാം.')],
 'വ്യാപാരം ഇല്ലെങ്കിലും\nറിട്ടേൺ നൽകണം', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കച്ചവടം ഇല്ലെങ്കിലും ജിഎസ്ടി നിൽ റിട്ടേൺ സമയത്ത് സമർപ്പിക്കണം. ഇല്ലെങ്കിൽ പിഴയും ലൈസൻസ് റദ്ദാക്കലും നേരിടേണ്ടി വരും. നിങ്ങളുടെ ജിഎസ്ടി റിട്ടേണുകൾ കൃത്യമാണോ?',
 cap_en='Even with zero sales, filing GST nil returns is mandatory. Late filing leads to penalties and potential cancellation. Are your GST returns up to date?',
 cap_mg='Kachavadam illelum GST nil return samayathu submit cheyyanam. Illel piza varum. Ningalude GST returns krithyamano?')

duo('acd048', 'notice_holder', 'A', 'shop', 'പഴയ ജിഎസ്ടി റിട്ടേൺ ഇപ്പോൾ\nകൊടുക്കാനാകുമോ?', [('A', 'wide', 'സുരേഷേ, വർഷങ്ങളായി മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇപ്പോൾ ചെയ്യാൻ കഴിയുമോ?'), ('V', 'V', 'ബിനൂ, ഡ്യൂ ഡേറ്റ് കഴിഞ്ഞ് 3 വർഷം പൂർത്തിയായാൽ പോർട്ടൽ അത് ബ്ലോക്ക് ചെയ്യും.'), ('A', 'A', 'അപ്പോൾ പഴയത് ഒന്നും ചെയ്യാൻ കഴിയില്ലേ?'), ('V', 'wide', 'മൂന്ന് വർഷത്തിനുള്ളിൽ ഉള്ളവ പിഴയോടെ ഫയൽ ചെയ്യാം, അതിൽ കൂടുതൽ പഴക്കമുള്ളവ ബ്ലോക്കാകും.'), ('V', 'V', 'കൂടാതെ ജിഎസ്ആർ ത്രീബി കണക്കുകൾ വൺ വഴി ലോക്ക് ചെയ്യുന്ന രീതിയുണ്ട്.'), ('A', 'wide', 'ഞാൻ വേഗം ടാക്സ് പ്രൊഫഷണലിനെ കാണാം.')],
 'മുടങ്ങിയ റിട്ടേൺ ഉള്ള\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='മൂന്ന് വർഷത്തിൽ കൂടുതൽ മുടങ്ങിയ ജിഎസ്ടി റിട്ടേണുകൾ പോർട്ടലിൽ ഫയൽ ചെയ്യാൻ കഴിയില്ല. നിങ്ങളുടെ ബിസിനസ് സുഹൃത്തുക്കൾക്ക് ഈ വിവരങ്ങൾ അയച്ചു കൊടുക്കൂ.',
 cap_en='GST returns pending for over 3 years get blocked on the portal. Send this to a business friend who has pending returns.',
 cap_mg='Moonu varshathil kooduthal mudangiya GST returns portalil file cheyyan kazhiyilla. Ithu ningalude vyapari kootukaarkku ayachu kodukku.')

duo('act049', 'freelancer_itr', 'A', 'home', '3 കാര്യം: ഫ്രീലാൻസർമാർ ഐടിആർ നൽകാൻ', [('A', 'wide', 'അരുണേ, ഫ്രീലാൻസിങ് ചെയ്യുമ്പോൾ ഐടിആർ നൽകാൻ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റും ടാക്സ് ബാധ്യതകളും കൃത്യമായി പരിശോധിക്കുക.'), ('A', 'A', 'മറ്റു എന്തൊക്കെ വേണം?'), ('V', 'wide', 'രണ്ടാമതായി പുതിയ ആദായനികുതി നിയമപ്രകാരമുള്ള റിട്ടേൺ ഫോം തിരഞ്ഞെടുക്കുക.'), ('V', 'V', 'മൂന്നാമതായി തുക അഞ്ച് ലക്ഷത്തിൽ കൂടുതലാണെങ്കിൽ ലേറ്റ് ഫീ വരാതെ നോക്കുക.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ കണക്കുകൾ ശരിയാക്കാം.')],
 'ഐടിആർ ഫയലിങ്\nകൃത്യമായി ചെയ്യൂ', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസർമാർ ഐടിആർ സമർപ്പിക്കുമ്പോൾ ബാങ്ക് രേഖകളും പുതിയ ആദായനികുതി ചട്ടങ്ങളും അറിഞ്ഞിരിക്കണം. വൈകിയാൽ പിഴ നൽകേണ്ടി വരും. നിങ്ങൾ ഐടിആർ ഫയൽ ചെയ്യാറുണ്ടോ?',
 cap_en='Freelancers must check bank statements and select appropriate forms for ITR under new tax rules. Late filings attract fees. Do you file your ITR regularly?',
 cap_mg='Freelancers ITR file cheyyumbol bank statementum puthiya tax niyamangalum arinjirikkanam. Ningal ITR file cheyyarundo?')

