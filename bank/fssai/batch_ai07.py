# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd014', 'home_baker', 'B', 'home', 'വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിറ്റാൽ\nലൈസൻസ് വേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കാൻ എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ വേണോ?'), ('V', 'V', 'സ്നേഹേ, വേണം, ഒരു ഡിജിറ്റ് പോലും മാറ്റാതെ ഫോസ്കോസ് വഴി രജിസ്ട്രേഷൻ എടുക്കണം.'), ('A', 'A', 'വലിയ ബിസിനസ്സ് അല്ലല്ലോ, ഇതിന്റെ ആവശ്യം ഉണ്ടോ?'), ('V', 'wide', 'ലൈസൻസ് ഇല്ലെങ്കിൽ അഞ്ച് ലക്ഷം വരെ പിഴയും ആറ് മാസം തടവും വരാം.'), ('V', 'V', 'ചെറിയ വിൽപ്പനയാണെങ്കിലും 14 അക്ക എഫ്എസ്എസ്എഐ നമ്പർ നിർബന്ധമാണ്.'), ('A', 'wide', 'എന്നാൽ ഇപ്പോൾ തന്നെ ഫോസ്കോസിൽ അപ്ലൈ ചെയ്യാം.')],
 'വീട്ടിൽ ഭക്ഷണ ബിസിനസ്സ്\nതുടങ്ങുന്ന\nകൂട്ടുകാർക്ക് ഇത് അയച്ചു\nകൊടുക്കൂ', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='വീട്ടിൽ കേക്കോ ഭക്ഷണ സാധനങ്ങളോ ഉണ്ടാക്കി വിൽക്കുന്നവർക്ക് FSSAI നമ്പർ നിർബന്ധമാണ്. വൻ തുക പിഴ വരാതിരിക്കാൻ ഫോസ്കോസ് വഴി ഉടൻ അപ്ലൈ ചെയ്യുക. ഭക്ഷണ ബിസിനസ്സ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='FSSAI basic registration is mandatory even for home bakers selling cakes. Avoid huge penalties by applying on FoSCoS portal today. Share this with your home baker friends!',
 cap_mg='Veettil cake undakki vilkunnavarum FSSAI basic registration edukkanam. Penality ozhivarukkan FoSCoS vazhi ippol thanne apply cheyyu. Ee video home baker aya koottukaarkku ayachu kodukkamo?')

duo('fsd015', 'cloud_kitchen', 'A', 'office', 'സ്വന്തം സൈറ്റിൽ ഫുഡ് വിൽക്കാൻ ലൈസൻസ്\nഏതാണ്?', [('A', 'wide', 'രാഹുലേ, സ്വന്തം വെബ്\u200cസൈറ്റ് വഴി ഭക്ഷണം വിൽക്കാൻ ഏത് എഫ്എസ്എസ്എഐ ലൈസൻസ് വേണം?'), ('V', 'V', 'നേഹേ, സാധാരണ ലൈസൻസിന് ഒപ്പം ഇ-കോമേഴ്\u200cസ് കാറ്റഗറി കൂടി ചേർക്കണം.'), ('A', 'A', 'ഓൺലൈൻ ഡെലിവറി ആപ്പിൽ ലിസ്റ്റ് ചെയ്യാൻ ഇത് മതിയാകുമോ?'), ('V', 'wide', 'മതി, പക്ഷേ എല്ലാ ലൈസൻസും ആ പരിസരത്തിന്റെ വിലാസത്തിൽ ആയിരിക്കണം.'), ('V', 'V', 'ഒരു സ്ഥലത്ത് ഒരു എഫ്എസ്എസ്എഐ ലൈസൻസ് മാത്രമേ എടുക്കാൻ സാധിക്കൂ.'), ('A', 'wide', 'മനസ്സിലായി, സൈറ്റിൽ കാറ്റഗറി മാറ്റാൻ അപേക്ഷിക്കാം.')],
 'ഓൺലൈൻ ഫുഡ് ബിസിനസ്സ് ചെയ്യുന്ന\nകൂട്ടുകാർക്ക് ഇത് ഷെയർ ചെയ്യൂ', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='സ്വന്തം വെബ്സൈറ്റ് വഴി ഫുഡ് വിൽക്കുമ്പോൾ FSSAI ലൈസൻസിൽ e-commerce category നിർബന്ധമായും ചേർക്കണം. ഓൺലൈൻ ബിസിനസ്സ് നടത്തുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Selling food on your own website requires adding the e-commerce category to your FSSAI licence. Send this to friends running food delivery businesses!',
 cap_mg='Swantham website vazhi food vilkkumpol FSSAI licence-il e-commerce category add cheyyanam. Food business cheyyunna koottukaarkku ee video ayachu kodukkamo?')

duo('fst016', 'packaged_food', 'B', 'shop', '3 കാര്യം: ഫുഡ് പാക്കറ്റിന് പുറത്ത്\nഎഴുതണം', [('A', 'wide', 'സുരേഷേ, പാക്ക് ചെയ്ത ഫുഡ് ഐറ്റംസിൽ ലേബൽ കൊടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'ബിനൂ, ആദ്യം ചേരുവകളുടെ വിവരങ്ങൾ അവയുടെ അളവനുസരിച്ച് എഴുതണം.'), ('A', 'A', 'മറ്റ് എന്തൊക്കെ വിവരങ്ങൾ ആണ് നിർബന്ധം?'), ('V', 'wide', 'പച്ചയോ തവിട്ടോ നിറത്തിലുള്ള സിംബലും അലർജി ഉണ്ടാക്കുന്ന കാര്യങ്ങളും മാറ്റിവെക്കണം.'), ('V', 'V', 'നിർമ്മാണ തീയതിയും ഉപയോഗിക്കേണ്ട അവസാന തീയതിയും വ്യക്തമായി വേണം.'), ('A', 'wide', 'ശരിയാണ്, ഇനിയുള്ള പ്രിന്റിംഗിൽ ഇവ കൃത്യമായി ചേർക്കാം.')],
 'നിയമങ്ങൾ കൃത്യമായി പാലിച്ച്\nബ്രാൻഡ് സംരക്ഷിക്കൂ', topics.CTAS['fssai'][1], theme='tip',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷണസാധനങ്ങൾ വിൽക്കുമ്പോൾ FSSAI ലേബലിംഗ് നിബന്ധനകൾ കൃത്യമായി പാലിക്കണം. ചേരുവകൾ, വെജ് അല്ലെങ്കിൽ നോൺ-വെജ് ലോഗോ, കാലാവധി എന്നിവ നിർബന്ധമാണ്. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Pre-packaged food labels must feature ingredients list, veg/non-veg logo, and expiry dates as per FSSAI guidelines. Have questions about food packaging rules?',
 cap_mg='Pack cheytha food items vilkkumpol FSSAI labelling rules paalichirikkanam. Ingredients, veg logo, expiry dates ennivayokke mandatory aanu. Ningalute doubts comment cheyyoo?')

