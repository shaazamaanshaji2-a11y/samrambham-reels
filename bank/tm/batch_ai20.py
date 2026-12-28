# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd054', 'copied_brand', 'B', 'shop', 'ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'സുരേഷേ, ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ബിനൂ, ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ അപേക്ഷ നൽകാം.'), ('A', 'A', 'അത് എങ്ങനെ സഹായിക്കും?'), ('V', 'wide', 'നമ്മുടെ പേര് മറ്റുള്ളവർ ഉപയോഗിക്കുന്നത് തടയാം.'), ('V', 'V', 'അപേക്ഷ നൽകിയാൽ ഉടൻ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('A', 'wide', 'ഞാൻ ഉടൻ അപേക്ഷ നൽകാം.')],
 'പേര് സംരക്ഷിക്കാൻ\nട്രേഡ്മാർക്ക് വേണം', topics.CTAS['tm'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് പേര് മറ്റാരെങ്കിലും ഉപയോഗിക്കുന്നുണ്ടോ? ട്രേഡ്മാർക്ക് വഴി ഇത് എങ്ങനെ തടയാം എന്ന് നോക്കൂ. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is someone copying your business name? Learn how to protect it using a trademark. Send this to your business friends who need to see this.',
 cap_mg='Ningalude business peru mattharelum upayogikkunnundo? Trademark vazhi ithu engane thadayam ennu nookku. Ee vivaram ningalude business kuttukkarkku ayachu kodukku.')

duo('tmd055', 'food_brand', 'A', 'cafe', 'ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'റോഷാ, ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്ത് വ്യത്യാസം?'), ('V', 'V', 'ആൽവിനേ, അപേക്ഷ നൽകിയ ഉടൻ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് ആർ ചിഹ്നം കിട്ടുക?'), ('V', 'wide', 'രജിസ്ട്രേഷൻ പൂർത്തിയായാൽ മാത്രമേ ആർ ചിഹ്നം കിട്ടൂ.'), ('V', 'V', 'നാൽപത്തിയഞ്ച് ക്ലാസുകളിൽ അനുയോജ്യമായതിൽ വേണം അപേക്ഷിക്കാൻ.'), ('A', 'wide', 'ഇത് കൃത്യമായി മനസ്സിലാക്കി ചെയ്യാം.')],
 'രജിസ്ട്രേഷന് ശേഷം\nആർ ചിഹ്നം ഇടാം', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും എപ്പോൾ ഉപയോഗിക്കണം എന്ന് അറിയാമോ? ഈ വ്യത്യാസം മനസ്സിലാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know when to use the TM and R symbols? Understand the difference here. Send this to your business friends who need to see this.',
 cap_mg='TM chihnavum R chihnavum eppol upayogikkanam ennu ariyamo? Ee vyathyasam manasilakkan ithu sahayamakkum. Ee vivaram ningalude business kuttukkarkku ayachu kodukku.')

duo('tmt056', 'salon_clinic', 'A', 'office', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന്\nമുമ്പ് നോക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, 3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന് മുമ്പ് നോക്കേണ്ടത് എന്തൊക്കെയാണ്?'), ('V', 'V', 'നേഹേ, ആദ്യം നമ്മുടെ ബിസിനസ് വിഭാഗം കൃത്യമായി കണ്ടെത്തണം.'), ('A', 'A', 'ക്ലാസുകൾ എങ്ങനെ തിരഞ്ഞെടുക്കും?'), ('V', 'wide', 'മൊത്തം നാൽപത്തിയഞ്ച് ക്ലാസുകൾ ഉണ്ട്, അതിൽ നമ്മുടേത് നോക്കണം.'), ('V', 'V', 'കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് മാത്രം ബ്രാൻഡ് സുരക്ഷിതമാകില്ല.'), ('A', 'wide', 'ഇനി ഇത് നോക്കി മാത്രം ചെയ്യാം.')],
 'ശരിയായ ക്ലാസിൽ\nഅപേക്ഷ നൽകുക', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='What are the key things to check before filing a trademark? Keep these three points in mind. Send this to your business friends who need to see this.',
 cap_mg='Trademark cheyyunnathinu munpu arinjirikkantha pradhana karyangal enthenkilum? Ee moonnu karyangal shraddikku. Ee vivaram ningalude business kuttukkarkku ayachu kodukku.')

