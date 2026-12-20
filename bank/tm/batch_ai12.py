# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd030', 'food_brand', 'A', 'shop', 'ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'സുരേഷേ, എന്റെ കടയുടെ പേര് വേറൊരാൾ കോപ്പി ചെയ്തു, എന്ത് ചെയ്യും?'), ('V', 'V', 'ബിനൂ, ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ അപേക്ഷ നൽകിയാൽ നിയമപരമായ പരിരക്ഷ കിട്ടും.'), ('A', 'A', 'കമ്പനി പേര് കിട്ടിയാൽ പോരേ?'), ('V', 'wide', 'അതല്ല, കമ്പനി പേര് മാത്രം പോരാ, ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ ഇത് വേണം.'), ('V', 'V', '45 ക്ലാസുകളിൽ നിങ്ങളുടെ ഉൽപ്പന്നം വരുന്നതിൽ വേണം അപേക്ഷിക്കാൻ.'), ('A', 'wide', 'ശരി, ഉടൻ തന്നെ ഇതിനായി അപേക്ഷ നൽകാം.')],
 'ബ്രാൻഡ് പേര് സംരക്ഷിക്കൂ\nനിയമപരമായ വഴി നോക്കൂ', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ ട്രേഡ്മാർക്ക് വഴി എങ്ങനെ തടയാം എന്ന് നോക്കാം. കേരളത്തിലെ സംരംഭകർ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='What to do if someone copies your business name. Important trademark tips for Kerala business owners.',
 cap_mg='Business peru arelumen copy cheythal trademark vazhi engane thadayam ennu nokkam. Kerala business owners ariyandiulla karyangal.')

duo('tmd031', 'd2c_brand', 'A', 'office', 'ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, ഈ ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്താണ് വ്യത്യാസം?'), ('V', 'V', 'നേഹേ, അപേക്ഷ നൽകിയ ഉടൻ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് ആർ ചിഹ്നം കിട്ടുക?'), ('V', 'wide', 'രജിസ്ട്രേഷൻ പൂർത്തിയായാൽ മാത്രമേ ആർ ചിഹ്നം ഇടാൻ പറ്റൂ.'), ('V', 'V', 'അപേക്ഷ നൽകി ഔദ്യോഗികമായി അംഗീകാരം കിട്ടണം.'), ('A', 'wide', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കണം എന്ന് ഇപ്പോൾ മനസ്സിലായി.')],
 'ചിഹ്നങ്ങൾ തിരിച്ചറിയൂ\nശരിയായി ഉപയോഗിക്കൂ', topics.CTAS['tm'][0], theme='crm',
 cap_ml='ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? സംരംഭകർ അറിയേണ്ട പ്രധാന വിവരങ്ങൾ.',
 cap_en='What is the difference between TM and R symbols? Important details for business owners.',
 cap_mg='TM chihnavum R chihnavum thammilulla vyathyasam enthanu? Samrambhakar ariyenda pradhana vivarangal.')

duo('tmt032', 'salon_clinic', 'A', 'cafe', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന്\nമുമ്പ് നോക്കേണ്ടത്', [('A', 'wide', 'റോഷാ, ട്രേഡ്മാർക്ക് എടുക്കുന്നതിന് മുമ്പ് പ്രധാനമായും എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം നിങ്ങളുടെ ബിസിനസ് പേര് മറ്റാരെങ്കിലും എടുത്തിട്ടുണ്ടോ എന്ന് നോക്കണം.'), ('A', 'A', 'പിന്നെ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ഏത് ക്ലാസിലാണ് ഉൽപ്പന്നം വരുന്നത് എന്ന് കൃത്യമായി കണ്ടെത്തണം.'), ('V', 'V', 'ആകെ 45 ക്ലാസുകൾ ഉണ്ട്, ശരിയായത് തിരഞ്ഞെടുക്കണം.'), ('A', 'wide', 'ഇനി മുതൽ ഈ കാര്യങ്ങൾ ഞാൻ തീർച്ചയായും നോക്കാം.')],
 'സ്വന്തം ബ്രാൻഡ്\nസുരക്ഷിതമാക്കൂ', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന് മുമ്പ് നോക്കേണ്ട 3 കാര്യങ്ങൾ. കേരളത്തിലെ ബിസിനസ് ഉടമകൾക്ക് വേണ്ടി.',
 cap_en='3 things to check before applying for a trademark in Kerala.',
 cap_mg='Trademark cheyyunthinu munpu nokkenda 3 karyangal. Kerala business udamakalkku vendi.')

