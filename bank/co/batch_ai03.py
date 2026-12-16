# co: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kld004', 'new_shop', 'B', 'shop', 'കെ-സ്മാർട്ടിൽ ട്രേഡ് ലൈസൻസ് എങ്ങനെ\nഎടുക്കാം ഇപ്പോൾ?', [('A', 'wide', 'സുരേഷേ, കെ-സ്മാർട്ടിൽ ട്രേഡ് ലൈസൻസ് എങ്ങനെ എടുക്കാം ഇപ്പോൾ?'), ('V', 'V', 'ബിനൂ, ആദ്യം നിങ്ങളുടെ ലോക്കൽ ബോഡി ലൈസൻസ് നേടണം.'), ('A', 'A', 'പിന്നെ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'LCAS പോർട്ടലിൽ 60 ദിവസത്തിനുള്ളിൽ അപേക്ഷിക്കുക.'), ('V', 'V', 'പുതുക്കൽ സർട്ടിഫിക്കറ്റ് കാലാവധി മുൻപ് 30 ദിവസം അപേക്ഷിച്ചാൽ സ്വയമേവ പുതുക്കും.'), ('A', 'wide', 'ഇപ്പോൾ തന്നെ തുടങ്ങാം, നന്ദി!')],
 'ഓൺലൈൻ അപേക്ഷ, 60 ദിവസം\nവർഷംതോറും പുതുക്കി നിർത്തൂ', topics.CTAS['co'][0], theme='faq',
 cap_ml='കെ-സ്മാർട്ട് വഴി ട്രേഡ് ലൈസൻസ് നേടാം. ലോക്കൽ ബോഡി ലൈസൻസ്, LCAS ഓൺലൈൻ അപേക്ഷ. നിങ്ങൾക്ക് അറിയാമോ?',
 cap_en='Get a trade licence through K-SMART. Local body licence and LCAS online filing are required. Did you know this?',
 cap_mg='K-SMART il trade licence kittam. Local body licence, LCAS online apply. Ninge ariyamo?')

duo('klt005', 'no_staff_shop', 'B', 'shop', 'സ്റ്റാഫ് ഇല്ലാത്ത കടയ്ക്ക് ഷോപ്സ്\nആക്ട് രജിസ്ട്രേഷൻ വേണോ?', [('A', 'wide', 'സുരേഷേ, സ്റ്റാഫ് ഇല്ലാത്ത കടയ്ക്ക് ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ വേണോ?'), ('V', 'V', 'ബിനൂ, ഉണ്ട്, തൊഴിലാളി എണ്ണം എത്രയാണെങ്കിലും രജിസ്ട്രേഷൻ നിർബന്ധം.'), ('A', 'A', 'എന്ത് ചെയ്യണം?'), ('V', 'wide', 'ലോക്കൽ ബോഡി ലൈസൻസ് എടുത്ത് LCAS-ൽ 60 ദിവസത്തിനുള്ളിൽ രജിസ്റ്റർ ചെയ്യുക.'), ('V', 'V', 'വാർഷിക പുതുക്കൽ 30 ദിവസം മുൻപ് അപേക്ഷിച്ചാൽ സ്വയം പുതുക്കും.'), ('A', 'wide', 'ഇപ്പോൾ തന്നെ അപേക്ഷിക്കാം.')],
 'റജിസ്ട്രേഷൻ നിർബന്ധം\nപുതുക്കൽ മുൻപ് അപേക്ഷിക്കുക', topics.CTAS['co'][0], theme='tip',
 cap_ml='ഷോപ്പ്സ് ആക്റ്റ്, ലൈസൻസ്, GST, FSSAI, സ്റ്റാഫ് ഇല്ലാത്ത കട. രജിസ്ട്രേഷൻ എപ്പോഴും ആവശ്യമുണ്ട്. നിങ്ങൾക്ക് അറിയാമോ?',
 cap_en='Shops Act, licence, GST, FSSAI, staff-less shop. Registration is always required. Did you know?',
 cap_mg='Shops Act, licence, GST, FSSAI, staff-less shop. Registration always needed. Ninge ariyamo?')

