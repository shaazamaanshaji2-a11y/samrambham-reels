# insta: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd008', 'shop_owner', 'B', 'shop', 'രാത്രി വന്ന ഡിഎംസ്\u200cക്ക് റിപ്ലൈ?', [('A', 'wide', 'സുരേഷേ, രാത്രി വീട്ടിലെത്തിയപ്പോൾ കണ്ട ഡിഎംസ്\u200cക്ക് റിപ്ലൈ ചെയ്യാൻ സമയം ഇല്ല.'), ('V', 'V', 'ബിനൂ, എങ്കിൽ ആ ഡിഎംസ്\u200cക്ക് ഉടൻ തന്നെ റിപ്ലൈ വരണോ?'), ('A', 'A', 'ഓഫീഷ്യൽ എപിഐ ഉപയോഗിച്ച് നിശ്ചയിച്ച വാക്കുകൾക്ക് ഓട്ടോമറ്റിക് റിപ്ലൈ ക്രമീകരിക്കാം.'), ('V', 'wide', 'രാത്രിയായാലും കസ്റ്റമർക്ക് ഉടൻ ഉത്തരം ലഭിക്കും.')],
 'നിങ്ങളുടെ ഷോപ്പിന്\nഇത് വേണോ?', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷൻ ഉപയോഗിച്ച് ഡിഎംസ്\u200cക്ക് ഓട്ടോമറ്റിക് റിപ്ലൈ നൽകാം. ഇത് മെറ്റാവിന്റെ ഓഫീഷ്യൽ എപിഐ വഴി മാത്രമേ സുരക്ഷിതമാകൂ. നിങ്ങളുടെ ബിസിനസ്സിന് ഇത് അനുയോജ്യമാണോ?',
 cap_en="Use Instagram automation for auto DM replies. Only Meta's official API is safe. Is this suitable for your business?",
 cap_mg='Instagram automation use chethu DM ku auto reply thandam. Meta official API only safe. Ninge business ku idu anujojyamano?')

duo('igd009', 'clinic', 'B', 'office', 'ഡിഎം ലിമിറ്റ് 24 മണിക്കൂർ മാത്രം.', [('A', 'wide', 'രാഹുലേ, കസ്റ്റമർ ഡിഎം അയച്ചതിന് ശേഷം 24 മണിക്കൂറിനുള്ളിൽ മാത്രം ഓട്ടോമറ്റിക് റിപ്ലൈ അനുവദിക്കും.'), ('V', 'V', 'നേഹേ, അതുകൊണ്ട് സമയം കളയാൻ പറ്റില്ലേ?'), ('A', 'A', 'പ്രൊഫഷണൽ അക്കൗണ്ടിൽ കമ്മന്റ് ചെയ്തവർക്ക് 24 മണിക്കൂർ ഇൻഡേശ്\u200cൽ ഡിഎം അയക്കാം.'), ('V', 'wide', 'ഇത് മിസ്സ് ചെയ്താൽ ഓട്ടോമേഷൻ പെർമിഷൻ ഇല്ലാതെ പോകും.')],
 'ഈ ലിമിറ്റ് മനസ്സിലാക്കി\nക്രമീകരിക്കണമെന്ന്.\nഈ വീഡിയോ ക്ലിനിക്ക്\nമാലീകർക്ക് അയയ്ക്കൂ.', topics.CTAS['insta'][0], theme='new',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഡിഎം ഓട്ടോമേഷനിൽ 24 മണിക്കൂർ ലിമിറ്റ് ഉണ്ട്. കമ്മന്റ് ചെയ്തവർക്ക് ഈ സമയത്തിനുള്ളിൽ മാത്രം ഡിഎം അയക്കാം. നിങ്ങൾക്ക് ഇത് അറിയാമായിരുന്നുവോ?',
 cap_en='Instagram DM automation has a 24-hour limit. You can DM only within this window after a comment. Did you know this?',
 cap_mg='Instagram DM automation ku 24 hour limit undu. Comment chethevaru ee time-indeshdum maaram DM ayakkam. Ningu idu ariyamyirundo?')

duo('igd010', 'coach', 'A', 'home', 'കമ്മന്റ് ചെയ്തവരെ ഡിഎം ചെയ്യാം.', [('A', 'wide', 'അരുണേ, എന്റെ വർഗ്ഗം കമ്മന്റ് ചെയ്തവർക്ക് ഡിഎം അയയ്ക്കാനാണ് സമയം.'), ('V', 'V', 'സ്നേഹേ, എല്ലാവർക്കും ഓരോരുത്തരായി ഡിഎം അയക്കേണ്ടിയില്ലേ?'), ('A', 'A', 'ഓഫീഷ്യൽ എപിഐ ഉപയോഗിച്ച് കമ്മന്റ് ചെയ്തവർക്ക് ഓട്ടോമറ്റിക് ഡിഎം അയക്കാം.'), ('V', 'wide', 'സമയം ലാഭിക്കാനും മിസ്സ് ചെയ്യാതിരിക്കാനും ഇത് ഉപയോഗിക്കാം.')],
 'നിങ്ങളുടെ ഓൺലൈൻ\nബിസിനസിന് ഇത്\nഉപയോഗിക്കണമോ?', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാം കമ്മന്റ് ചെയ്തവർക്ക് ഓട്ടോമറ്റിക് ഡിഎം അയയ്ക്കാൻ ഓഫീഷ്യൽ എപിഐ ഉപയോഗിക്കാം. ഇത് സമയം ലാഭിക്കും. നിങ്ങളുടെ ബിസിനസ്സിന് ഇത് അനുയോജ്യമാണോ?',
 cap_en='Use official API to auto DM Instagram commenters. It saves time. Is this suitable for your business?',
 cap_mg='Instagram comment chethevaru ku auto DM ayikkunna official API use cheyyam. Idhu time save cheyyum. Ninge business ku idu anujojyamano?')

