# pay: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd001', 'ten_staff', 'B', 'office', 'ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം? ബിസിനസ് ഉടമ\nആശങ്ക', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് ഉടമ: ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?'), ('V', 'V', 'നേഹേ, എസ്\u200cഐസി 10+ ജീവനക്കാർക്ക് ബാധകം; ആദ്യ മാസം മുതൽ തുടങ്ങണം.'), ('A', 'A', 'അതിനർത്ഥം ഏപ്രിലിന് ശേഷം രജിസ്റ്റർ ചെയ്യണമോ?'), ('V', 'wide', 'ഏപ്രിൽ 1 മുതൽ, ഏപ്രിൽ-സെപ്റ്റംബർ, ഒക്ടോബർ-മാർച്ച് രണ്ട് ആറുമാസ കാലയളവുകൾ.'), ('V', 'V', 'ഡെപ്പോസിറ്റ് 15 ദിവസത്തിനകം; രണ്ട് 6-മാസ കാലയളവുകൾ.'), ('A', 'wide', 'ഇപ്പോൾ 10 ജീവനക്കാരുണ്ട്, ഉടൻ രജിസ്റ്റർ ചെയ്യും.')],
 'ESIC രജിസ്ട്രേഷൻ വൈകിക്കരുത്.\nപാലിക്കൂ, പരിശോധന ഒഴിവാക്കൂ.', topics.CTAS['pay'][0], theme='faq',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ ESIC ശ്രദ്ധിക്കണം, GST, FSSAI എന്നിവയോടെ. ESIC രജിസ്ട്രേഷൻ ശരിയായി ചെയ്താൽ ഭാവി സുരക്ഷിതം. നിങ്ങളും ESIC തുടങ്ങണോ?',
 cap_en='When starting a business, ESIC matters, along with GST and FSSAI. Proper ESIC registration safeguards the future. Are you planning to register ESIC?',
 cap_mg='Biz thudangil ESIC shradikkam, GST, FSSAI um. ESIC register cheyyumbo bhaviyil safe. Ningalum ESIC register cheyyunnu?')

duo('pyd002', 'salary_split', 'A', 'shop', 'ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?\nകട ഉടമ ചോദിക്കുന്നു', [('A', 'wide', 'സുരേഷേ, കട ഉടമ: ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?'), ('V', 'V', 'ബിനൂ, വേതനത്തിൽ 50% മേൽ അലവൻസ് ഉൾപ്പെടുന്നുവെങ്കിൽ, പിഎഫ് കണക്കാക്കുന്നു.'), ('A', 'A', 'അത് കൊണ്ട് വേതനം കുറയ്ക്കാമോ?'), ('V', 'wide', 'വേതനം കുറച്ചാലും, അലവൻസുകൾ ചേർന്നതുകൊണ്ട് പിഎഫ് കുറയില്ല.'), ('V', 'V', 'വേതനം വിഭജിക്കുക, പക്ഷേ അലവൻസ് 50% ക്ക് മുകളിൽ വരാതിരിക്കണം.'), ('A', 'wide', 'വേതന ഘടന പുനഃക്രമീകരിക്കാം.')],
 'പിഎഫ് കുറയ്ക്കാൻ അലവൻസുകൾ\nനിയന്ത്രിക്കുക.\nവേതന വിഭജനം ശരിയായി ചെയ്യുക.', topics.CTAS['pay'][1], theme='new',
 cap_ml='കട തുടങ്ങുമ്പോൾ പിഎഫ്, GST, FSSAI എന്നിവ ശ്രദ്ധിക്കുക. അലവൻസ് നിയന്ത്രിച്ച് പിഎഫ് കുറയ്ക്കാം. നിങ്ങൾക്കും പിഎഫ് കുറയ്ക്കാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='When opening a shop, consider PF, GST, FSSAI. Control allowances to reduce PF. Do you want to reduce PF?',
 cap_mg='Shop thudangil PF, GST, FSSAI shradikkuka. Allowances control cheyth PF kurakkam. Ningalum PF kurakkanam?')

duo('pyt003', 'twenty_staff', 'A', 'cafe', 'എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?\nഷോപ്പ് ഉടമ ചോദിക്കുന്നു', [('A', 'wide', 'റോഷാ, ഷോപ്പ് ഉടമ: എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?'), ('V', 'V', 'ആൽവിനേ, 20+ ജീവനക്കാരാണെങ്കിൽ, EPF ബാധകം; ശമ്പളം 25,000 വരെ.'), ('A', 'A', 'അത് അർത്ഥം 25,000 ന് താഴെ വേതനം ആണെങ്കിൽ?'), ('V', 'wide', '25,000 ന് മുകളിൽ ശമ്പളമുള്ളവർക്കും EPF ബാധകം.'), ('V', 'V', 'EPF ആരംഭിക്കാനായി, appointment letter തയ്യാറാക്കണം.'), ('A', 'wide', 'ഇപ്പോൾ 22 ജീവനക്കാരുണ്ട്, EPF രജിസ്റ്റർ ചെയ്യും.')],
 'EPF 20+ ജീവനക്കാർക്ക് നിർബന്ധം.\nശമ്പളം 25,000 വരെ, രജിസ്റ്റർ\nചെയ്യുക.', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ EPF, GST, FSSAI എന്നിവ ശ്രദ്ധിക്കുക. 20+ ജീവനക്കാർക്കുള്ള EPF നിർബന്ധം. നിങ്ങളും EPF രജിസ്റ്റർ ചെയ്യണോ?',
 cap_en='When starting a business, consider EPF, GST, FSSAI. EPF mandatory for 20+ staff. Are you planning to register EPF?',
 cap_mg='Biz thudangil EPF, GST, FSSAI shradikkuka. 20+ staffil EPF mandatory. Ningalum EPF register cheyyunnu?')

