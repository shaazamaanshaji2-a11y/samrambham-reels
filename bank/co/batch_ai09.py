# co: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('klt017', 'no_staff_shop', 'A', 'shop', '3 കാര്യം: സ്റ്റാഫില്ലാത്ത കടയ്ക്ക്\nലൈസൻസ് എന്താണ്?', [('A', 'wide', 'സുരേഷേ, സ്റ്റാഫില്ലാത്ത കടയുടെ ലൈസൻസ് ചോദിക്കുന്നു'), ('V', 'V', 'ബിനൂ, ഷോപ്പ്സ് ആക്ട് രജിസ്ട്രേഷൻ എല്ലായ്പ്പോഴും ആവശ്യമാണ്'), ('A', 'A', 'എന്തുകൊണ്ട്? സ്റ്റാഫ് ഇല്ലേ?'), ('V', 'wide', 'നിയമം പറയുന്നത്, ജീവനക്കാരുടെ എണ്ണം എന്തുമാകട്ടെ, രജിസ്ട്രേഷൻ വേണം'), ('V', 'V', 'വാർഷിക പുതുക്കൽ പ്രാദേശിക ബോഡിയിൽ നിന്ന് പ്രൊഫഷണൽ ടാക്സ് അടയ്ക്കണം'), ('A', 'wide', 'LCAS-ൽ ഇപ്പോൾ തന്നെ രജിസ്റ്റർ ചെയ്യും')],
 'ലൈസൻസ് ഇല്ലെങ്കിൽ കടക്ക്\nനിയമവിരുദ്ധം\nപുതുക്കൽ മറക്കരുത്', topics.CTAS['co'][0], theme='tip',
 cap_ml='സ്റ്റാഫില്ലാത്ത കടയ്ക്ക് ലൈസൻസ് ആവശ്യമാണ്. രജിസ്ട്രേഷൻ കൂടാതെ കട തുറക്കാൻ പറ്റില്ല. നിങ്ങൾക്ക് എന്താണ് biggest doubt?',
 cap_en="A license is required for a shop without staff. Without registration you can't open. What’s your biggest doubt?",
 cap_mg='Staff illaatha shopinu licence vendiyanu. Registration illathe shop thurakkan patilla. Ningalude biggest doubt enth?')

