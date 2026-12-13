# care: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd003', 'email_problem', 'A', 'home', 'ഡൊമെയ്ൻ ഡെവലപ്പർ ഇടെ പേരിലാണോ?', [('A', 'wide', 'അരുണേ, ഡൊമെയ്ൻ ഡെവലപ്പർ ഇടെ പേരിലാണെങ്കിൽ പ്രശ്നം.'), ('V', 'V', 'സ്നേഹേ, എന്താണ് അപകടം?'), ('A', 'A', 'ബിസിനസ് നാമത്തിൽ ഡൊമെയ്ൻ റജിസ്റ്റർ ചെയ്യണം.'), ('V', 'wide', 'നിയന്ത്രണം നിങ്ങളിൽ തന്നെ ഉണ്ടാകണം.')],
 'ഡൊമെയ്ൻ നാമം\nനിങ്ങളിൽ തന്നെ.', topics.CTAS['care'][0], theme='crm',
 cap_ml='ഡൊമെയ്ൻ ഡെവലപ്പർ ഇടെ പേരിലാണെങ്കിൽ നിയന്ത്രണം ഇല്ല. ബിസിനസ് നാമത്തിൽ റജിസ്റ്റർ ചെയ്യണം. നിങ്ങളുടെ ഡൊമെയ്ൻ എവർക്ക് ഉള്ളത്?',
 cap_en="If domain is in developer's name, you lose control. Register in business name. Who owns your domain?",
 cap_mg='Domain developer-nte perilaane control illa. Business name-il register cheyyanam. Ninge domain evarka ullath?')

duo('dmd004', 'domain_lost', 'A', 'cafe', 'വെബ്സൈറ്റ് ബാക്ക്അപ്പ് എന്തിന്?', [('A', 'wide', 'റോഷാ, വെബ്സൈറ്റ് ബാക്ക്അപ്പ് ഇല്ലെങ്കിൽ ഡാറ്റ നഷ്ടപ്പെടും.'), ('V', 'V', 'ആൽവിനേ, എങ്ങനെ സുരക്ഷിതമാക്കാം?'), ('A', 'A', 'പ്രതിദിനം ബാക്ക്അപ്പ് എടുക്കുക.'), ('V', 'wide', 'ഡാറ്റ സുരക്ഷിതമായി നിൽക്കും.')],
 'ബാക്ക്അപ്പ് എടുക്കൂ\nഡാറ്റ സുരക്ഷ.', topics.CTAS['care'][0], theme='new',
 cap_ml='വെബ്സൈറ്റ് ബാക്ക്അപ്പ് ഇല്ലെങ്കിൽ ഡാറ്റ നഷ്ടപ്പെട്ടേക്കാം. പ്രതിദിനം ബാക്ക്അപ്പ് എടുക്കുക. നിങ്ങൾ ബാക്ക്അപ്പ് എടുക്കുന്നുണ്ടോ?',
 cap_en='No backup means data loss. Take daily backups. Do you take backups?',
 cap_mg='Website backup illenkaal data nashtapettukaam. Prathidinam backup edukkuka. Ningal backup edukkunnaayo?')

duo('dmd005', 'nri_business', 'A', 'gulfoffice', 'ഡൊമെയ്ൻ റിന്യൂ ഡേറ്റ് റിമൈൻഡർ?', [('A', 'wide', 'ആസിഫേ, ഡൊമെയ്ൻ റിന്യൂ ഡേറ്റ് മറന്നാൽ സൈറ്റ് പോകും.'), ('V', 'V', 'ഷഹാനേ, എങ്ങനെ മറക്കില്ല?'), ('A', 'A', 'കലണ്ടറിൽ റിന്യൂ ഡേറ്റ് നോട്ട് ചെയ്യുക.'), ('V', 'wide', 'സമയത്ത് റിന്യൂ ചെയ്യാം.')],
 'റിന്യൂ ഡേറ്റ്\nനോട്ട് ചെയ്യൂ.', topics.CTAS['care'][0], theme='crm',
 cap_ml='ഡൊമെയ്ൻ റിന്യൂ ഡേറ്റ് മറന്നാൽ സൈറ്റ് പോകും. കലണ്ടറിൽ നോട്ട് ചെയ്യുക. നിങ്ങൾ റിന്യൂ ഡേറ്റ് റിമൈൻഡർ സെറ്റ് ചെയ്തുണ്ടോ?',
 cap_en='Missed renewal date kills your site. Note it in calendar. Did you set a renewal reminder?',
 cap_mg='Domain renew date marannaal site poyi. Calendar-il note cheyyuka. Ningal renew date reminder set cheythundo?')

duo('dmt007', 'new_business', 'A', 'classroom', '3 കാര്യം: ഡൊമെയ്ൻ സുരക്ഷ', [('A', 'wide', 'ആദർശേ, ഡൊമെയ്ൻ സുരക്ഷയ്ക്ക് 3 കാര്യം.'), ('V', 'V', 'നിമ്മീ, എന്തൊക്കെ?'), ('A', 'A', 'ബിസിനസ് നാമം, റിന്യൂ ഡേറ്റ്, ബാക്ക്അപ്പ്.'), ('V', 'wide', 'ഇവ മറക്കരുത്.')],
 'ഡൊമെയ്ൻ സുരക്ഷ\n3 കാര്യം.', topics.CTAS['care'][0], theme='tip',
 cap_ml='ഡൊമെയ്ൻ സുരക്ഷയ്ക്ക് 3 കാര്യം: ബിസിനസ് നാമം, റിന്യൂ ഡേറ്റ്, ബാക്ക്അപ്പ്. ഇവ മറക്കരുത്. നിങ്ങൾ ഡൊമെയ്ൻ സുരക്ഷിതമാക്കിയിട്ടുണ്ടോ?',
 cap_en="3 things for domain security: business name, renewal date, backup. Don't forget. Is your domain secure?",
 cap_mg='Domain surakshayku 3 karyam: business name, renew date, backup. Iva marakaru. Ninge domain surakshithamaakithundo?')

