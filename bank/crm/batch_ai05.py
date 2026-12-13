# crm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd029', 'real_estate', 'A', 'hotellobby', 'സ്റ്റാഫ് മാറുമ്പോൾ പഴയ ലീഡുകൾ പോകുമോ?', [('A', 'wide', 'ജെയ്സൺ, പഴയ ജീവനക്കാർ പോകുമ്പോൾ പുതിയ ആൾക്ക് കാര്യങ്ങൾ അറിയില്ല.'), ('V', 'V', 'നീതൂ, സിആർഎം ഉണ്ടെങ്കിൽ നോട്ട്സുകൾ അതിൽ കാണുമല്ലോ.'), ('A', 'A', 'അതെ, പഴയ എല്ലാ സംഭാഷണങ്ങളും കുറിപ്പുകളും അതിൽ കാണാം.'), ('V', 'wide', 'വർക്ക് തടസ്സമില്ലാതെ മുന്നോട്ട് പോകും.')],
 'നോട്ട്സുകൾ സൂക്ഷിക്കൂ\nകസ്റ്റമറെ നിലനിർത്തൂ', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സ്ഥാപനത്തിൽ ആളുകൾ മാറുമ്പോഴും കസ്റ്റമർ വിവരങ്ങൾ പോകാതെ സൂക്ഷിക്കാൻ സിആർഎം സഹായിക്കും. ഓരോ എൻക്വയറിയുടെയും ചരിത്രവും നോട്ട്സും വ്യക്തമായി രേഖപ്പെടുത്താം. ഇത് വഴി കസ്റ്റമർ സർവീസ് തടസ്സപ്പെടില്ല. ഈ വീഡിയോ പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന ആളുകൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='When staff members leave, customer follow-up notes should remain intact. A CRM system stores all past communication notes safely for new staff. Send this to someone starting a new business.',
 cap_mg='Staff maarumbol customer leads pokathe nokkaan CRM use cheyyaam. Old notes ellaam athil safe aayi irikkum. Ee video puthiya business thudangunna aalkku ayachu kodukkoo.')

duo('crd030', 'service_business', 'B', 'cafe', 'കസ്റ്റമർ വിവരങ്ങൾ ഫോണിൽ മാത്രം മതിയോ?', [('A', 'wide', 'റോഷാ, കസ്റ്റമർ ഫോൺ നമ്പറുകൾ പേഴ്സണൽ ഫോണിൽ സൂക്ഷിക്കുന്നത് സുരക്ഷിതമാണോ?'), ('V', 'V', 'ആൽവിനേ, അല്ല, ഫോൺ കേടായാൽ ഡാറ്റ മുഴുവൻ നഷ്ടപ്പെടാം.'), ('A', 'A', 'സിആർഎം വഴി ക്ലൗഡിൽ വിവരങ്ങൾ സൂക്ഷിക്കുന്നതാണ് നല്ലത്.'), ('V', 'wide', 'ബിസിനസ്സ് വിവരങ്ങൾ എപ്പോഴും സുരക്ഷിതമായിരിക്കും.')],
 'ഡാറ്റ ക്ലൗഡിൽ\nസേഫ് ആയിരിക്കും', topics.CTAS['crm'][0], theme='faq',
 cap_ml='ഫോണിൽ മാത്രം കസ്റ്റമർ നമ്പറുകൾ സൂക്ഷിക്കുന്നത് അപകടമാണ്. സിആർഎം ഉപയോഗിച്ച് സുരക്ഷിതമായി ക്ലൗഡിൽ വിവരങ്ങൾ സൂക്ഷിക്കാം. ബിസിനസ്സ് എൻക്വയറികൾ എപ്പോഴും ലഭ്യമാക്കാൻ ഇത് സഹായിക്കും. കൂടുതൽ അറിയാൻ CRM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Storing business leads only on personal mobile phones is risky. Storing them in a cloud-based CRM ensures your data is always safe and backup-ready. Do you store customer numbers on your phone?',
 cap_mg='Customer numbers phone-il mathram sookshichaal data nashtappadaan saadhyatha undu. CRM use cheythu cloud-il secure aakkukayaanu nallathu. Kooduthal ariyaan CRM enn comment cheyyoo.')

duo('crd031', 'trader', 'A', 'teashop', 'റെഡിമേഡ് സിആർഎം വേണോ കസ്റ്റം വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, ബിസിനസ്സിന് റെഡിമേഡ് സിആർഎം ആണോ കസ്റ്റം ആണോ നല്ലത്?'), ('V', 'V', 'അനൂ, നിങ്ങളുടെ ആവശ്യങ്ങൾക്കും ടീമിന്റെ വലുപ്പത്തിനും അനുസരിച്ച് തീരുമാനിക്കാം.'), ('A', 'A', 'തുടക്കക്കാർക്ക് റെഡിമേഡ് ടൂളുകൾ ഉപയോഗിക്കാം, ആവശ്യത്തിന് കസ്റ്റം ഉണ്ടാക്കാം.'), ('V', 'wide', 'ശരിയായ ടൂൾ തിരഞ്ഞെടുക്കുന്നത് സമയം ലാഭിക്കും.')],
 'ആവശ്യം അറിഞ്ഞു\nസിസ്റ്റം തിരഞ്ഞെടുക്കൂ', topics.CTAS['crm'][0], theme='new',
 cap_ml='റെഡിമേഡ് സിആർഎം വേണോ അതോ കസ്റ്റം സിആർഎം വേണോ എന്നത് ബിസിനസ്സ് ആവശ്യങ്ങളെ ആശ്രയിച്ചിരിക്കുന്നു. സവിശേഷതകളും ബജറ്റും അനുസരിച്ച് അനുയോജ്യമായത് തിരഞ്ഞെടുക്കാം. ഇത് ടീമിന്റെ പ്രവർത്തനം കൂടുതൽ എളുപ്പമാക്കും. ഈ ടിപ്പ് ഗൾഫിലുള്ള നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Choosing between a ready-made or custom CRM depends on your specific business requirements and team workflows. Pick the one that fits your process best. Send this tip to a friend running a business in the Gulf.',
 cap_mg='Readymade CRM venamo custom venamo ennathu ningalude business avashyam pole irikkum. Sariyaya tool select cheyyunnath eluppamaanu. Ee reel Gulf-il ulla ninte friend-inu send cheyyoo.')

