# tm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd007', 'copied_brand', 'B', 'office', 'ബ്രാൻഡ് പേര് വേറെ ഒരാൾ ഉപയോഗിച്ചാൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, എന്റെ ബ്രാൻഡ് പേര് വേറെ ആരോ ഉപയോഗിക്കുന്നതായി കണ്ടു, എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, നിങ്ങൾ ആ പേരിൽ ട്രേഡ്മാർക്ക് എടുത്തിട്ടുണ്ടോ എന്ന് ആദ്യം നോക്കണം.'), ('A', 'A', 'കമ്പനി രജിസ്ട്രേഷൻ ഉള്ളത് കൊണ്ട് ആ പേര് എനിക്ക് സ്വന്തമല്ലേ?'), ('V', 'wide', 'അല്ല, കമ്പനി പേര് കിട്ടിയത് കൊണ്ട് മാത്രം ബ്രാൻഡ് പേരിന് സംരക്ഷണം കിട്ടില്ല.'), ('V', 'V', 'ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ രജിസ്റ്റർ ചെയ്താൽ മാത്രമേ നിയമപരമായി തടയാൻ പറ്റു.'), ('A', 'wide', 'എന്നാൽ ഉടനെ തന്നെ ട്രേഡ്മാർക്ക് അപ്ലൈ ചെയ്യാം.')],
 'കമ്പനി പേര് വേറെ\nബ്രാൻഡ് പേര് വേറെ', topics.CTAS['tm'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബ്രാൻഡ് പേര് മറ്റൊരാൾ ഉപയോഗിക്കുന്നത് തടയാൻ ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ അത്യാവശ്യമാണ്. കമ്പനി രജിസ്ട്രേഷൻ മാത്രം ഇതിന് മതിയാവില്ല. സ്വന്തം ബ്രാൻഡ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how trademark registration protects your brand name in Kerala when others try to copy it. Company registration alone is not enough. Send this to a friend starting a business.',
 cap_mg='Ningalude brand pere mattoral upayogikkunnath thadayaan trademark registration aavashyamaanu. Company registration maathram pora. Send this to a friend starting a business.')

duo('tmd008', 'food_brand', 'A', 'cafe', 'ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിലുള്ള\nവ്യത്യാസം അറിയാമോ?', [('A', 'wide', 'റോഷാ, എന്റെ ഫുഡ് ബ്രാൻഡിന് എപ്പോഴാണ് ആർ ചിഹ്നം വെക്കാൻ പറ്റുക?'), ('V', 'V', 'ആൽവിനേ, അപേക്ഷ സമർപ്പിച്ച ഉടൻ പേരിനൊപ്പം ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('A', 'A', 'അപ്പോൾ ആർ ചിഹ്നം എപ്പോഴാണ് ഇടുക?'), ('V', 'wide', 'ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ പൂർത്തിയായി സർട്ടിഫിക്കറ്റ് കിട്ടിയ ശേഷമേ ആർ ചിഹ്നം പാടുള്ളൂ.'), ('V', 'V', 'അതിന് മുമ്പ് ആർ ചിഹ്നം ഉപയോഗിക്കുന്നത് നിയമവിരുദ്ധമാണ്.'), ('A', 'wide', 'ശരിയാണ്, ഇപ്പോൾ കാര്യം വ്യക്തമായി.')],
 'ടിഎം എന്നാൽ അപേക്ഷിച്ചു\nആർ എന്നാൽ രജിസ്റ്റർ ചെയ്തു', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷ നൽകുമ്പോൾ ടിഎം ചിഹ്നവും രജിസ്ട്രേഷൻ കിട്ടിയ ശേഷം ആർ ചിഹ്നവും ഉപയോഗിക്കാം. പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന ആളാണോ? കൂടുതൽ അറിയാൻ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Understand the difference between TM and R symbols for your business in Kerala. Use TM after filing and R only after registration. What trademark doubts do you have?',
 cap_mg='Trademark apeksha nalkumbol TM symbolum registration kittiya sesham R symbolum upayogikkam. Kooduthal ariyaan thazhe comment cheyyu.')

duo('tmt009', 'd2c_brand', 'B', 'shop', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'സുരേഷേ, എന്റെ പുതിയ ബ്രാൻഡ് പേര് ട്രേഡ്മാർക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ബിനൂ, ആദ്യം നിങ്ങളുടെ ബിസിനസ് വരുന്ന ശരിയായ ക്ലാസ് ഏതാണെന്ന് കണ്ടെത്തണം.'), ('A', 'A', 'മൊത്തം എത്ര ക്ലാസുകൾ ഉണ്ട്?'), ('V', 'wide', 'ആകെ 45 ക്ലാസുകൾ ഉണ്ട്. നിങ്ങൾ കച്ചവടം ചെയ്യുന്ന ക്ലാസിൽ വേണം അപ്ലൈ ചെയ്യാൻ.'), ('V', 'V', 'ഗസറ്റിൽ വന്നാൽ 4 മാസത്തിനകം എതിർപ്പുകൾ ഉണ്ടോ എന്നും പരിശോധിക്കും.'), ('A', 'wide', 'എന്നാൽ ശരിയായ ക്ലാസ് നോക്കി തന്നെ അപ്ലൈ ചെയ്യാം.')],
 'കൃത്യമായ ക്ലാസ് തിരഞ്ഞെടുക്കൂ\nബ്രാൻഡ് സുരക്ഷിതമാക്കൂ', topics.CTAS['tm'][0], theme='tip',
 cap_ml='കേരളത്തിൽ ട്രേഡ്മാർക്ക് അപേക്ഷിക്കുമ്പോൾ 45 ക്ലാസുകളിൽ നിന്ന് നിങ്ങളുടെ ബിസിനസിന് അനുയോജ്യമായത് തിരഞ്ഞെടുക്കണം. പത്ത് വർഷമാണ് ഇതിന്റെ കാലാവധി. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Key things to check before trademark registration in Kerala including picking the right class out of 45 classes. Valid for 10 years. Drop your questions below.',
 cap_mg='Kerala-yil trademark apekshikkumbol 45 classukalil ninnu ningalude business-inu anuyojyamayathu thiranjedukkanam. Samsayangal comment cheyyu.')

