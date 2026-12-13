# soft: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd002', 'manufacturer', 'A', 'classroom', 'സ്റ്റാഫ് മറിയായ് ഡാറ്റ നഷ്ടപ്പെടല്ലേ?', [('A', 'wide', 'ആദർശേ, ഒരു സ്റ്റാഫ് പോയാൽ ബിസിനസ് ഡാറ്റയും പോകും.'), ('V', 'V', 'നിമ്മീ, അത് എങ്ങനെ തടയാം?'), ('A', 'A', 'ഓരോ ഐഡി-യും പാസ്\u200cവേഡും വ്യക്തമായി നിയന്ത്രിക്കണം.'), ('V', 'wide', 'അക്സസ് കൺട്രോൾ ആദ്യം നോക്കൂ.')],
 'സ്റ്റാഫ് മാറും,\nബിസിനസ് തുടരണം.', topics.CTAS['soft'][0], theme='new',
 cap_ml='സ്റ്റാഫ് മാറുമ്പോൾ ബിസിനസ് ഡാറ്റ സേഫ് ആണോ? യൂണിക്ക് ഐഡി ഉപയോഗിച്ച് അക്സസ് നിയന്ത്രിക്കുന്നത് അനിവാര്യമാണ്. നിങ്ങളുടെ ടീമിൽ ഇത് ഫോളോ ചെയ്യുന്നുണ്ടോ?',
 cap_en='Is your business data safe when staff change? Using unique IDs and access control is crucial. Does your team follow this practice?',
 cap_mg='Staff maarumbol daata safe aano? Unique ID use cheyyanam. Neeyu team-idil ee practice ekkum?')

duo('swd005', 'service_business', 'A', 'teashop', 'ബിസിനസ് ഡാറ്റ ഒരിടത്ത് സേവ് ചെയ്യൂ', [('A', 'wide', 'വിഷ്ണൂ, ഓരോ സ്റ്റാഫും ഒരിടത്ത് ഡാറ്റ സേവ് ചെയ്യുന്നു.'), ('V', 'V', 'അനൂ, അത് സേഫ് ആണോ?'), ('A', 'A', 'സെൻട്രൽ ഡാറ്റബേസിൽ എല്ലാം ഓട്ടോ സേവ് ആക്കണം.'), ('V', 'wide', 'ക്ലൗഡ് സോളൂഷൻ നോക്കൂ.')],
 'ഡാറ്റ ഒരിടത്ത്\nസമയം ഒരിടത്ത്.', topics.CTAS['soft'][0], theme='new',
 cap_ml='ബിസിനസ് ഡാറ്റ സേവ് ചെയ്യുന്നത് എവിടെ? ക്ലൗഡ് സോളൂഷൻ ഉപയോഗിച്ച് ഓട്ടോമേറ്റഡ് ബാക്ക്അപ്പ് ചെയ്യുന്നത് സുരക്ഷിതമാണ്. നിങ്ങളുടെ ഡാറ്റ സേഫ് ആണോ?',
 cap_en='Where do you save business data? Using cloud solutions for automated backups is secure. Is your data safe?',
 cap_mg='Business data evide save cheyyunna? Cloud solution use cheyyunnaal safe aano. Neevu data safe aano?')

duo('swd006', 'trader', 'B', 'gulfoffice', 'ഈ സോഫ്റ്റ്\u200cവെയർ വേണോ എന്ന് ചോദിക്കൂ', [('A', 'wide', 'ആസിഫേ, മറ്റൊരാളുടെ ബിസിനസിന് വേണ്ടത് ഞങ്ങൾക്കും വേണോ?'), ('V', 'V', 'ഷഹാനേ, അതെ, പ്രോസസ് ഒന്ന് തന്നെ.'), ('A', 'A', 'പ്രോസസ് വ്യത്യസ്തമാണെങ്കിൽ സ്വന്തം സോഫ്റ്റ്\u200cവെയർ വളരും.'), ('V', 'wide', 'തീരുമാനം പ്രോസസ് അടിസ്ഥാനമാക്കി.')],
 'കോപ്പി ചെയ്താൽ\nബിസിനസ് വളരുന്നില്ല.', topics.CTAS['soft'][0], theme='crm',
 cap_ml='മറ്റൊരാളുടെ സോഫ്റ്റ്\u200cവെയർ ഉപയോഗിക്കുന്നത് സുരക്ഷിതമാണോ? നിങ്ങളുടെ പ്രോസസ് അനുസരിച്ച് മാത്രം തീരുമാനിക്കൂ. നിങ്ങളുടെ പ്രോസസ് ക്ലിയർ ആണോ?',
 cap_en="Is it safe to use someone else's software? Decide based on your specific process. Is your process clear?",
 cap_mg='Metta onnude software use cheyyunnaal safe aano? Neevu process anusharichu decide cheyyum. Neevu process clear aano?')

duo('swt007', 'manufacturer', 'B', 'canteen', '3 കാര്യം: സോഫ്റ്റ്\u200cവെയർ മുന്നോട്', [('A', 'wide', 'അമലേ, സോഫ്റ്റ്\u200cവെയർ വാങ്ങുന്നതിന് മുന്നോട് 3 കാര്യം നോക്കൂ.'), ('V', 'V', 'ആതിരേ, എന്തൊക്കെയാണ്?'), ('A', 'A', 'പ്രോസസ്, യൂസർ, റിപ്പോർട്ട് സിടാറ്റസ്.'), ('V', 'wide', 'ഇതൊക്കെ ക്ലിയർ ആയിയാൽ മാത്രം തുടങ്ങൂ.')],
 'ചോദ്യം ചോദിക്കൂ,\nഉത്തരം വാങ്ങൂ.', topics.CTAS['soft'][0], theme='tip',
 cap_ml='ബിസിനസ് ഓൺലൈൻ സ്ടോർ മേക്കർ വാങ്ങുന്നതിന് മുന്നോട് 3 കാര്യം: പ്രോസസ്, യൂസർ, റിപ്പോർട്ട്. ഇവ ക്ലിയർ ആയിയാൽ മാത്രം തുടങ്ങൂ. നിങ്ങൾ ചോദിക്കാനുള്ള ചോദ്യമെന്താണ്?',
 cap_en='Before buying software, check 3 things: process, users, reports. Start only when these are clear. What is your question?',
 cap_mg='Software vaangunnaal 3 kaaryam: process, user, report. Clear aayirundal mathum thudangku. Neevu chodikkana chodyam entho?')

