# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd034', 'nri_business', 'B', 'gulfoffice', 'ഹോസ്റ്റിംഗും ഡൊമെയ്നും ഒരേ സ്ഥലത്താണോ?', [('A', 'wide', 'ആസിഫേ, രണ്ടും രണ്ടാണ് എന്ന് അറിയാമോ?'), ('V', 'V', 'ഷഹാനേ, ഡൊമെയ്ൻ പേരും ഹോസ്റ്റിംഗ് വീടും ആണ്.'), ('A', 'A', 'രണ്ടും കൃത്യമായി റിന്യൂ ചെയ്യണം.'), ('V', 'wide', 'വിവരം അറിഞ്ഞു ചെയ്താൽ പണി കിട്ടില്ല.')],
 'ഡൊമെയ്നും ഹോസ്റ്റിംഗും\nവ്യത്യസ്തമായ കാര്യങ്ങളാണ്.', topics.CTAS['care'][0], theme='crm',
 cap_ml='ഡൊമെയ്ൻ എന്നത് വിലാസവും ഹോസ്റ്റിംഗ് എന്നത് സൈറ്റ് ഇരിക്കുന്ന സ്ഥലവുമാണ്. രണ്ടും കൃത്യമായി കൈകാര്യം ചെയ്യുക.',
 cap_en='Domain is your address and hosting is where your website lives. Understand the difference.',
 cap_mg='Domain address poleyum hosting site irikkunna space poleyumanu. Randum vyathyasthamulla karyangalanu.')
