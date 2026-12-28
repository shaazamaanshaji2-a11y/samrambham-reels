# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd042', 'cloud_kitchen', 'B', 'canteen', 'ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ എന്തൊക്കെ വേണം?', [('A', 'wide', 'അമലേ, ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ എഫ്എസ്എസ്എഐ ലൈസൻസ് വേണോ?'), ('V', 'V', 'ആതിരേ, അതെ, ഏത് ഫുഡ് ബിസിനസിനും ലൈസൻസ് അല്ലെങ്കിൽ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('A', 'A', 'ഒരു കെട്ടിടത്തിൽ വേറെ വേറെ യൂണിറ്റുകൾ ഉണ്ടെങ്കിലോ?'), ('V', 'wide', 'ഓരോ പ്രിമിസസിനും അതായത് യൂണിറ്റിനും الگേ separate ലൈസൻസ് വേണം.'), ('V', 'V', 'ഒരു സ്ഥലത്തേക്ക് ഒന്നി കൂടുതൽ ലൈസൻസ് അനുവദിക്കില്ല.'), ('A', 'wide', 'ശരി, ഇത് ഫോസ്കോസ് പോർട്ടലിൽ ആണോ ചെയ്യേണ്ടത്?')],
 'ഓരോ യൂണിറ്റിനും വേണം ലൈസൻസ്\nഫുഡ് സേഫ്റ്റി ഉറപ്പാക്കൂ', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='കേരളത്തിൽ ക്ലൗഡ് കിച്ചൻ നടത്തുന്നവർ അറിയാൻ. ഓരോ പ്രിമിസസിനും എഫ്എസ്എസ്എഐ ലൈസൻസ് എടുക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കൂ. നിങ്ങളുടെ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential guide for cloud kitchen owners in Kerala regarding FSSAI licensing for each premises. Share this with a friend starting a food business.',
 cap_mg='Keralathil cloud kitchen nadathunnavar ariyan. Oru vimarsanathinum FSSAI licence edukendathu enganeyennu nokku. Ningalude business thudangunna suhruthinu ithu ayachu kodukku.')

duo('fsd043', 'packaged_food', 'A', 'shop', 'ഫുഡ് ലേബലിൽ നിർബന്ധമായി എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'സുരേഷേ, പാക്ക് ചെയ്ത ഫുഡ് വിൽക്കുമ്പോൾ ലേബലിൽ എന്തൊക്കെ വെക്കണം?'), ('V', 'V', 'ബിനൂ, ഫുഡിന്റെ പേര്, ചേരുവകൾ ഭാര ക്രമത്തിൽ, ന്യൂട്രീഷൻ വിവരങ്ങൾ എന്നിവ വേണം.'), ('A', 'A', 'മറ്റെന്തെങ്കിലും പ്രധാനപ്പെട്ട വിവരങ്ങൾ ഉണ്ടോ?'), ('V', 'wide', 'പച്ചക്കറി ചിഹ്നവും നോൺ വെജ് ചിഹ്നവും മുൻവശത്ത് കാണിക്കണം.'), ('V', 'V', 'അലർജി വിവരങ്ങളും ബ്രാൻഡ് ഉടമയുടെ വിലാസവും കൃത്യമായി ചേർക്കണം.'), ('A', 'wide', '14 അക്ക എഫ്എസ്എസ്എഐ നമ്പറും വേണം അല്ലേ?')],
 'ലേബൽ വിവരങ്ങൾ കൃത്യമാക്കൂ\nഉപഭോക്താക്കളുടെ വിശ്വാസം നേടൂ', topics.CTAS['fssai'][1], theme='new',
 cap_ml='പാക്ക് ചെയ്ത ഫുഡ് വിൽക്കുന്നവർ ലേബലിൽ എന്തൊക്കെ ചേർക്കണം എന്ന് അറിയാമോ? പ്രധാനപ്പെട്ട വിവരങ്ങൾ ഈ വീഡിയോയിൽ കാണുക. ഈ വിവരം അറിയേണ്ട സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important labelling rules for packaged food sellers in Kerala. Make sure your product labels are compliant. Share this reel with a food business friend.',
 cap_mg='Packed food vilkkunavar labelil enthokke cherakkanam ennu ariyamo? Pradhanapetta vivarangal ee videoyil kaanuka. Ee vivaram ariyenda suhruthinu ayachu kodukku.')

duo('fst044', 'home_baker', 'A', 'home', '3 കാര്യം: ഹോം ബേക്കർമാർ അറിയാൻ', [('A', 'wide', 'അരുണേ, ഞാൻ വീട്ടിൽ നിന്ന് കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, വീട്ടിൽ ഉണ്ടാക്കുന്നവർക്കും എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('A', 'A', 'ടേൺഓവർ പരിധി ഒക്കെ എത്രയാണ്?'), ('V', 'wide', 'ഒന്നര കോടി രൂപ വരെ വിറ്റുവരവുള്ളവർക്ക് രജിസ്ട്രേഷൻ എടുത്താൽ മതി.'), ('V', 'V', 'ഇപ്പോൾ പുതിയ നിയമപ്രകാരം ഇതിന് ആജീവനാന്ത കാലാവധിയുമുണ്ട്.'), ('A', 'wide', 'ഇത് ഓൺലൈൻ വഴി ചെയ്യാൻ പറ്റുമോ?')],
 'രജിസ്ട്രേഷൻ കാലാവധി അറിയൂ\nനിയമങ്ങൾ പാലിച്ചു മുന്നോട്ട്\nപോകൂ', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='വീട്ടിലിരുന്ന് ഫുഡ് ബിസിനസ് ചെയ്യുന്ന ഹോം ബേക്കർമാർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സംശയങ്ങൾക്ക് മറുപടി. ഈ വീഡിയോ പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Key FSSAI registration details for home bakers in Kerala starting a food business from home. Share this with someone who bakes and sells.',
 cap_mg='Veettilirunnu food business cheyyunnu home bakers arinjirikkenda pradhanapetta karyangal. Ningalude samshayangalkku marupadi. Ee video puthiya business thudangunna suhruthinu ayachu kodukku.')

