# app: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd005', 'nri_business', 'A', 'gulfoffice', 'ഐഫോൺ ആപ്പ് ഉണ്ടാക്കാനുള്ള വ്യത്യാസം', [('A', 'wide', 'ആസിഫേ, ഐഫോൺ ആപ്പുകൾക്ക് ആപ്പിൾ ഡെവലപ്പർ മെമ്പർഷിപ്പ് വേണം.'), ('V', 'V', 'ഷഹാനേ, ശരി, അത് വർഷംതോറും ആണോ?'), ('A', 'A', 'അതെ, ഇത് വർഷംതോറും പായ്മെന്റ് ആവശ്യമാണ്.'), ('V', 'wide', 'ആൻഡ്രോയിഡിന് ഒരൊറ്റ തവണ മാത്രം.')],
 'മെമ്പർഷിപ്പ് ടൈപ്പ്\nകൃത്യമായി അറിയാം', topics.CTAS['app'][0], theme='faq',
 cap_ml='ഐഫോൺ ആപ്പുകൾക്ക് ആപ്പിൾ ഡെവലപ്പർ മെമ്പർഷിപ്പ് ആവശ്യമാണ്, ഇത് വർഷംതോറും പായ്മെന്റ് ആണ്. ആൻഡ്രോയിഡ് ആപ്പുകൾക്ക് ഗൂഗിൾ പ്ലേയിൽ ഒരൊറ്റ തവണ റജിസ്ട്രേഷൻ മതി. നിങ്ങളുടെ ലക്ഷ്യവികാസം ഏതാണ്?',
 cap_en='iPhone apps require an Apple Developer membership, which is a yearly payment. Android apps only need a one-time registration on Google Play. Which is your target platform?',
 cap_mg='iPhone apps require an Apple Developer membership, which is a yearly payment. Android apps only need a one-time registration on Google Play. Which is your target platform?')
