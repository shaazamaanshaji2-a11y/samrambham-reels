# care: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd008', 'new_business', 'A', 'cafe', 'ഡൊമെയ്ൻ ഹോസ്റ്റിംഗ് വ്യത്യാസം എന്താണ്?', [('A', 'wide', 'റോഷാ, ഡൊമെയ്ൻ നാമം മാത്രമാണ്, ഹോസ്റ്റിംഗ് സൈറ്റ് ആയതിനാണ്.'), ('V', 'V', 'ആൽവിനേ, അപ്പോൾ രണ്ടും വേണ്ടാത്തോ?'), ('A', 'A', 'അതെ, രണ്ടും വേണം, വർഷം പുതുക്കണം.'), ('V', 'wide', 'പേര് മാറ്റാൻ വേണ്ടിയാണ് ഡൊമെയ്ൻ.')],
 'ഡൊമെയ്ൻ മാത്രം മതി.\nഹോസ്റ്റിംഗ് വേണം.', topics.CTAS['care'][0], theme='faq',
 cap_ml='ഡൊമെയ്ൻ ഒരു വെബ്സൈറ്റിന്റെ പേരാണ്. ഹോസ്റ്റിംഗ് അത് സ്ഥിതി ചെയ്യുന്ന곳യാണ്. രണ്ടും വേണം. നിങ്ങളുടെ ബിസിനസ്സ് ഹോസ്റ്റിംഗ് റിന്യൂ ചെയ്തുണ്ടോ?',
 cap_en='A domain is the name of your website. Hosting is where it lives. You need both. Have you renewed your business hosting?',
 cap_mg='Domain website-ku name. Hosting ede place. Rendum venum. Nee business hosting renew cheythundo?')

duo('dmd012', 'nri_business', 'A', 'gulfoffice', 'ഏജൻസി വിട്ടുപോയാൽ സൈറ്റ് ആരും?', [('A', 'wide', 'ആസിഫേ, ഏജൻസി വിട്ടുപോയാൽ സൈറ്റ് ആരും?'), ('V', 'V', 'ഷഹാനേ, അതെ, നഷ്ടപ്പെടും.'), ('A', 'A', 'ഡൊമെയ്ൻ, ഹോസ്റ്റിംഗ് നിങ്ങളുടെ പേരിൽ വേണം.'), ('V', 'wide', 'നിയന്ത്രണം നിങ്ങളിൽ.')],
 'ഏജൻസി വിട്ടെങ്കിൽ\nസൈറ്റ് ഞങ്ങളുടേത്.', topics.CTAS['care'][0], theme='new',
 cap_ml='ഏജൻസി വിട്ടുപോയാൽ സൈറ്റ് നഷ്ടപ്പെടാതിരിക്കാൻ ഡൊമെയ്ൻ, ഹോസ്റ്റിംഗ് നിങ്ങളുടെ പേരിൽ വേണം. നിയന്ത്രണം നിങ്ങളിൽ വേണം. നിങ്ങളുടെ സൈറ്റ് നിങ്ങളുടെ പേരിലാണോ?',
 cap_en='To keep the site if an agency leaves, domain and hosting must be in your name. You need control. Is your site in your name?',
 cap_mg='Agency vittyorayil site illaathirukkanda domain, hosting nee name-il venum. Control nee-ku venum. Nee site nee name-ilayil aano?')

duo('dmd014', 'old_website', 'A', 'classroom', 'വെബ്സൈറ്റ് മെയിന്റ്നൻസ് എന്തിന്?', [('A', 'wide', 'ആദർശേ, വെബ്സൈറ്റ് മെയിന്റ്നൻസ് എന്തിന്?'), ('V', 'V', 'നിമ്മീ, അപ്ഡേറ്റുകൾ, ബാക്ക്അപ്പ്, ഫിക്സുകൾ.'), ('A', 'A', 'സൈറ്റ് നന്നായി പ്രവർത്തിക്കാൻ.'), ('V', 'wide', 'നല്ല പരിചരണം വേണം.')],
 'മെയിന്റ്നൻസ്\nസൈറ്റ് നന്നാക്കും.', topics.CTAS['care'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റ് മെയിന്റ്നൻസ് അപ്ഡേറ്റുകൾ, ബാക്ക്അപ്പ്, ഫിക്സുകൾ ചെയ്യുന്നു. സൈറ്റ് നന്നായി പ്രവർത്തിക്കാൻ വേണം. നിങ്ങളുടെ സൈറ്റിന് മെയിന്റ്നൻസുണ്ട് എന്ന് കരുതുന്നുണ്ടോ?',
 cap_en='Website maintenance includes updates, backups, fixes. It keeps the site running well. Do you think your site needs maintenance?',
 cap_mg='Website maintenance updates, backups, fixes. Site nannaayil pravarthikkannu. Nee site-ku maintenance venum aano?')

