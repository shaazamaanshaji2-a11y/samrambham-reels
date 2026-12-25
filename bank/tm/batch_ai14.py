# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd036', 'copied_brand', 'A', 'shop', 'ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'സുരേഷേ, എന്റെ കടയുടെ പേര് വേറെ ഒരാൾ ഉപയോഗിക്കുന്നു.'), ('V', 'V', 'ബിനൂ, ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ അപേക്ഷ നൽകുകയാണ് ആദ്യം ചെയ്യേണ്ടത്.'), ('A', 'A', 'അത് എന്ത് സഹായിക്കും?'), ('V', 'wide', 'നിങ്ങളുടെ ബ്രാൻഡിന് നിയമപരമായ അവകാശം ലഭിക്കാൻ ഇത് വേണം.'), ('V', 'V', 'കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് മാത്രം ബ്രാൻഡ് സുരക്ഷിതമാകില്ല.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ട്രേഡ്മാർക്ക് ഓഫീസിൽ അപേക്ഷിക്കാം.')],
 'ബ്രാൻഡ് പേര് സംരക്ഷിക്കൂ\nനിയമപരമായ വഴിയിലൂടെ മുന്നോട്ട്\nപോകൂ', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ബിസിനസ് പേര് മറ്റുള്ളവർ എടുത്താൽ എന്ത് ചെയ്യണം? ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ അപേക്ഷ നൽകി ബ്രാൻഡ് സംരക്ഷിക്കൂ. ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to do if someone copies your business name? File in the Trade Marks Registry to secure your brand. Send this to a friend starting a new business.',
 cap_mg='Business peru mattullavar eduthal എന്ത് cheyyanam? Trademark registryyil abhedam nalki brand samrakshikoo.Ee vivaram puthiya business thudangunna suhruthinu ayachu kodukkoo.')

duo('tmd037', 'food_brand', 'A', 'cafe', 'ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'റോഷാ, എന്റെ പുതിയ കഫേയുടെ ലോഗോയിൽ ഏത് ചിഹ്നമാണ് ഇടേണ്ടത്?'), ('V', 'V', 'ആൽവിനേ, അപേക്ഷ നൽകിയ ഉടൻ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് ആർ ചിഹ്നം ഇടാൻ പറ്റുക?'), ('V', 'wide', 'ട്രേഡ്മാർക്ക് പൂർണ്ണമായി രജിസ്റ്റർ ചെയ്തതിനു ശേഷം മാത്രം.'), ('V', 'V', 'നാലдцать അഞ്ച് ക്ലാസുകളിൽ നിങ്ങളുടെ ഉൽപ്പന്നം വരുന്നതിൽ വേണം നൽകാൻ.'), ('A', 'wide', 'ശരി, ഞാൻ അപേക്ഷിച്ച ശേഷം ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.')],
 'ചിഹ്നങ്ങൾ തിരിച്ചറിയൂ\nശരിയായ രീതിയിൽ ഉപയോഗിക്കൂ', topics.CTAS['tm'][0], theme='crm',
 cap_ml='ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? ട്രേഡ്മാർക്ക് അപേക്ഷിച്ചാൽ ടിഎമ്മും രജിസ്ട്രേഷന് ശേഷം ആറും ഉപയോഗിക്കാം. ഈ വിവരം പുതിയ സ്ഥാപനം തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What is the difference between TM and R symbols? Use TM after filing and R only after registration. Send this to a friend starting a new venture.',
 cap_mg='TM chihnavum R chihnavum thammilulla vyathyasam enthannu? Trademark abhedichaal TM um registrationnu sesham R um upayogikaam. Ee vivaram puthiya sthapanam thudangunna suhruthinu ayachu kodukkoo.')

duo('tmt038', 'salon_clinic', 'A', 'office', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന്\nമുമ്പ് നോക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, എന്റെ സലൂണിന്റെ പേര് ട്രേഡ്മാർക്ക് ചെയ്യാൻ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'നേഹേ, ആദ്യം നിലവിലുള്ള പേരുകൾ പരിശോധിക്കുക.'), ('A', 'A', 'പിന്നെ രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'നിങ്ങളുടെ ബിസിനസ് വരുന്ന ക്ലാസ് കൃത്യമായി തിരഞ്ഞെടുക്കണം.'), ('V', 'V', 'ഒബ്ജക്ഷൻ വന്നാൽ മുപ്പത് ദിവസത്തിനകം മറുപടി നൽകേണ്ടതുണ്ട്.'), ('A', 'wide', 'ഇതൊക്കെ ശ്രദ്ധിച്ച് ഉടൻ അപേക്ഷ നൽകാം.')],
 'ശരിയായ ക്ലാസ് തിരഞ്ഞെടുക്കൂ\nബ്രാൻഡ് സുരക്ഷിതമാക്കൂ', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന് മുൻപ് ഏതൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം? ശരിയായ ക്ലാസ് തിരഞ്ഞെടുത്ത് കൃത്യ സമയത്ത് മറുപടി നൽകൂ. ഈ വിവരം പുതിയ സംരംഭം നടത്തുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to check before doing a trademark? Choose the right class and reply on time. Send this to a friend running a new business.',
 cap_mg='Trademark cheyyunnathinu munp ethokke karyangal shraddikkanam? Sariyaya class theranjenduthu krithya samayathu marupadi nalkoo. Ee vivaram puthiya samrambham nadathunna suhruthinu ayachu kodukkoo.')

