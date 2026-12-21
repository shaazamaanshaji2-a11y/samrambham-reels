# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd031', 'twenty_staff', 'A', 'office', 'എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?', [('A', 'wide', 'രാഹുലേ, എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധം?'), ('V', 'V', 'നേഹേ, ഇരുപതോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉള്ള സ്ഥാപനങ്ങളിൽ പിഎഫ് നിർബന്ധമാണ്.'), ('A', 'A', 'ശമ്പള പരിധി എത്രയാണ്?'), ('V', 'wide', 'ഇരുപത്തയ്യായിരം രൂപ വരെയാണ് പുതിയ ശമ്പള പരിധി.'), ('V', 'V', 'നിയമം പാലിച്ചില്ലെങ്കിൽ വലിയ പ്രശ്നങ്ങൾ ഉണ്ടാകാം.'), ('A', 'wide', 'ഞാൻ ഉടനെ രജിസ്ട്രേഷൻ എടുത്തേക്കാം.')],
 'ഇരുപത് സ്റ്റാഫ് ആയാൽ\nഉടൻ പിഎഫ് എടുക്കുക.', topics.CTAS['pay'][1], theme='faq',
 cap_ml='ഇരുപത് സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധമാണ്. ശമ്പള പരിധി ശ്രദ്ധിക്കുക.',
 cap_en='Know when EPF becomes mandatory for your staff.',
 cap_mg='Irupathe staff ayal PF nirbandham anu. ithu shraddikkuka.')

duo('pyd032', 'ten_staff', 'B', 'shop', 'ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?', [('A', 'wide', 'സുരേഷേ, ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?'), ('V', 'V', 'ബിനൂ, പത്തോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉള്ളപ്പോൾ ഇഎസ്ഐ എടുക്കണം.'), ('A', 'A', 'ഇതിന്റെ വിഹിതം എത്രയാണ്?'), ('V', 'wide', 'ജീവനക്കാരൻ പൂജ്യം പൂജ്യം ഏഴു അഞ്ച് ശതമാനവും ഉടമ മൂന്ന് രണ്ട് അഞ്ച് ശതമാനവും നൽകണം.'), ('V', 'V', 'മാസാവസാനം കഴിഞ്ഞ് പതിനഞ്ച് ദിവസത്തിനകം അടക്കണം.'), ('A', 'wide', 'ഇത് കൃത്യമായി പാലിക്കേണ്ടതുണ്ട്.')],
 'പത്ത് സ്റ്റാഫ് എങ്കിൽ\nഇഎസ്ഐ നിർബന്ധം.', topics.CTAS['pay'][0], theme='new',
 cap_ml='പത്ത് സ്റ്റാഫ് ആയാൽ ഇഎസ്ഐ രജിസ്ട്രേഷൻ എടുക്കണം. നിയമങ്ങൾ അറിയുക.',
 cap_en='Understand ESIC rules for your business.',
 cap_mg='Pathu staff ayal ESIC registration edukkuka.')

duo('pyt033', 'salary_split', 'A', 'teashop', '3 കാര്യം: ശമ്പളം വിഭജിക്കുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?'), ('V', 'V', 'അനൂ, അലവൻസുകൾ അമ്പത് ശതമാനത്തിൽ കൂടുതൽ ആണെങ്കിൽ അത് ശമ്പളത്തോട് കൂട്ടും.'), ('A', 'A', 'അതുകൊണ്ട് ശ്രദ്ധിക്കണം അല്ലേ?'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായി പാലിച്ചില്ലെങ്കിൽ പരിശോധനകളിൽ പിഴ വരാം.'), ('V', 'V', 'നിയമങ്ങൾ അറിഞ്ഞു മാത്രം ശമ്പളം നൽകുക.'), ('A', 'wide', 'ഞാൻ ഇത് സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'ബിസിനസ് നടത്തുന്ന\nകൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ശമ്പള വിഭജനം നടത്തുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important tips on salary split for business owners.',
 cap_mg='Salary vibhajikkumbol shraddikkenda karyangal. Send this to your friend.')

