# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd025', 'home_baker', 'A', 'home', 'ഹോം ബേക്കർക്ക് എഫ്എസ്എസ്എഐ വേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിലിരുന്ന് കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നവർക്ക് എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ വേണോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും വേണം, ബിസിനസ് ചെറുതാണെങ്കിലും ഫുഡ് ബിസിനസ് നടത്തുമ്പോൾ ഇത് നിർബന്ധമാണ്.'), ('A', 'A', 'ഇതിന് എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('V', 'wide', 'പ്രതിവർഷ വിറ്റുവരവ് ഒന്നര കോടി രൂപ വരെ ഉള്ളവർക്ക് അടിസ്ഥാന രജിസ്ട്രേഷൻ എടുത്താൽ മതിയാകും.'), ('V', 'V', 'ഫോസ്കോസ് പോർട്ടൽ വഴി ഓൺലൈനായി ഇതിനുള്ള നടപടികൾ ചെയ്യാവുന്നതാണ്.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ പോർട്ടൽ വഴി ഇത് ശരിയാക്കാം.')],
 'ഹോം ബേക്കിംഗിനും രജിസ്ട്രേഷൻ\nനിർബന്ധമാണ് സുഹൃത്തേ', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='വീട്ടിലിരുന്ന് ഭക്ഷണം ഉണ്ടാക്കി വിൽക്കുന്ന ഹോം ബേക്കർമാർ എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ എടുക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ? ഫോസ്കോസ് പോർട്ടൽ വഴി ഇത് വളരെ എളുപ്പത്തിൽ ചെയ്യാം. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do home bakers need FSSAI registration? Yes, businesses under one and a half crore turnover need basic registration. Learn how to apply through FoSCoS portal.',
 cap_mg='Veettilirunnu food undakki vilkkunna home bakers fssai registration edukkedunnathu enganeyanu? Foscos portal vazhi ithu cheyyam. Share this with your friends.')

duo('fsd026', 'cloud_kitchen', 'B', 'hotellobby', 'ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ എന്തൊക്കെ വേണം?', [('A', 'wide', 'ജെയ്സൺ, പുതിയതായി ഒരു ക്ലൗഡ് കിച്ചൻ തുടങ്ങുമ്പോൾ ലൈസൻസ് എടുക്കാൻ എന്താണ് വഴി?'), ('V', 'V', 'നീതൂ, ഓരോ പ്രിമിസസിനും അതായത് ഓരോ യൂണിറ്റിനും പ്രത്യേകം ലൈസൻസ് അല്ലെങ്കിൽ രജിസ്ട്രേഷൻ എടുക്കണം.'), ('A', 'A', 'ഡെലിവറി ആപ്പുകൾക്ക് ഇത് ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'തീർച്ചയായും, ഓൺലൈൻ ഡെലിവറി ആപ്പുകൾ വഴി ഫുഡ് വിൽക്കാൻ ഈ നമ്പർ നിർബന്ധമാണ്.'), ('V', 'V', 'ഒരു കെട്ടിടത്തിൽ ഒന്നിൽ കൂടുതൽ ലൈസൻസ് അനുവദിക്കില്ല എന്നതും ശ്രദ്ധിക്കുക.'), ('A', 'wide', 'ഞാൻ കൃത്യമായ രേഖകൾ വെച്ച് ഉടൻ അപേക്ഷിക്കാം.')],
 'ഓരോ യൂണിറ്റിനും വേണം\nപ്രത്യേക ലൈസൻസ്', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ക്ലൗഡ് കിച്ചൻ ബിസിനസ് തുടങ്ങാൻ പ്ലാൻ ഉണ്ടോ? ഓരോ പ്രിമിസസിനും എഫ്എസ്എസ്എഐ ലൈസൻസ് എങ്ങനെയെടുക്കണം എന്ന് നോക്കാം. ഡെലിവറി ആപ്പുകൾക്ക് ഇത് അത്യാവശ്യമാണ്. ഈ വിവരം ഫുഡ് ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Planning to start a cloud kitchen? Learn how to get FSSAI licence for your premises and sell through delivery apps. Send this to someone starting a food business.',
 cap_mg='Cloud kitchen thudangan plan undo? Oru premises-um fssai licence edukkanam. Delivery apps-il vilkkan ithu anivaryamanu. Share this with your food business friends.')

duo('fst027', 'packaged_food', 'B', 'shop', '3 കാര്യം: ഫുഡ് പാക്കറ്റിൽ നിർബന്ധം', [('A', 'wide', 'സുരേഷേ, പാക്ക് ചെയ്ത ഭക്ഷണ സാധനങ്ങൾ വിൽക്കുമ്പോൾ ലേബലിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം?'), ('V', 'V', 'ബിനൂ, ഭക്ഷണത്തിന്റെ പേര്, ചേരുവകൾ, പോഷക വിവരങ്ങൾ എന്നിവ നിർബന്ധമായും ലേബലിൽ ഉണ്ടായിരിക്കണം.'), ('A', 'A', 'മറ്റെന്തൊക്കെയാണ് പാക്കറ്റിൽ എഴുതേണ്ടത്?'), ('V', 'wide', 'വെജ് അല്ലെങ്കിൽ നോൺ-വെജ് ലോഗോ, കാലാവധി തീരുന്ന തീയതി, ബാച്ച് നമ്പർ എന്നിവയും ചേർക്കണം.'), ('V', 'V', 'കൂടാതെ പതിനാല് അക്കമുള്ള ലൈസൻസ് നമ്പറും കൃത്യമായി പ്രിന്റ് ചെയ്തിരിക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഞാൻ പാക്കിംഗ് സമയത്ത് ഉറപ്പാക്കാം.')],
 'പാക്കറ്റ് ലേബലിംഗിൽ വേണം\nഈ പ്രധാന വിവരങ്ങൾ', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷണങ്ങൾ വിൽക്കുന്നവർ ലേബലിൽ എന്തൊക്കെ ചേർക്കണം? ചേരുവകൾ മുതൽ ലൈസൻസ് നമ്പർ വരെ എങ്ങനെ നൽകണമെന്ന് അറിയുക. പാക്കിംഗ് നടത്തുന്ന കൂട്ടുകാർക്ക് ഈ വിവരം അയച്ചു കൊടുക്കൂ.',
 cap_en='Selling packaged food items? Make sure to include ingredients, nutrition info, expiry date and FSSAI number on the label. Share this with food manufacturers.',
 cap_mg='Packaged food vilkkumbol label-il ennonnu ezhuthanam? Ingredients, expiry date, licence number okke venam. Share this with someone who packages food products.')

