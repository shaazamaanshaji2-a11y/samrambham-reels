# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd042', 'copied_brand', 'A', 'shop', 'ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'സുരേഷേ, എന്റെ കടയുടെ പേര് വേറെ ഒരാൾ ഉപയോഗിക്കുന്നു.'), ('V', 'V', 'ബിനൂ, കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് ബ്രാൻഡ് സുരക്ഷിതമല്ല.'), ('A', 'A', 'പിന്നെ ഇത് തടയാൻ എന്താണ് വഴി?'), ('V', 'wide', 'ട്രേഡ് മാർക്ക് രജിസ്ട്രിയിൽ അപേക്ഷ നൽകണം.'), ('V', 'V', 'നാൽപ്പത്തഞ്ച് ക്ലാസുകളിൽ നിങ്ങളുടെത് തിരഞ്ഞെടുക്കണം.'), ('A', 'wide', 'ഞാൻ ഉടനെ തന്നെ ഇതിന് അപേക്ഷിക്കാം.')],
 'പേര് സംരക്ഷിക്കാൻ\nഉടൻ ചെയ്യൂ', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ബ്രാൻഡ് പേര് വേറെ ആരെങ്കിലും എടുത്താൽ എന്ത് ചെയ്യും? ട്രേഡ്മാർക്ക് വഴി ഇത് എങ്ങനെ തടയാം എന്ന് നോക്കാം. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to do if someone copies your business name? Protect your brand using trademarks. Send this useful tip to your business friend.',
 cap_mg='Brand peru vere arelкоменду eduthal എന്ത് ചെയ്യും? Send this to your business friend.')

duo('tmd043', 'food_brand', 'A', 'cafe', 'ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'റോഷാ, ഈ ലോഗോയ്ക്ക് താഴെ ടിഎം എന്ന് കണ്ടു.'), ('V', 'V', 'ആൽവിനേ, അപേക്ഷ നൽകിയ ഉടൻ ടിഎം ചിഹ്നം ഉപയോഗിക്കാം.'), ('A', 'A', 'പിന്നെ ആർ ചിഹ്നം എപ്പോഴാണ് ഇടുന്നത്?'), ('V', 'wide', 'രജിസ്ട്രേഷൻ പൂർത്തിയായാൽ മാത്രമേ അത് നടക്കൂ.'), ('V', 'V', 'പത്ത് വർഷമാണ് ഇതിന്റെ കാലാവധി വരുന്നത്.'), ('A', 'wide', 'ഇത് ഞാൻ കൃത്യമായി മനസ്സിലാക്കി വെക്കാം.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nമാത്രം ചെയ്യൂ', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? ഇത് എപ്പോൾ ഉപയോഗിക്കണം എന്ന് അറിയാമോ? ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What is the difference between TM and R symbols? Know when to use them. Send this to your business friend.',
 cap_mg='TM symbolum R symbolum thammilulla vyathyasam enthannu ariyamo? Send this to your business friend.')

duo('tmt044', 'salon_clinic', 'A', 'office', '3 കാര്യം: ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന്\nമുമ്പ് നോക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, ട്രേഡ്മാർക്കിന് അപേക്ഷിക്കുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'നേഹേ, ശരിയായ ക്ലാസ് തിരഞ്ഞെടുക്കുകയാണ് ആദ്യ പടി.'), ('A', 'A', 'അതിന് എന്തെങ്കിലും പ്രത്യേക ശ്രദ്ധ വേണോ?'), ('V', 'wide', 'എതിർപ്പ് വന്നാൽ മുപ്പത് ദിവസത്തിനകം മറുപടി നൽകണം.'), ('V', 'V', 'നാല് മാസത്തിനകം എതിർപ്പ് അറിയിക്കാൻ സമയമുണ്ട്.'), ('A', 'wide', 'ഞാൻ ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചു ചെയ്യാം.')],
 'ശരിയായ രീതിയിൽ\nതുടർന്ന് പോകൂ', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന് മുമ്പ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things to check before filing a trademark. Send this useful reel to your business friend.',
 cap_mg='Trademark cheyyunnathinu munpu arinjirikkanulla karyangal. Send this to your business friend.')

