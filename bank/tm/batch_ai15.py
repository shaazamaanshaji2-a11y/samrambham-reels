# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd039', 'copied_brand', 'B', 'shop', 'ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'സുരേഷേ, എന്റെ കടയുടെ പേര് വേറെ ഒരാൾ അതുപോലെ ഉപയോഗിക്കുന്നു.'), ('V', 'V', 'ബിനൂ, കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് മാത്രം ബ്രാൻഡ് സുരക്ഷിതമാകില്ല.'), ('A', 'A', 'പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷനാണ് നിയമപരമായ പരിഹാരം നൽകുന്നത്.'), ('V', 'V', 'അപേക്ഷ നൽകിയാൽ തന്നെ ടിഎം ചിഹ്നം ഉപയോഗിച്ച് തുടങ്ങാം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ അപേക്ഷ നൽകാം.')],
 'പേര് സംരക്ഷിക്കാൻ\nട്രേഡ്മാർക്ക് വേണം', topics.CTAS['tm'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ ബ്രാൻഡ് പേര് വേറെ ആരെങ്കിലും ഉപയോഗിക്കുന്നുണ്ടോ? കമ്പനി രജിസ്ട്രേഷൻ മാത്രം പോരാ, ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ എന്ത് ചെയ്യണം എന്ന് അറിയാമോ? ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is someone using your brand name? Company registration is not enough to protect your brand. Send this to a business friend.',
 cap_mg='Ningalude brand peru vere arelum upayogikkunundo? Company registration mathram pora. Indu ee vivaram business cheyyuna koottukarkku ayachu kodukku.')

duo('tmd040', 'd2c_brand', 'A', 'office', 'ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, ബ്രാൻഡിന്റെ കൂടെ ടിഎമ്മും ആറും എപ്പോഴാണ് ഇടുന്നത്?'), ('V', 'V', 'നേഹേ, അപേക്ഷ നൽകിയ ഉടൻ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് ആർ ചിഹ്നം ഇടാൻ പറ്റുക?'), ('V', 'wide', 'സൂചിപ്പിക്കുന്നത് രജിസ്ട്രേഷൻ പൂർത്തിയായതിന് ശേഷമാണ്.'), ('V', 'V', 'അത് ട്രേഡ്മാർക്ക് ഓഫീസിൽ നിന്നുള്ള അംഗീകാരത്തിന് ശേഷമാണ്.'), ('A', 'wide', 'ഇത് മനസ്സിലാക്കാൻ വളരെ എളുപ്പമായിരുന്നു.')],
 'രജിസ്ട്രേഷന് ശേഷം\nആർ ചിഹ്നം ഇടാം', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിലുള്ള വ്യത്യാസം എന്താണെന്ന് അറിയാമോ? തെറ്റായ രീതിയിൽ ചിഹ്നങ്ങൾ ഉപയോഗിക്കുന്നത് നിയമപരമായി പ്രശ്നമാകും. ഈ വിവരം പുതിയ ബ്രാൻഡ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know the difference between TM and R symbols? Using them incorrectly can cause legal issues. Send this to a friend starting a brand.',
 cap_mg='TM chihnavum R chihnavum thammilulla vyathyasam entannu ariyamoo? Ee vivaram puthiya brand thudanguna koottukarkku ayachu kodukku.')

duo('tmt041', 'food_brand', 'B', 'cafe', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന്\nമുമ്പ് നോക്കേണ്ടത്', [('A', 'wide', 'റോഷാ, ട്രേഡ്മാർക്ക് അപേക്ഷ നൽകും മുൻപ് എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം നിങ്ങളുടെ ബിസിനസ് വിഭാഗം കൃത്യമായി കണ്ടെത്തുക.'), ('A', 'A', 'എത്ര വിഭാഗങ്ങൾ ഇതിൽ ഉണ്ട്?'), ('V', 'wide', 'ആകെ നാൽപ്പത്തിയഞ്ച് ക്ലാസുകൾ ഇതിൽ ലഭ്യമാണ്.'), ('V', 'V', 'നിങ്ങൾ വ്യാപാരം ചെയ്യുന്ന ക്ലാസിൽ വേണം അപേക്ഷിക്കാൻ.'), ('A', 'wide', 'ഇനി മുതൽ ഞാൻ ഇത് ശ്രദ്ധിക്കാം.')],
 'ശരിയായ ക്ലാസിൽ\nഅപേക്ഷ നൽകുക', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷ നൽകും മുൻപ് ക്ലാസുകൾ ഏതൊക്കെ എന്ന് നോക്കണം. ശരിയായ വിഭാഗത്തിൽ അപേക്ഷിച്ചില്ലെങ്കിൽ എതിർപ്പുകൾ വരാം. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check the classes before filing for a trademark. Applying in the wrong class can lead to objections. Send this to a business friend.',
 cap_mg='Trademark abpeksha nalkum munpu classes ethokke ennu nokkanam. Ee vivaram business cheyyuna koottukarkku ayachu kodukku.')

