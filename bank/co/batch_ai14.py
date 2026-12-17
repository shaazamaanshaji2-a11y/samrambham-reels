# co: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('klt029', 'no_staff_shop', 'B', 'teashop', '3 കാര്യം: സ്റ്റാഫ് ഇല്ലാത്ത കടയ്ക്ക്\nഷോപ്സ് ആക്ട് വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, ജീവനക്കാർ ഇല്ലാത്ത കടയ്ക്ക് ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ വേണോ?'), ('V', 'V', 'അനൂ, ആളുകൾ ഇല്ലാെങ്കിലും എല്ലാ സ്ഥാപനങ്ങളും ഇത് എടുക്കണം.'), ('A', 'A', 'എപ്പോഴാണ് ഇതിന് അപേക്ഷിക്കേണ്ടത്?'), ('V', 'wide', 'കട തുടങ്ങി അറുപത് ദിവസത്തിനകം ഓൺലൈനായി ചെയ്യണം.'), ('V', 'V', 'ഇത് എല്ലാ വർഷവും കൃത്യമായി പുതുക്കാനും ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ തന്നെ ഓൺലൈൻ വഴി ചെയ്യാം.')],
 'ആളില്ലാത്ത കടയ്ക്കും\nഷോപ്സ് ആക്ട്', topics.CTAS['co'][0], theme='tip',
 cap_ml='സ്റ്റാഫ് ഇല്ലാത്ത കടകൾക്കും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എങ്ങനെ വേണം എന്ന് അറിയാം. ഇത് അറിയേണ്ട കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know why even shops without staff need Shops Act registration. Send this to someone who needs to know.',
 cap_mg='Staff illatha kadakkum Shops Act registration venam. Ithu ariyenda koottukaran aychu kodukku.')

