# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd033', 'food_brand', 'A', 'shop', 'ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'സുരേഷേ, ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്ത് വ്യത്യാസം?'), ('V', 'V', 'ബിനൂ, അപേക്ഷ നൽകിയാൽ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('A', 'A', 'രജിസ്ട്രേഷൻ കിട്ടിയാലോ?'), ('V', 'wide', 'രജിസ്ട്രേഷൻ പൂർത്തിയായാൽ മാത്രമേ ആർ ചിഹ്നം ഇടാൻ പാടൂ.'), ('V', 'V', 'നാലдцать അഞ്ച് ക്ലാസുകളിൽ ആയാണ് ഇത് രജിസ്റ്റർ ചെയ്യുന്നത്.'), ('A', 'A', 'ശരി, ഇത് മനസ്സിലാക്കി വെക്കണം.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ ശ്രദ്ധിക്കാം.')],
 'ചിഹ്നങ്ങൾ ശ്രദ്ധിക്കുക\nനിയമം അറിയുക', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് ചിഹ്നങ്ങൾ ഉപയോഗിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know the difference between TM and R symbols for your brand. Send this to your business partner.',
 cap_mg='Trademark chihnangal upayogikkumbol shradhikkenda karyangal. Ee vivaram ningalude business kootukkaranu ayachu kodukku.')

duo('tmd034', 'salon_clinic', 'B', 'office', 'ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് മാത്രം ബ്രാൻഡ് സുരക്ഷിതമാകില്ല.'), ('A', 'A', 'പിന്നെ എന്താണ് വഴി?'), ('V', 'wide', 'ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ അപേക്ഷ നൽകുകയാണ് വേണ്ടത്.'), ('V', 'V', 'നമ്മുടെ ബിസിനസ് വ്യാപാര വിഭാഗത്തിന് അനുയോജ്യമായ ക്ലാസിലാണ് അപേക്ഷിക്കേണ്ടത്.'), ('A', 'A', 'അത് വളരെ പ്രധാനപ്പെട്ട കാര്യമാണല്ലോ.'), ('A', 'wide', 'ഇനി മുതൽ ഞാൻ ഇത് നോക്കാം.')],
 'ബ്രാൻഡ് പേര് സംരക്ഷിക്കുക\nശരിയായ വഴി നോക്കുക', topics.CTAS['tm'][0], theme='crm',
 cap_ml='സ്വന്തം ബ്രാൻഡ് പേര് മറ്റാരെങ്കിലും ഉപയോഗിച്ചാൽ ചെയ്യേണ്ടത്. ഈ വിവരം പുതിയ സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to do if someone copies your brand name. Send this to a friend starting a new shop.',
 cap_mg='Swantham brand peru mattarengilum upayogichal cheyyendathu. Ee vivaram puthiya samrambham thudangunna kootukkaranu ayachu kodukku.')

duo('tmt035', 'd2c_brand', 'A', 'home', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന്\nമുമ്പ് നോക്കേണ്ടത്', [('A', 'wide', 'അരുണേ, 3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന് മുമ്പ് നോക്കേണ്ടത്'), ('V', 'V', 'സ്നേഹേ, ആദ്യം നമ്മുടെ വ്യാപാര വിഭാഗം ഏതാണെന്ന് കണ്ടെത്തണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'നാലдцать അഞ്ച് ക്ലാസുകളിൽ সঠিক ആയത് തിരഞ്ഞെടുക്കുക.'), ('V', 'V', 'അപേക്ഷ നൽകിയാൽ മുപ്പത് ദിവസത്തിനകം എതിർപ്പ് വന്നാൽ മറുപടി നൽകണം.'), ('A', 'A', 'പത്ത് വർഷം അല്ലേ ഇതിന്റെ കാലാവധി?'), ('A', 'wide', 'ഇത് കൃത്യമായി പാലിക്കണം.')],
 'ശരിയായ ക്ലാസ് തിരഞ്ഞെടുക്കുക\nപത്ത് വർഷം കാലാവധി', topics.CTAS['tm'][0], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷ നൽകും മുൻപ് അറിയേണ്ട പ്രധാന കാര്യങ്ങൾ. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things to check before filing a trademark. Send this to your business friend.',
 cap_mg='Trademark abpeksha nalkum munpu ariyenda pradhana karyangal. Ee vivaram business cheyyunna kootukkaranu ayachu kodukku.')

