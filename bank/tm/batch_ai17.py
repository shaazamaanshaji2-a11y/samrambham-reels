# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd045', 'copied_brand', 'B', 'shop', 'ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'സുരേഷേ, എന്റെ കടയുടെ പേര് വേറെ ഒരാൾ കോപ്പി ചെയ്തു.'), ('V', 'V', 'ബിനൂ, ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ അപേക്ഷ നൽകാം.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് ഗുണം?'), ('V', 'wide', 'നാൽപത്തിഅഞ്ച് ക്ലാസുകളിൽ നിങ്ങളുടെ ബിസിനസ് ഉൾപ്പെടുത്താം.'), ('V', 'V', 'കമ്പനി പേര് കിട്ടിയാലും ട്രേഡ്മാർക്ക് തന്നെ വേണം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ അപേക്ഷ നൽകാം.')],
 'പേര് സുരക്ഷിതമാക്കാൻ\nട്രേഡ്മാർക്ക് ചെയ്യൂ', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ബിസിനസ് പേര് വേറെ ഒരാൾ ഉപയോഗിക്കുന്നുണ്ടോ? ട്രേഡ്മാർക്ക് രജിസ്ട്രി വഴി നിങ്ങളുടെ ബ്രാൻഡ് പേര് സംരക്ഷിക്കൂ. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is someone copying your business name? Protect your brand through the Trade Marks Registry. Send this information to your business friend.',
 cap_mg='Business peru vere oral upayogikkunundo? Trademark registry vazhi ningalude brand peru samrakshikoo. ee vivaram ningalude business suhruthinu ayachu kodukoo.')

duo('tmd046', 'food_brand', 'A', 'cafe', 'ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'റോഷാ, ലോാഗോയിൽ ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും കണ്ടു.'), ('V', 'V', 'ആൽവിനേ, അപേക്ഷ നൽകിയ ഉടൻ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് ആർ ചിഹ്നം കിട്ടുക?'), ('V', 'wide', 'പൂർണ്ണമായി രജിസ്ട്രേഷൻ കഴിഞ്ഞാൽ ആർ ചിഹ്നം ഇടാം.'), ('V', 'V', 'ഇത് പത്ത് വർഷത്തേക്ക് ആണ് ലഭിക്കുന്നത്.'), ('A', 'wide', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കണം അല്ലേ.')],
 'വ്യത്യാസം അറിഞ്ഞു\nബ്രാൻഡ് വളർത്തൂ', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? ട്രേഡ്മാർക്ക് നടപടികൾ കൃത്യമായി മനസ്സിലാക്കൂ. പുതിയ സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What is the difference between TM and R symbols? Understand trademark procedures clearly. Send this to friends starting a new venture.',
 cap_mg='TM chihnavum R chihnavum thammilulla vyathyasam enthanu? Trademark nadapatikal krithyamayi manassilakoo. puthiya samrambham thudangunna koottukarkku ithu ayachu kodukoo.')

duo('tmt047', 'd2c_brand', 'B', 'office', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന്\nമുമ്പ് നോക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, ട്രേഡ്മാർക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'നേഹേ, ആദ്യമായി ശരിയായ ക്ലാസ് തിരഞ്ഞെടുക്കണം.'), ('A', 'A', 'എതിർപ്പ് വന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'wide', 'മുപ്പത് ദിവസത്തിനകം മറുപടി നൽകണം.'), ('V', 'V', 'നാല് മാസത്തിനകം ഒപ്പൊസിഷൻ നോക്കാം.'), ('A', 'wide', 'ഞാൻ ഈ കാര്യങ്ങൾ നോക്കി ചെയ്യാം.')],
 'ശരിയായ രീതിയിൽ\nബ്രാൻഡ് രജിസ്റ്റർ ചെയ്യൂ', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷ നൽകുമ്പോൾ അറിയേണ്ട പ്രധാന കാര്യങ്ങൾ. കേരളത്തിലെ സംരംഭകർക്കായി ഈ വിവരം ഷെയർ ചെയ്യൂ. നിങ്ങളുടെ സംരംഭക സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things to know while filing a trademark application. Share this information for entrepreneurs in Kerala. Send this to your entrepreneurial friend.',
 cap_mg='Trademark abpeksha nalkumbol ariyenda pradhana karyangal. keralathile samrambharkayi ee vivaram share cheyoo. ningalude samrambhaka suhruthinu ithu ayachu kodukoo.')

