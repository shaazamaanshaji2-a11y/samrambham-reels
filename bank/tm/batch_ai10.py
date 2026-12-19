# tm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd024', 'copied_brand', 'A', 'office', 'കമ്പനി രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ ബ്രാൻഡ്\nപേര് സുരക്ഷിതമാണോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ കമ്പനി പേരിൽ വേറെ ഒരാൾ കട തുടങ്ങി, കേസ് കൊടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, കമ്പനി പേര് അപ്പ്രൂവ് ആയാൽ ബ്രാൻഡ് പേരിന് ലീഗൽ പ്രൊട്ടക്ഷൻ കിട്ടില്ല.'), ('A', 'A', 'അതെന്താ അങ്ങനെ? ഞാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് ആക്കിയതാണല്ലോ.'), ('V', 'wide', 'അത് പേര് രജിസ്ട്രേഷൻ മാത്രം. ബ്രാൻഡ് പേര് സ്വന്തമാക്കാൻ ട്രേഡ്മാർക്ക് തന്നെ വേണം.'), ('V', 'V', 'അതും നിങ്ങളുടെ ബിസിനസ് വരുന്ന കറക്റ്റ് ക്ലാസിൽ രജിസ്റ്റർ ചെയ്യണം.'), ('A', 'wide', 'എന്നാൽ ഉടൻ ട്രേഡ്മാർക്ക് അപേക്ഷ കൊടുക്കാം.')],
 'കമ്പനി പേര് പോരാ\nട്രേഡ്മാർക്ക് വേണം', topics.CTAS['tm'][0], theme='faq',
 cap_ml='കമ്പനി പേര് രജിസ്റ്റർ ചെയ്തതുകൊണ്ട് മാത്രം ബ്രാൻഡ് സുരക്ഷിതമാകില്ല. ട്രേഡ്മാർക്ക് ലൈസൻസ് വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Company registration alone does not protect your brand name. Comment for trademark details. Send this to a friend starting a business.',
 cap_mg='Company registration kondu mathram brand safe aakilla. Trademark kaaryangal ariyan comment cheyyoo. Puthiya business thudangunna koottukaranu ithu ayachu kodukkoo.')

duo('tmd025', 'd2c_brand', 'B', 'cafe', 'ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും എപ്പോൾ\nഉപയോഗിക്കാം?', [('A', 'wide', 'റോഷാ, എന്റെ ലോഗോയിൽ ഇപ്പോ തന്നെ ആർ ചിഹ്നം വെക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ആൽവിനേ, ഇല്ല, രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് കിട്ടിയ ശേഷമേ ആർ ചിഹ്നം വെക്കാവൂ.'), ('A', 'A', 'അപ്പോ അപേക്ഷ കൊടുത്ത ഉടൻ എന്ത് ചിഹ്നമാണ് വെക്കുക?'), ('V', 'wide', 'ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ അപേക്ഷ നൽകിയാൽ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('V', 'V', 'രജിസ്ട്രേഷൻ പൂർത്തിയാകും മുൻപ് ആർ ചിഹ്നം വെക്കുന്നത് തെറ്റാണ്.'), ('A', 'wide', 'അതെയോ, എന്നാൽ തൽക്കാലം ടിഎം മാത്രം വെക്കാം.')],
 'അപേക്ഷിച്ചാൽ ടിഎം\nകിട്ടിയാൽ മാത്രം ആർ', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷിച്ച ഉടൻ ടിഎം ചിഹ്നവും സർട്ടിഫിക്കറ്റ് കിട്ടിയ ശേഷം ആർ ചിഹ്നവും ഉപയോഗിക്കാം. ബ്രാൻഡ് വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ സംശയങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Use TM symbol right after filing and R symbol after full registration. Comment for brand tips. What are your questions?',
 cap_mg='Trademark apply cheythal TM symbol, certificate kittiyal R symbol. Brand kaaryangalkku comment cheyyoo. Ningalude doubt enthanu?')

duo('tmt026', 'food_brand', 'A', 'shop', '3 കാര്യം: ട്രേഡ്മാർക്ക് എടുക്കും മുൻപ്\nഅറിയാൻ', [('A', 'wide', 'സുരേഷേ, ഭക്ഷണ ബ്രാൻഡിന് ട്രേഡ്മാർക്ക് അപേക്ഷിക്കുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ബിനൂ, ആദ്യം നിങ്ങളുടെ ഉൽപ്പന്നം വരുന്ന കറക്റ്റ് ക്ലാസ് കണ്ടെത്തണം.'), ('A', 'A', 'ആകെ എത്ര ക്ലാസുകൾ ഉണ്ട് ഇതിൽ?'), ('V', 'wide', 'ആകെ നാൽപ്പത്തഞ്ച് ക്ലാസുകൾ ഉണ്ട്. അനുയോജ്യമായ ക്ലാസിൽ വേണം അപേക്ഷിക്കാൻ.'), ('V', 'V', 'ജേണലിൽ പ്രസിദ്ധീകരിച്ച് എതിർപ്പുകൾ ഒന്നുമില്ലെന്ന് ഉറപ്പാക്കുകയും വേണം.'), ('A', 'wide', 'മനസ്സിലായി, ക്ലാസ് കൃത്യമായി നോക്കി ചെയ്യാം.')],
 'കറക്റ്റ് ക്ലാസ് നോക്കൂ\nബ്രാൻഡ് സേഫ് ആക്കൂ', topics.CTAS['tm'][0], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷിക്കുമ്പോൾ ശരിയായ ക്ലാസ് തിരഞ്ഞെടുക്കുന്നത് വളരെ പ്രധാനമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Choosing the right class is crucial when applying for a trademark. Comment for details. What is your opinion?',
 cap_mg='Trademark apply cheyyumpol sariyaya class thirenjeduokanam. Kooduthal kaaryangalkku comment cheyyoo. Ningalude abhiprayam enthanu?')

