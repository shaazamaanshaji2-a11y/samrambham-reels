# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd025', 'domain_lost', 'A', 'home', 'ഡൊമെയ്ൻ റിന്യൂ ചെയ്യാൻ മറന്നാൽ എന്ത്?', [('A', 'wide', 'അരുണേ, ഡൊമെയ്ൻ കാലാവധി തീർന്നാൽ സൈറ്റ് കിട്ടില്ല'), ('V', 'V', 'സ്നേഹേ, ഇത് നഷ്ടപ്പെടാൻ കാരണമാകുന്നത് എന്താണ്'), ('A', 'A', 'കൃത്യമായ തീയതി ഓർത്തു വെക്കുക പ്രധാനമാണ്'), ('V', 'wide', 'സ്വന്തം പേരിലാണ് ഡൊമെയ്ൻ എന്ന് ഉറപ്പാക്കുക')],
 'ഡൊമെയ്ൻ നഷ്ടപ്പെടാതെ\nസൂക്ഷിക്കുക എപ്പോഴും', topics.CTAS['care'][0], theme='faq',
 cap_ml='ഡൊമെയ്ൻ പുതുക്കാൻ മറന്നാൽ വരുന്ന ബുദ്ധിമുട്ടുകൾ.',
 cap_en='What happens if you forget to renew your domain name.',
 cap_mg='Domain renew cheyyan marannal site kittathirikkum.')

duo('dmd027', 'nri_business', 'A', 'gulfoffice', 'ഹോസ്റ്റിംഗും ഡൊമെയ്നും ഒന്നാണോ?', [('A', 'wide', 'ആസിഫേ, രണ്ടും രണ്ടാണ് എന്ന് പലർക്കും അറിയാം'), ('V', 'V', 'ഷഹാനേ, എന്നാൽ ഇത് തമ്മിലുള്ള വ്യത്യാസം എന്താണ്'), ('A', 'A', 'ഡൊമെയ്ൻ പേരാണ് ഹോസ്റ്റിംഗ് വീടാണ്'), ('V', 'wide', 'രണ്ടും കൃത്യമായി പുതുക്കണം ഓരോ വർഷവും')],
 'വ്യത്യാസം അറിഞ്ഞു\nപ്രവർത്തിക്കുക ബിസിനസ്സിൽ', topics.CTAS['care'][0], theme='faq',
 cap_ml='ഡൊമെയ്നും ഹോസ്റ്റിംഗും തമ്മിലുള്ള അടിസ്ഥാനപരമായ വ്യത്യാസം.',
 cap_en='Understanding the difference between domain and hosting.',
 cap_mg='Domain-um hosting-um thammilulla vyathyasam enthanu.')

duo('dmt029', 'new_business', 'B', 'classroom', '3 കാര്യം: വെബ്സൈറ്റ് തുടങ്ങും മുൻപ്', [('A', 'wide', 'ആദർശേ, ബിസിനസ് ഓൺലൈൻ ആക്കാൻ എന്തൊക്കെ വേണം'), ('V', 'V', 'നിമ്മീ, ഡൊമെയ്നും ഹോസ്റ്റിംഗും ആദ്യം തിരഞ്ഞെടുക്കുക'), ('A', 'A', 'ഉടമസ്ഥത നമ്മൾ തന്നെ ഉറപ്പാക്കുക'), ('V', 'wide', 'ബാക്ക്അപ്പ് പ്ലാൻ കൂടി കരുതുക')],
 'തുടക്കത്തിലെ കരുതലുകൾ\nവലിയ നഷ്ടം ഒഴിവാക്കും', topics.CTAS['care'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Three things to know before starting a business website.',
 cap_mg='3 karyangal website thudangum munpu arinjirikkanam.')

