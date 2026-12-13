# crm: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd010', 'sales_team', 'A', 'cafe', 'സെയിൽസ് ടീം ഇടയിൽ ലീഡ്സ് പങ്കിട്ടാലോ?', [('A', 'wide', 'റോഷാ, ഒരാൾ വിളിച്ചാൽ മറ്റൊരാൾ ഓർത്തു വെക്കില്ല.'), ('V', 'V', 'ആൽവിനേ, അപ്പോൾ കസ്റ്റമർ രണ്ടു തവണ വിശദീകരിക്കേണ്ടി വരും.'), ('A', 'A', 'ക്രം സിസ്റ്റം ഉപയോഗിച്ച് ഓരോ വിളിയും നോട്ട് ചെയ്തു വെച്ചാൽ മതി.'), ('V', 'wide', 'ടീം എല്ലാവർക്കും ഒരേ ഡാറ്റ കാണാം.')],
 'ഒരു സ്ഥലം\nഎല്ലാവർക്കും', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സെയിൽസ് ടീം ജോലി ചെയ്യുമ്പോൾ ലീഡ്സ് പങ്കിടേണ്ടി വരും. ക്രം സിസ്റ്റം ഉപയോഗിച്ച് ഓരോ വിളിയും നോട്ട് ചെയ്യാം. നിങ്ങളുടെ ടീമിലും ഇത് വേണോ?',
 cap_en='Sales teams need to share leads. CRM helps note every call. Do you need this for your team?',
 cap_mg='Sales team share cheyyan lead-ns. CRM note cheyyam. Ngingara team-ilu idu vegam?')

duo('crd013', 'service_business', 'B', 'teashop', 'ഈ ബിസിനസ് തുടങ്ങിയിരുന്നോ?', [('A', 'wide', 'വിഷ്ണൂ, സ്റ്റാഫ് മാറുമ്പോൾ കയറ്റി വച്ച ലീഡ്സ് എവിടെ?'), ('V', 'V', 'അനൂ, അവർക്ക് ഫോൺ ചെയ്തില്ലെങ്കിൽ?'), ('A', 'A', 'ക്രം സിസ്റ്റം ഉപയോഗിച്ച് ഓരോ കസ്റ്റമറിനും യൂണിക്ക് ഐഡി വെച്ചാൽ മതി.'), ('V', 'wide', 'ഡാറ്റ സേഫ്, ഫോളോ അപ്പ് സേഫ്.')],
 'സ്റ്റാഫ് മാറിയെങ്കിലും\nഡാറ്റ സേഫ്', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സ്റ്റാഫ് മാറ്റം വന്നാലും ലീഡ്സ് നഷ്ടമാകരുത്. ക്രം സിസ്റ്റം ഉപയോഗിച്ച് ഓരോ കസ്റ്റമറിനും യൂണിക്ക് ഐഡി വെച്ചാൽ മതി. ഇത് സെൻഡ് ചെയ്യൂ നിങ്ങളുടെ ബിസിനസ് ഫ്രണ്ട്\u200cക്ക്.',
 cap_en="Don't lose leads when staff change. CRM assigns unique IDs to each customer. Send this to your business friend.",
 cap_mg='Staff change-a lead-ns nashtam-aakaru. CRM unique ID ve-kkam. Ngingara business friend-ku send cheyyu.')
