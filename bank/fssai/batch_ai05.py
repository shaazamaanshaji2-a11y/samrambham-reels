# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd010', 'cloud_kitchen', 'A', 'office', 'ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ ലൈസൻസ്\nനിർബന്ധമാണോ?', [('A', 'wide', 'രാഹുലേ, വീട്ടിൽ ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'നേഹേ, സ്ഥലത്തിന്റെ വിലാസത്തിൽ എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ വേണം.'), ('A', 'A', 'ഒരു വിലാസത്തിൽ രണ്ട് ലൈസൻസ് കിട്ടുമോ?'), ('V', 'wide', 'ഇല്ല, ഒരു സ്ഥലത്തിന് ഒരു ലൈസൻസ് അല്ലെങ്കിൽ രജിസ്ട്രേഷൻ മാത്രമേ ലഭിക്കൂ.'), ('V', 'V', 'ഡെലിവറി ആപ്പുകളിൽ വിൽക്കാനും ഈ പതിനാലക്ക നമ്പർ നിർബന്ധമാണ്.'), ('A', 'wide', 'എന്നാൽ ഉടൻ തന്നെ ഫോസ്കോസ് വഴി അപേക്ഷിക്കാം.')],
 'ഒരു സ്ഥലത്ത് ഒരു ലൈസൻസ് മാത്രം\nഓൺലൈനിൽ ഫോസ്കോസ് വഴി\nഅപേക്ഷിക്കാം', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ക്ലൗഡ് കിച്ചൻ തുടങ്ങുമ്പോൾ എഫ്എസ്എസ്എഐ നിയമങ്ങൾ കൃത്യമായി പാലിക്കണം. ഒരു സ്ഥലത്തിന് ഒരു ലൈസൻസ് മാത്രമേ അനുവദിക്കൂ. ഇത് ഡെലിവറി ആപ്പുകളിൽ രജിസ്റ്റർ ചെയ്യാൻ വേണം. ഭക്ഷണ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Starting a cloud kitchen requires proper FSSAI registration on your premises address. Remember that only one licence or registration is issued per premises. Share this post with a friend planning to start a food business.',
 cap_mg='Cloud kitchen thudangumbol FSSAI niyamangal krithyamayi palikkanam. Oru sthalathinu oru licence mathrame anuvadikku. Ithu delivery appukalil register cheyyan venam. Food business thudangan agrahikkunna suhruthinu ithu ayachu kodukku.')

duo('fsd011', 'packaged_food', 'A', 'shop', 'ഫുഡ് ലേബലിൽ നിർബന്ധമായി എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'സുരേഷേ, പാക്ക് ചെയ്ത ഭക്ഷണത്തിൽ എഫ്എസ്എസ്എഐ നമ്പർ മാത്രം പോരേ?'), ('V', 'V', 'ബിനൂ, പോരാ, ചേരുവകളുടെ വിവരം ഭാരം അനുസരിച്ച് എഴുതണം.'), ('A', 'A', 'ബാച്ച് നമ്പറും തീയതിയും ലേബലിൽ വേണമെന്നുണ്ടോ?'), ('V', 'wide', 'വേണം, ഉൽപ്പാദന തീയതിയും ഉപയോഗിക്കേണ്ട അവസാന തീയതിയും വേണം.'), ('V', 'V', 'വെജ് അല്ലെങ്കിൽ നോൺ-വെജ് ചിഹ്നവും ബ്രാൻഡ് വിലാസവും ലേബലിൽ വേണം.'), ('A', 'wide', 'എന്നാൽ പാക്കിങ് ലേബൽ നിയമപ്രകാരം മാറ്റാം.')],
 'ലേബലിൽ വേണം കൃത്യമായ വിവരങ്ങൾ\nനിയമങ്ങൾ പാലിച്ചു ബിസിനസ്\nചെയ്യാം', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷ്യ ഉൽപ്പന്നങ്ങളിൽ ലേബലിങ് നിയമങ്ങൾ കൃത്യമായി പാലിക്കണം. എഫ്എസ്എസ്എഐ നമ്പറിനൊപ്പം ചേരുവകൾ, തീയതികൾ, ബ്രാൻഡ് വിലാസം എന്നിവ പ്രിന്റ് ചെയ്യണം. ഭക്ഷണ ബിസിനസ് ചെയ്യുന്ന ആൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Pre-packaged food labels must contain complete product information alongside the FSSAI logo. Ensure ingredient order, dates, and brand details are clearly printed. Send this to someone running a food business.',
 cap_mg='Pack cheytha bhakshya ulppannangalil labelling niyamangal krithyamayi palikkanam. FSSAI numberinoppam cheruvakal, theeyathikal, brand vilasam enniva print cheyyanam. Bhaksana business cheyyunna aalkku ithu ayachu kodukku.')
