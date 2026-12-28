# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd051', 'd2c_brand', 'A', 'office', 'കമ്പനി രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ ബ്രാൻഡ്\nപേര് സുരക്ഷിതമാണോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനി പേര് കിട്ടിയല്ലോ, പിന്നെ എന്തിനാ ട്രേഡ്മാർക്ക്?'), ('V', 'V', 'നേഹേ, അതൊരു തെറ്റായ ധാരണയാണ്, കമ്പനി രജിസ്ട്രേഷനും ബ്രാൻഡും രണ്ടാണ്.'), ('A', 'A', 'അപ്പോൾ കമ്പനി പേര് മാത്രം പോരെ?'), ('V', 'wide', 'പോര, കമ്പനി പേര് അംഗീകരിച്ചതുകൊണ്ട് മാത്രം ആ ബ്രാൻഡ് സുരക്ഷിതമാകില്ല.'), ('V', 'V', 'ട്രേഡ് മാർക്ക് രജിസ്ട്രിയിൽ അപേക്ഷ നൽകി സ്വന്തമാക്കണം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ഇതിനായി അപേക്ഷ നൽകാം.')],
 'കമ്പനി പേര് വേറെ,\nബ്രാൻഡ് പേര് വേറെ.', topics.CTAS['tm'][1], theme='crm',
 cap_ml='കമ്പനി രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിലും ബ്രാൻഡ് പേര് സുരക്ഷിതമാകണമെന്നില്ല. ട്രേഡ്മാർക്ക് നിയമങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Company registration does not mean your brand name is fully protected. Learn how trademark works. Send this to your business friends.',
 cap_mg='Company registration undengilum brand name safe alla. Trademark rights ariyuka. Ee vivaram business friendsinu send cheyyu.')

duo('tmd052', 'food_brand', 'B', 'shop', 'എന്റെ ബ്രാൻഡ് പേര് വേറെ ആരോ\nഉപയോഗിക്കുന്നു', [('A', 'wide', 'സുരേഷേ, ഞാൻ ഉപയോഗിക്കുന്ന ബ്രാൻഡ് പേര് വേറെ ഒരാൾ ഉപയോഗിക്കുന്നു.'), ('V', 'V', 'ബിനൂ, നിങ്ങൾ ട്രേഡ്മാർക്ക് ഓഫീസിൽ അപേക്ഷ നൽകിയിട്ടുണ്ടോ?'), ('A', 'A', 'இல்லை, ഞാൻ ഇതുവരെ നൽകിയിട്ടില്ല.'), ('V', 'wide', 'അപേക്ഷ നൽകിയാൽ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('V', 'V', 'രജിസ്ട്രേഷൻ കിട്ടിയാൽ മാത്രമേ ആർ ചിഹ്നം ഉപയോഗിക്കാൻ പറ്റൂ.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ അപേക്ഷ നൽകേണ്ടതുണ്ട്.')],
 'ആർ ചിഹ്നത്തിന്\nരജിസ്ട്രേഷൻ വേണം.', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ബ്രാൻഡ് പേര് വേറെ ഒരാൾ ഉപയോഗിക്കുന്നുണ്ടെങ്കിൽ എന്ത് ചെയ്യണം? ട്രേഡ്മാർക്ക് നിയമങ്ങൾ മനസ്സിലാക്കുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to do if someone uses your brand name? Understand trademark rules. Send this to your business friends.',
 cap_mg='Brand name vere oral upayogichal enthu cheyyanam? Trademark rules manassilakkuka. Ee vivaram business friendsinu send cheyyu.')

duo('tmt053', 'salon_clinic', 'B', 'cafe', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന്\nമുമ്പ് നോക്കേണ്ടത്', [('A', 'wide', 'റോഷാ, ട്രേഡ്മാർക്ക് എടുക്കുന്നതിന് മുമ്പ് എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം നിങ്ങളുടെ ബിസിനസ് ഏത് ക്ലാസിൽ വരുമെന്ന് നോക്കണം.'), ('A', 'A', 'ക്ലാസ് എന്ന് വെച്ചാൽ എന്താണ്?'), ('V', 'wide', 'വ്യാപാരത്തിനായി നിശ്ചയിച്ച നാൽപ്പത്തിയഞ്ച് ക്ലാസുകൾ ഉണ്ട്.'), ('V', 'V', 'അതിൽ ശരിയായ ക്ലാസ് കണ്ടെത്തി വേണം അപേക്ഷിക്കാൻ.'), ('A', 'wide', 'ഇത് വളരെ പ്രധാനപ്പെട്ട ഒരു വിവരമാണല്ലോ.')],
 'ശരിയായ ക്ലാസിൽ\nവേണം അപേക്ഷിക്കാൻ.', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന് മുമ്പ് അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three things to check before applying for a trademark. Send this to your business friends.',
 cap_mg='Trademark cheyyunnathinu munpu arinjirikkenda three karyangal. Ee vivaram business friendsinu send cheyyu.')

