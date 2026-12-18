# pay: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd025', 'ten_staff', 'B', 'shop', 'സ്ഥാപനത്തിൽ ഇഎസ്ഐ രജിസ്ട്രേഷൻ\nഎപ്പോഴാണ് എടുക്കേണ്ടത്?', [('A', 'wide', 'സുരേഷേ, കടയിൽ പത്ത് ജീവനക്കാരായി, ഇഎസ്ഐ എടുക്കേണ്ട സമയം ആയോ?'), ('V', 'V', 'ബിനൂ, അതെ, പത്തോ അതിൽ കൂടുതലോ ആളുകൾ ഉണ്ടെങ്കിൽ ഇഎസ്ഐ നിർബന്ധമാണ്.'), ('A', 'A', 'വിഹിതം എങ്ങനെയാണ് അടയ്ക്കേണ്ടത്?'), ('V', 'wide', 'ശമ്പളത്തിന്റെ ഒരു വിഹിതം ഉടമയും ചെറിയൊരു വിഹിതം ജീവനക്കാരനും നൽകണം.'), ('V', 'V', 'ഓരോ മാസവും കഴിഞ്ഞു പതിനഞ്ച് ദിവസത്തിനകം തുക അടയ്ക്കണം.'), ('A', 'wide', 'ശരിയാണ്, കൃത്യമായി നിയമങ്ങൾ പാലിക്കാം.')],
 'കൃത്യസമയത്ത് ഇഎസ്ഐ രജിസ്ട്രേഷൻ\nചെയ്യുക\nനിയമപ്രശ്നങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['pay'][0], theme='crm',
 cap_ml='സ്ഥാപനത്തിൽ പത്ത് ജീവനക്കാരായാൽ ഇഎസ്ഐ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. മാസം തോറും കൃത്യസമയത്ത് അടയ്ക്കേണ്ട വിഹിതം എത്രയാണെന്ന് അറിയാമോ? കൂടുതൽ വിവരങ്ങൾക്ക് ഇഎസ്ഐ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='ESIC registration is required when your team reaches 10 employees. Ensure timely monthly contributions for smooth business operations. Comment ESIC to know more.',
 cap_mg='Sthapanathil 10 staff ayal ESIC registration edukkanam. Kooduthal vivarangal ariyaan ESIC ennu comment cheyyoo.')
