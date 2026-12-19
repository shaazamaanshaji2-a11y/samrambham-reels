# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd027', 'food_brand', 'B', 'shop', 'ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'സുരേഷേ, என்டേ പുതിയ ഫുഡ് ബ്രാൻഡ് പേര് വേറെ ഒരാൾ ഉപയോഗിക്കുന്നു.'), ('V', 'V', 'ബിനൂ, ആദ്യം ട്രേഡ്മാർക്ക് ഓഫീസിൽ അപേക്ഷ നൽകിയിട്ടുണ്ടോ എന്ന് നോക്കൂ.'), ('A', 'A', 'അത് ചെയ്യാത്തതുകൊണ്ട് എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('V', 'wide', 'കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് മാത്രം ബ്രാൻഡ് പേര് സുരക്ഷിതമാകില്ല.'), ('V', 'V', 'ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ വഴി മാത്രമേ നിയമപരമായ സംരക്ഷണം കിട്ടൂ.'), ('A', 'wide', 'ഞാൻ ഉടനെ തന്നെ ഇതിനായി അപേക്ഷ നൽകാം.')],
 'പേര് സുരക്ഷിതമാക്കാൻ\nട്രേഡ്മാർക്ക് വേണം', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ ഇല്ലാതെ ബ്രാൻഡ് പേര് സുരക്ഷിതമല്ല. ബിസിനസ് തുടങ്ങുമ്പോൾ തന്നെ ഇത് ശ്രദ്ധിക്കുക.',
 cap_en='Company name approval does not protect your brand name. File for trademark protection early.',
 cap_mg='Trademark registration illathe brand name safe alla. Business thudangumbol thanne ithu shradhikkuka.')

duo('tmd028', 'd2c_brand', 'B', 'office', 'ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, എന്റെ ലോഗോയിൽ എപ്പോൾ ടിഎം ചിഹ്നം ഇടാൻ തുടങ്ങണം?'), ('V', 'V', 'നേഹേ, ട്രേഡ്മാർക്ക് അപേക്ഷ സമർപ്പിച്ച ഉടനെ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് ആർ ചിഹ്നം ഉപയോഗിക്കാൻ പറ്റുക?'), ('V', 'wide', 'രജിസ്ട്രേഷൻ നടപടികൾ പൂർത്തിയായി സർificate കിട്ടിയ ശേഷം മാത്രം.'), ('V', 'V', 'തെറ്റായ രീതിയിൽ ആർ ചിഹ്നം ഉപയോഗിക്കുന്നത് നിയമപരമായ പ്രശ്നമാകും.'), ('A', 'wide', 'ഞാൻ ഇതുവരെ നൽകിയ അപേക്ഷയുടെ സ്റ്റാറ്റസ് ഒന്ന് പരിശോധിക്കട്ടെ.')],
 'രജിസ്ട്രേഷന് ശേഷം മാത്രം\nആർ ചിഹ്നം ഇടുക', topics.CTAS['tm'][0], theme='crm',
 cap_ml='ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിലുള്ള വ്യത്യാസം അറിയാമോ? നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക.',
 cap_en='Know the difference between TM and R symbols before using them on your products.',
 cap_mg='TM chihnavum R chihnavum thammilulla vyathyasam ariyamo? Niyamangal kriteeyamaayi palikkuka.')

duo('tmt029', 'salon_clinic', 'B', 'cafe', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന്\nമുമ്പ് നോക്കേണ്ടത്', [('A', 'wide', 'റോഷാ, ട്രേഡ്മാർക്ക് അപേക്ഷ നൽകുമ്പോൾ ഏതൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം നിങ്ങളുടെ ബിസിനസ് വരുന്ന ക്ലാസ് ഏതെന്ന് കണ്ടെത്തണം.'), ('A', 'A', 'ആകെ എത്ര ക്ലാസുകൾ ഉണ്ട്?'), ('V', 'wide', 'ആകെ നാൽപ്പത്തിയഞ്ച് ക്ലാസുകൾ ഉണ്ട്, ശരിയായതിൽ വേണം ഫയൽ ചെയ്യാൻ.'), ('V', 'V', 'എതിർപ്പ് വന്നാൽ മുപ്പത് ദിവസത്തിനകം കൃത്യമായി മറുപടി നൽകണം.'), ('A', 'wide', 'ഞാൻ ഈ കാര്യങ്ങൾ എല്ലാം ഇനി മുതൽ ശ്രദ്ധിക്കാം.')],
 'ശരിയായ ക്ലാസിൽ\nട്രേഡ്മാർക്ക് ചെയ്യുക', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യുമ്പോൾ ക്ലാസുകളും സമയപരിധികളും വളരെ പ്രധാനമാണ്. ഈ വിവരങ്ങൾ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things to check before filing a trademark for your business in Kerala. Send this to a friend starting a business.',
 cap_mg='Trademark file cheyumbol classukalum samayaparadhikalum valiya pradhanyamulla karyamanu. Ithupole business cheyyunna kootukarkku anuppu.')

