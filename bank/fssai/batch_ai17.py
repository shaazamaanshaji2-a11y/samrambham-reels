# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd039', 'home_baker', 'A', 'home', 'ഹോം ബേക്കർക്ക് എഫ്എസ്എസ്എഐ വേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ ചെറിയ രീതിയിൽ കേക്ക് ഉണ്ടാക്കി വിറ്റാൽ എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ വേണോ?'), ('V', 'V', 'സ്നേഹേ, വേണം. ഒന്നര കോടി രൂപ വരെ വിറ്റുവരവുള്ള ഹോം ബേക്കർമാർ ബേസിക് രജിസ്ട്രേഷൻ എടുക്കണം.'), ('A', 'A', 'ഇതിന് വലിയ നടപടികൾ ഉണ്ടോ?'), ('V', 'wide', 'ഇല്ല, ഫോസ്കോസ് പോർട്ടൽ വഴി ഓൺലൈനായി അപേക്ഷിക്കാം.'), ('V', 'V', 'രജിസ്ട്രേഷൻ നമ്പർ പാക്കറ്റിൽ അടിക്കണം. ലൈസൻസ് ഇല്ലാതെ വിറ്റാൽ അഞ്ച് ലക്ഷം രൂപ വരെ പിഴ വരാം.'), ('A', 'wide', 'എന്നാൽ ഇന്ന് തന്നെ രജിസ്ട്രേഷൻ ചെയ്യാം.')],
 'ഹോം ബേക്കർമാർക്കും\nഎഫ്എസ്എസ്എഐ നിർബന്ധം', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='കേരളത്തിൽ ഹോം ബേക്കറി നടത്തുന്നവർ എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ എടുത്തിട്ടുണ്ടോ? ഒന്നര കോടി രൂപ വരെ വിറ്റുവരവുള്ളവർ ബേസിക് രജിസ്ട്രേഷൻ എടുത്താൽ മതിയാകും. നിങ്ങളുടെ ബേക്കിങ് ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Are you running a home bakery in Kerala? Basic FSSAI registration is mandatory even for small home bakers up to Rs 1.5 crore turnover. Send this to your friend running a baking business.',
 cap_mg='Kerala-yil home bakery nadathunnavar FSSAI registration eduthittundo? Onnara kodi roopa vare turnover ullavar basic registration eduthal mathi. Ee video baking business nadathunna koottukarkku ayachu kodukkoo.')

duo('fsd040', 'cloud_kitchen', 'A', 'office', 'എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷനും ലൈസൻസും\nതമ്മിൽ എന്ത് വ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, എന്റെ ഫുഡ് ബിസിനസിന് എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ മതിയോ അതോ ലൈസൻസ് വേണോ?'), ('V', 'V', 'നേഹേ, നിങ്ങളുടെ ആകെ വാർഷിക വിറ്റുവരവ് നോക്കിയാണ് ഇത് തീരുമാനിക്കുന്നത്.'), ('A', 'A', 'അത് എങ്ങനെയാണ് വേർതിരിക്കുന്നത്?'), ('V', 'wide', 'ഒന്നര കോടി വരെ രജിസ്ട്രേഷനും, ഒന്നര കോടിക്ക് മുകളിൽ അമ്പത് കോടി വരെ സ്റ്റേറ്റ് ലൈസൻസുമാണ് വേണ്ടത്.'), ('V', 'V', 'ചില പ്രത്യേക ബിസിനസുകൾക്ക് വിറ്റുവരവ് നോക്കാതെ തന്നെ ലൈസൻസ് വേണം.'), ('A', 'wide', 'എന്നാൽ ഞാൻ ഫോസ്കോസ് വെബ്സൈറ്റ് പരിശോധിച്ച് ഉറപ്പാക്കാം.')],
 'വിറ്റുവരവ് നോക്കി\nലൈസൻസ് തിരഞ്ഞെടുക്കൂ', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ഫുഡ് ബിസിനസ് നടത്തുന്നവർക്ക് എഫ്എസ്എസ്എഐ ലൈസൻസ് എപ്പോൾ വേണമെന്ന് അറിയാമോ? നിങ്ങളുടെ ബിസിനസിന്റെ വിറ്റുവരവ് അനുസരിച്ചാണ് രജിസ്ട്രേഷനാണോ ലൈസൻസാണോ വേണ്ടതെന്ന് തീരുമാനിക്കുന്നത്. പുതിയ ഫുഡ് സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know when you need an FSSAI licence for your food business in Kerala? It depends on your annual turnover. Send this to a friend starting a new food business.',
 cap_mg='Food business nadathunnavarkku FSSAI licence eppol venam ennu ariyamo? Nigalkku registration aano licence aano vendathagu ennu turnover nokki theermanikkam. Ee video fssai edukkan agrahikkunna koottukarane ayachu kodukkoo.')

duo('fst041', 'packaged_food', 'B', 'shop', '3 കാര്യം: ഫുഡ് ലേബലിൽ നിർബന്ധമായി\nഎന്തൊക്കെ വേണം?', [('A', 'wide', 'സുരേഷേ, പാക്ക് ചെയ്ത ഭക്ഷ്യ ഉൽപ്പന്നങ്ങൾ വിൽക്കുമ്പോൾ ലേബലിൽ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'ബിനൂ, ആദ്യത്തേത്, പതിനാല് അക്ക എഫ്എസ്എസ്എഐ നമ്പറും ലോഗോയും നിർബന്ധമായി ഉണ്ടാകണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ചേരുവകൾ, ന്യൂട്രീഷൻ വിവരങ്ങൾ, വെജ് അല്ലെങ്കിൽ നോൺ വെജ് സിംബൽ എന്നിവ വേണം.'), ('V', 'V', 'മൂന്നാമതായി, നിർമ്മാണ തീയതി, എക്സ്പയറി തീയതി, ബാച്ച് നമ്പർ, ബ്രാൻഡ് ഉടമയുടെ വിലാസം എന്നിവ ചേർക്കണം.'), ('A', 'wide', 'എന്നാൽ പാക്കറ്റ് പ്രിന്റ് ചെയ്യുന്നതിന് മുൻപ് ഇതെല്ലാം ഉറപ്പാക്കാം.')],
 'നിയമാനുസൃത ലേബൽ\nഉപഭോക്താക്കളുടെ വിശ്വാസം', topics.CTAS['fssai'][1], theme='tip',
 cap_ml='നിങ്ങൾ പാക്ക് ചെയ്ത ഭക്ഷണം വിൽക്കുന്ന ആളാണോ? ലേബലിൽ എഫ്എസ്എസ്എഐ നമ്പറും മറ്റ് വിവരങ്ങളും കൃത്യമായി പ്രിന്റ് ചെയ്യണം. കേരളത്തിലെ ഫുഡ് പാക്കിങ് ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you sell packaged food products in Kerala? Ensure mandatory labelling details like FSSAI number and dates are printed properly. Send this to a friend running a food business.',
 cap_mg='Nigal packaged food products vilkkoonnavar aano? Label-il FSSAI number-um matthu details-um mandatory aayi undakanam. Ee video ningalude food packing business nadathunna koottukaranu ayachu kodukkoo.')

