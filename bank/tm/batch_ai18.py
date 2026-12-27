# tm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd048', 'copied_brand', 'A', 'office', 'എന്റെ ബ്രാൻഡ് പേര് വേറെ ആരോ\nഉപയോഗിച്ചാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, എന്റെ ലോഗോയും പേരും വേറെ ഒരു കടക്കാർ അതേപടി ഉപയോഗിക്കുന്നു!'), ('V', 'V', 'നേഹേ, ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ ഉള്ളതാണോ നിങ്ങളുടെ ബ്രാൻഡ് പേര്?'), ('A', 'A', 'ട്രേഡ്മാർക്ക് അപ്ലൈ ചെയ്തിട്ടുണ്ട്, ആർ ചിഹ്നം കിട്ടിയിട്ടില്ല.'), ('V', 'wide', 'രജിസ്ട്രേഷൻ കിട്ടിയ ശേഷമേ നിയമപരമായി തടയാൻ പൂർണ്ണ അവകാശമുള്ളൂ.'), ('V', 'V', 'അതുവരെ TM ചിഹ്നം വെച്ച് അപേക്ഷ നൽകിയിട്ടുണ്ടെന്ന് കാണിക്കാം.'), ('A', 'wide', 'എന്നാൽ ഉടൻ ലീഗൽ നോട്ടീസ് അയക്കാൻ നോക്കട്ടെ!')],
 'പുതിയ കട തുടങ്ങുന്ന കൂട്ടുകാരന്\nഈ വിവരം അയച്ചു കൊടുക്കൂ!', topics.CTAS['tm'][0], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ ഉള്ള ബ്രാൻഡ് പേരുകൾ മാത്രമാണ് പൂർണ്ണമായി സുരക്ഷിതമാകുന്നത്. അപേക്ഷ നൽകിയാൽ TM ചിഹ്നം ഉപയോഗിക്കാം. ഈ പോസ്റ്റ് നിങ്ങളുടെ സംരംഭക സുഹൃത്തിന് ഷെയർ ചെയ്യൂ.',
 cap_en='Learn how trademark registration protects your brand name in Kerala. Share this with a friend starting a business.',
 cap_mg='Trademark registration ulla brand perukal mathramanu poornamayi surakshithamakunnathu. Ee post ningalude samrambhaka suhruthinu share cheyyu.')

duo('tmd049', 'd2c_brand', 'B', 'shop', 'ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിലുള്ള\nവ്യത്യാസം എന്താണ്?', [('A', 'wide', 'സുരേഷേ, ട്രേഡ്മാർക്ക് അപ്ലൈ ചെയ്ത ഉടൻ ആർ ചിഹ്നം ഇടാമോ?'), ('V', 'V', 'ബിനൂ, ഇല്ല, അപേക്ഷ സമർപ്പിച്ച ഉടൻ TM ചിഹ്നം മാത്രമേ വെക്കാൻ പറ്റൂ.'), ('A', 'A', 'ആർ ചിഹ്നം എപ്പോഴാണ് ഉപയോഗിക്കുക?'), ('V', 'wide', 'ട്രേഡ്മാർക്ക് രജിസ്ട്രി അംഗീകരിച്ച് സർട്ടിഫിക്കറ്റ് തന്ന ശേഷമേ R ചിഹ്നം വെയ്ക്കാവൂ.'), ('V', 'V', 'രജിസ്ട്രേഷൻ ലഭിക്കുന്നതിന് മുമ്പ് ആർ ചിഹ്നം വെക്കുന്നത് തെറ്റാണ്.'), ('A', 'wide', 'എന്നാൽ ഇനി രജിസ്ട്രേഷൻ വരുന്നത് വരെ TM ഉപയോഗിക്കാം!')],
 'ബ്രാൻഡ് പേര് കാക്കാൻ\nട്രേഡ്മാർക്ക് വേണം!', topics.CTAS['tm'][1], theme='faq',
 cap_ml='കേരളത്തിൽ ട്രേഡ്മാർക്ക് അപേക്ഷ നൽകിയാൽ TM ചിഹ്നവും രജിസ്ട്രേഷൻ പൂർത്തിയായാൽ R ചിഹ്നവും ഉപയോഗിക്കാം. കൂടുതൽ അറിയാൻ ബ്രാൻഡ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Understand the difference between TM and R symbols for your business trademark in Kerala. Comment BRAND to know more.',
 cap_mg='Kerala-yil trademark apeksha nalkiyal TM chinhavum registration poorthiyayal R chinhavum upayogikkam. Kooduthal ariyan BRAND enn comment cheyyu.')

duo('tmt050', 'food_brand', 'B', 'cafe', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന്\nമുമ്പ് നോക്കേണ്ടത്!', [('A', 'wide', 'റോഷാ, ബ്രാൻഡ് പേര് ട്രേഡ്മാർക്ക് ചെയ്യാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം നിങ്ങളുടെ അതേ പേരിൽ വേറെ ആരെങ്കിലും അപേക്ഷിച്ചിട്ടുണ്ടോ എന്ന് നോക്കണം.'), ('A', 'A', 'വേറെ എന്തൊക്കെ കാര്യങ്ങൾ ഇതിൽ വരും?'), ('V', 'wide', 'നിങ്ങൾ ബിസിനസ് ചെയ്യുന്ന ശരിയായ ക്ലാസ് തിരഞ്ഞെടുത്തു വേണം അപേക്ഷിക്കാൻ.'), ('V', 'V', 'കമ്പനി രജിസ്ട്രേഷൻ പേര് ഉള്ളതുകൊണ്ട് മാത്രം ബ്രാൻഡ് സുരക്ഷിതമാകില്ല.'), ('A', 'wide', 'എന്നാൽ ശരിയായ ക്ലാസ് നോക്കി ഉടൻ ചെയ്യാം!')],
 'കൃത്യമായി ചെയ്യാം\nബ്രാൻഡ് സുരക്ഷിതമാക്കാം!', topics.CTAS['tm'][0], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന് മുമ്പ് ഒരേ പേരുണ്ടോയെന്നും ശരിയായ ക്ലാസ് ഏതാണെന്നും ഉറപ്പാക്കണം. കൂടുതൽ വിവരങ്ങൾക്ക് TRADEMARK എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Things to check before trademark registration in Kerala. Comment TRADEMARK to get guidance.',
 cap_mg='Trademark cheyyunnathinu munpu ore perundoyo ennum shariyaya class ethanennum urappakkanam. Kooduthal vivarangalkk TRADEMARK enn comment cheyyu.')

