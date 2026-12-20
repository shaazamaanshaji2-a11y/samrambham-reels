# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd028', 'cloud_kitchen', 'A', 'office', 'എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷനും ലൈസൻസും\nതമ്മിൽ എന്ത് വ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, ക്ലൗഡ് കിച്ചൻ തുടങ്ങുമ്പോൾ എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ മതിയോ ലൈസൻസ് വേണോ?'), ('V', 'V', 'നേഹേ, വരുമാനത്തിന്റെ അളവാണ് ഇതിൽ പ്രധാനം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'പ്രതിവർഷം ഒന്നര കോടി രൂപ വരെ വിറ്റുവരവ് ഉള്ളവർക്ക് രജിസ്ട്രേഷൻ മതി.'), ('V', 'V', 'അതിന് മുകളിൽ വിറ്റുവരവ് ഉള്ളവർ സംസ്ഥാന ലൈസൻസിന് അപേക്ഷിക്കണം.'), ('A', 'wide', 'വിവരത്തിന് നന്ദി, ഞാൻ ഇത് ശ്രദ്ധിക്കാം.')],
 'വരുമാനം നോക്കി അനുയോജ്യമായത്\nതിരഞ്ഞെടുക്കൂ.\nസൂക്ഷ്മമായി പരിശോധിക്കുക.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷനും ലൈസൻസും തമ്മിലുള്ള വ്യത്യാസം അറിയാം. ബിസിനസ് വിവരങ്ങൾ അറിയാൻ ഈ വീഡിയോ കാണൂ.',
 cap_en='Understand the difference between FSSAI registration and licence for cloud kitchens in Kerala. Watch to know more.',
 cap_mg='Cloud kitchen thudangan FSSAI registrationum licensum thammilulla vyathyasam ariyanee video kaanu.')

duo('fsd029', 'packaged_food', 'B', 'shop', 'ഫുഡ് ലേബലിൽ നിർബന്ധമായി എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'സുരേഷേ, പാക്കറ്റ് ഫുഡ് വിൽക്കുമ്പോൾ ലേബലിൽ എന്തൊക്കെ വിവരങ്ങൾ വേണം?'), ('V', 'V', 'ബിനൂ, പദാർത്ഥങ്ങളുടെ വിവരങ്ങളും പോഷകങ്ങളുടെ അളവും നിർബന്ധമാണ്.'), ('A', 'A', 'മറ്റെന്തെങ്കിലും പ്രധാന വിവരങ്ങൾ ചേർക്കാനുണ്ടോ?'), ('V', 'wide', 'ബ്രാൻഡ് ഉടമയുടെ പേരും പൂർണ്ണ വിലാസവും ലേബലിൽ കാണിക്കണം.'), ('V', 'V', 'പതിനാലക്ക എഫ്എസ്എസ്എഐ നമ്പറും ലേബലിൽ വ്യക്തമായി അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'wide', 'ഇത് പാക്കറ്റിൽ കൃത്യമായി നൽകാൻ ശ്രദ്ധിക്കാം.')],
 'കൃത്യമായ ലേബലിങ് നിയമങ്ങൾ\nപാലിക്കുക.\nഉപഭോക്താക്കളുടെ വിശ്വാസം നേടുക.', topics.CTAS['fssai'][0], theme='new',
 cap_ml='പാക്കറ്റ് ഫുഡ് വിൽക്കുമ്പോൾ ലേബലിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം എന്ന് അറിയാം. ഈ ബിസിനസ് ടിപ്പ് സുഹൃത്തുക്കൾക്ക് അയക്കൂ.',
 cap_en='Know what details are mandatory on packaged food labels in Kerala. Send this to someone starting a food business.',
 cap_mg='Packet food vilkkumbol labelil enthokke ulpeduthanam ennariyan ee business tip friendsin ayakku.')

duo('fst030', 'home_baker', 'A', 'home', '3 കാര്യം: ഹോം ബേക്കർമാർ അറിയാൻ', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്നും കേക്ക് ഉണ്ടാക്കി വിൽക്കാൻ എഫ്എസ്എസ്എഐ വേണോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, ചെറിയ തോതിൽ നടത്തിയാലും ഇത് ആവശ്യമാണ്.'), ('A', 'A', 'ഇതിന് എന്ത് രേഖകളാണ് പ്രധാനമായും വേണ്ടത്?'), ('V', 'wide', 'ആദ്യം പോർട്ടലിൽ അക്കൗണ്ട് തുറന്ന് വിവരങ്ങൾ നൽകുക.'), ('V', 'V', 'തുടർന്ന് നിങ്ങളുടെ ബിസിനസ് വിഭാഗം തിരഞ്ഞെടുത്ത് അപേക്ഷ സമർപ്പിക്കാം.'), ('A', 'wide', 'ഇത് വളരെ ഉപകാരപ്രദമായ വിവരമാണ്.')],
 'നിയമപരമായ അനുമതികൾ സമയത്ത്\nനേടുക.\nസുരക്ഷിതമായി ബിസിനസ് മുന്നോട്ട്\nകൊണ്ടുപോകുക.', topics.CTAS['fssai'][1], theme='tip',
 cap_ml='ഹോം ബേക്കർമാർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന എഫ്എസ്എസ്എഐ വിവരങ്ങൾ. ഈ സഹായകരമായ വീഡിയോ ഫുഡ് ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Important FSSAI tips for home bakers in Kerala. Send this reel to a friend starting a food business.',
 cap_mg='Home bakers arinjirikkenda pradhana FSSAI vivarangal. ee sahakaramaya video food business cheyyunna frindinu ayakku.')

