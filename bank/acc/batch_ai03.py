# acc: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd007', 'new_company_acc', 'A', 'gulfoffice', 'പഴയ ജിഎസ്ടി റിട്ടേൺ ഇപ്പോൾ ഫയൽ\nചെയ്യാമോ?', [('A', 'wide', 'ആസിഫേ, എന്റെ സഹോദരൻ ഖത്തറിൽ ബിസിനസ് തുടങ്ങുന്നു, പഴയ ജിഎസ്ടി ഫയൽ ചെയ്യാൻ ആലോചിക്കുന്നു.'), ('V', 'V', 'ഷഹാനേ, പോർട്ടൽ മൂന്ന് വർഷം കഴിഞ്ഞാൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും, പക്ഷേ ഇപ്പോൾ തിരുത്താം.'), ('A', 'A', 'എന്തു ചെയ്യണം?'), ('V', 'wide', 'ജിഎസ്ടി-1A വഴി പഴയ ഡാറ്റ തിരുത്തി, ജിഎസ്ടി-3B സമർപ്പിക്കുക.'), ('V', 'V', 'ഇത് ചെയ്യാതെ 3 വർഷം കഴിഞ്ഞാൽ, പോർട്ടൽ ആ റിട്ടേൺ അനുവദിക്കില്ല.'), ('A', 'wide', 'അപ്പോൾ ഞാൻ ഉടൻ അത് ചെയ്യാം, നന്ദി!')],
 'ഖത്തർ ബിസിനസ് തുടങ്ങുന്ന സഹോദരന്\nഇത് അയക്കൂ', topics.CTAS['acc'][1], theme='new',
 cap_ml='ലൈസൻസ്, ജിഎസ്ടി, ഗൾഫ് ബിസിനസ് തുടങ്ങിയവയുടെ കാര്യങ്ങൾ അറിയുക. പഴയ റിട്ടേൺ തിരുത്തുന്നത് നിങ്ങളുടെ കമ്പനി നിലനിർത്താൻ സഹായിക്കും. ഈ വിവരം നിങ്ങളുടെ സഹോദരന് അയയ്ക്കാമോ?',
 cap_en='License, GST, learn about Gulf business matters. Correcting old returns helps keep your company alive. Can you send this info to your brother?',
 cap_mg='License, GST, Gulf business kurichu ariyuka. Old return correct cheyyunnathu company alive aakkan sahayikkum. Ee info ningalude brotherine send cheyyamo?')

duo('act008', 'freelancer_itr', 'A', 'home', '3 കാര്യങ്ങൾ: ഫ്രീലാൻസർ ഐറ്റിആർ', [('A', 'wide', 'അരുണേ, ഞാൻ ഫ്രീലാൻസ് ചെയ്യുന്നു, ഐറ്റിആർ എങ്ങനെ ഫയൽ ചെയ്യാം?'), ('V', 'V', 'സ്നേഹേ, പ്രഥമം, ബാങ്ക് സ്റ്റേറ്റ്മെന്റ്, ഇൻവോയ്സ്, പേയ്മെന്റ് സ്ലിപ്പുകൾ ശേഖരിക്കുക.'), ('A', 'A', 'പിന്നെ?'), ('V', 'wide', 'ഈ രേഖകൾ ഇ-ഫയൽ പോർട്ടലിൽ അപ്ലോഡ് ചെയ്ത്, പ്രെഫർഡ് ഫോർം തിരഞ്ഞെടുക്കുക.'), ('V', 'V', 'വർഷം അവസാനത്തേക്കുള്ള എല്ലാ വരുമാനം ഉൾപ്പെടുത്തണം, അല്ലെങ്കിൽ തിരുത്തൽ ആവശ്യമാകും.'), ('A', 'wide', 'ഇപ്പോൾ ഞാൻ എല്ലാ കാഗിതങ്ങളും തയാറാക്കുന്നു.')],
 'ഫ്രീലാൻസർ ഐറ്റിആർ, സുരക്ഷിതം\nഇപ്പൊൾ തുടങ്ങൂ', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ലൈസൻസ്, ജിഎസ്ടി, ഫ്രീലാൻസ് എന്നിവയുടെ നിയമം അറിയുക. ഐറ്റിആർ ഫയൽ ചെയ്യാൻ ആവശ്യമായ രേഖകൾ ഇതാണ്. ഈ ടിപ്സ് നിങ്ങളുടെ സുഹൃത്തിന് അയയ്ക്കാമോ?',
 cap_en='License, GST, know the freelance rules. These are the documents needed to file ITR. Can you share this tip with a friend?',
 cap_mg='License, GST, freelance rules ariyuka. ITR file cheyyan documents ivide. Ee tip ningalude friendine send cheyyamo?')