duo('igd011', 'restaurant', 'B', 'cafe', 'ബോട്ട് ഉപയോഗിക്കുന്നത് അപകടമാണോ?', [('A', 'wide', 'റോഷാ, ഫോളോവേഴ്സ് വർദ്ധിപ്പിക്കാൻ ബോട്ട് ഉപയോഗിക്കുന്നത് സുരക്ഷിതമാണോ?'), ('V', 'V', 'ആൽവിനേ, അത് അക്കൗണ്ട് ബാൻ ചെയ്യാൻ കാരണമാകില്ലേ?'), ('A', 'A', 'ഔദ്യോഗികമല്ലാത്ത ബോട്ടുകൾ ഇൻസ്റ്റഗ്രാമിന്റെ നിയമങ്ങൾ ലംഘിക്കുന്നു, അക്കൗണ്ട് പോകാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'ഓഫീഷ്യൽ എപിഐ മാത്രം ഉപയോഗിക്കുക, സുരക്ഷിതമാകും.')],
 'നിങ്ങളുടെ അക്കൗണ്ട്\nസുരക്ഷിതമാക്കാൻ\nഈ വീഡിയോ അയയ്ക്കൂ.', topics.CTAS['insta'][0], theme='faq',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഓട്ടോമേഷനിൽ ഔദ്യോഗികമല്ലാത്ത ബോട്ടുകൾ ഉപയോഗിക്കരുത്. അക്കൗണ്ട് ബാൻ ചെയ്യാൻ സാധ്യതയുണ്ട്. ഓഫീഷ്യൽ എപിഐ മാത്രം ഉപയോഗിക്കുക. നിങ്ങൾക്ക് ഇത് അറിയാമായിരുന്നുവോ?',
 cap_en="Don't use unofficial bots for Instagram automation. Risk of account ban. Use only official API. Did you know this?",
 cap_mg='Instagram automation ku unofficial bots use cheyyanadu. Account ban risk. Only official API use cheyyu. Ningu idu ariyamyirundo?')

duo('igd013', 'shop_owner', 'A', 'hotellobby', 'പിൻഡ്ഡ് പോസ്റ്റിൽ ഡിഎം ലിങ്ക്?', [('A', 'wide', 'ജെയ്സൺ, പിൻഡ്ഡ് പോസ്റ്റിൽ ക്ലിക്ക് ചെയ്താൽ ഡിഎം വരണോ?'), ('V', 'V', 'നീതൂ, അത് എങ്ങനെ ക്രമീകരിക്കാം?'), ('A', 'A', 'കമ്മന്റ് ചെയ്തവർക്ക് 24 മണിക്കൂർ ഇൻഡേശ്\u200cൽ ഡിഎം അയക്കാം, പിൻഡ്ഡ് പോസ്റ്റിൽ ലിങ്ക് ഇല്ലാതെ.'), ('V', 'wide', 'കമ്മന്റ് ചെയ്യ പറഞ്ഞ് ഡിഎം വരാൻ ക്രമീകരിക്കാം.')],
 'ഈ ട്രിക്ക് നിങ്ങളുടെ\nഷോപ്പിന്\nഅനുയോജ്യമാണോ?', topics.CTAS['insta'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റഗ്രാം കമ്മന്റ് ചെയ്തവർക്ക് ഡിഎം അയയ്ക്കാൻ 24 മണിക്കൂർ കവാടം ഉണ്ട്. കമ്മന്റ് ചെയ്യ പറഞ്ഞ് ഡിഎം വരാൻ ക്രമീകരിക്കാം. നിങ്ങൾക്ക് ഇത് അറിയാമായിരുന്നുവോ?',
 cap_en='Instagram commenters get a 24-hour window for DM. Configure to reply via keyword. Did you know this?',
 cap_mg='Instagram comment chethevaru ku DM ku 24 hour window undu. Keyword vechu DM varundunnu configure cheyyam. Ningu idu ariyamyirundo?')

duo('igt014', 'clinic', 'B', 'classroom', '3 കാര്യം: ഡിഎം ഓട്ടോമേഷൻ.', [('A', 'wide', 'ആദർശേ, ഡിഎം ഓട്ടോമേഷൻ ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കണം.'), ('V', 'V', 'നിമ്മീ, ഏതൊക്കെ കാര്യം?'), ('A', 'A', 'ഒന്ന്: പ്രൊഫഷണൽ അക്കൗണ്ട്, രണ്ട്: 24 മണിക്കൂർ ലിമിറ്റ്, മൂന്ന്: ഓഫീഷ്യൽ എപിഐ മാത്രം.'), ('V', 'wide', 'ഇവ ലംഘിച്ചാൽ അക്കൗണ്ട് സേഫ് അല്ല.')],
 'ഈ 3 കാര്യം\nഅറിയാവുന്നവർക്ക്\nഇത് എളുപ്പമാണ്.', topics.CTAS['insta'][0], theme='tip',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഡിഎം ഓട്ടോമേഷൻ ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കുക. പ്രൊഫഷണൽ അക്കൗണ്ട്, 24 മണിക്കൂർ ലിമിറ്റ്, ഓഫീഷ്യൽ എപിഐ. നിങ്ങൾക്ക് ഇത് അറിയാമായിരുന്നുവോ?',
 cap_en='Check 3 things for Instagram DM automation. Pro account, 24-hour limit, official API. Did you know this?',
 cap_mg='Instagram DM automation cheyyumbol 3 karyam shradhicchu. Pro account, 24-hour limit, official API. Ningu idu ariyamyirundo?')

