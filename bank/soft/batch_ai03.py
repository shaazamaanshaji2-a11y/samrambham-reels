# soft: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd015', 'agency', 'B', 'home', 'സ്റ്റാഫ് മാറിയാൽ ബിസിനസ് ഡാറ്റ പോവില്ല', [('A', 'wide', 'അരുണേ, സ്റ്റാഫ് മാറുമ്പോൾ വിവരങ്ങൾ നഷ്ടപ്പെടാൻ സാധ്യതയുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, ഡാറ്റയെല്ലാം ഒരിടത്ത് സുരക്ഷിതമായി സൂക്ഷിച്ചാൽ പോരെ?'), ('A', 'A', 'സ്വന്തം വെബ് ആപ്പ് ഉണ്ടെങ്കിൽ ഓണർക്ക് പൂർണ്ണ നിയന്ത്രണം ഉണ്ടാകും.'), ('V', 'wide', 'ഡാറ്റ എപ്പോഴും ബിസിനസിന്റെ കൈകളിൽ ഇരിക്കും.')],
 'ഡാറ്റ സുരക്ഷിതം\nബിസിനസ് ഭദ്രം', topics.CTAS['soft'][0], theme='crm',
 cap_ml='സ്റ്റാഫ് മാറിയാലും നിങ്ങളുടെ ഡാറ്റ സുരക്ഷിതമായിരിക്കാൻ ഒരു വെബ് ആപ്പ് സഹായിക്കും. ഏജൻസികൾക്കും സർവീസ് ബിസിനസുകൾക്കും ഇത് ഉപയോഗപ്പെടും. പുതിയ സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep your business data safe even when staff changes. Centralized web apps give owners full control. Send this to a friend starting a shop.',
 cap_mg='Staff maariyaal business data nashtapedaathirikkaan central system venam. Ee video puthiya shop thudangunna koottukaaranu ayachu kodukkoo.')

duo('swd016', 'institute', 'B', 'classroom', 'കസ്റ്റം ആപ്പുകൾ ബിസിനസിന് ആവശ്യമുണ്ടോ?', [('A', 'wide', 'ആദർശേ, സ്ഥാപനങ്ങൾക്ക് സ്വന്തമായി ആപ്പ് വേണമെന്ന് നിർബന്ധമുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, മറ്റ് ടൂളുകൾ പോരെ, എന്തിനാണ് കസ്റ്റം ആപ്പ്?'), ('A', 'A', 'പ്രത്യേകം ബാച്ചുകളും സ്റ്റുഡന്റ് ഡാറ്റയും മാറ്റാൻ കസ്റ്റം സഹായിക്കും.'), ('V', 'wide', 'നിങ്ങളുടെ രീതിക്ക് അനുയോജ്യമായത് തിരഞ്ഞെടുക്കുക.')],
 'ആവശ്യമറിഞ്ഞ് മാത്രം\nസിസ്റ്റം മാറ്റുക', topics.CTAS['soft'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ഇൻസ്റ്റിറ്റ്യൂട്ടിന് കസ്റ്റം സോഫ്റ്റ്\u200cവെയർ ആവശ്യമുണ്ടോ? പ്രോസസ്സ് മാറ്റമില്ലാതെ മുന്നോട്ട് കൊണ്ടുപോകാൻ സ്വന്തം ആപ്പുകൾ സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Do educational institutes need custom web apps? Standardize student data and processes tailored to your needs. Want to learn more?',
 cap_mg='Custom apps institute-ukalkku aavashyamundo? Process maattamaillathe kondupogaan ithu sahaayikkum. Thalparyamundengil comment cheyyoo.')
