# pay: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd027', 'ten_staff', 'A', 'shop', 'ഇഎസ്ഐ രജിസ്ട്രേഷൻ എപ്പോൾ തുടങ്ങണം\nബിസിനസ്സിൽ?', [('A', 'wide', 'സുരേഷേ, കടയിൽ പത്ത് ജീവനക്കാരായി, ഇഎസ്ഐ എടുക്കേണ്ട സമയമായോ?'), ('V', 'V', 'ബിനൂ, പത്തോ അതിലധികമോ ആളുകളുണ്ടെങ്കിൽ ഇഎസ്ഐ നിർബന്ധമാണ്.'), ('A', 'A', 'അടയ്ക്കേണ്ട വിഹിതം എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'ജീവനക്കാരൻ പൂജ്യം പോയിന്റ് ഏഴ് അഞ്ചും തൊഴിലുടമ മൂന്ന് പോയിന്റ് രണ്ട് അഞ്ചും ശതമാനം നൽകണം.'), ('V', 'V', 'മാസം കഴിഞ്ഞു പതിനഞ്ച് ദിവസത്തിനകം തുക അടച്ചില്ലെങ്കിൽ പിഴ വരാം.'), ('A', 'wide', 'എന്നാൽ ഇഎസ്ഐ പോർട്ടലിൽ ഉടൻ വിവരങ്ങൾ നൽകാം.')],
 'കൃത്യസമയത്ത് രജിസ്ട്രേഷൻ എടുക്കൂ\nപിഴ ഒഴിവാക്കൂ', topics.CTAS['pay'][0], theme='crm',
 cap_ml='ബിസിനസ് സ്ഥാപനങ്ങളിൽ ഇഎസ്ഐ നിർബന്ധമാകുന്ന സാഹചര്യങ്ങൾ. പത്ത് ജീവനക്കാരുണ്ടെങ്കിൽ നിയമപ്രകാരം രജിസ്റ്റർ ചെയ്യണം. താങ്കളുടെ സംശയങ്ങൾ കമന്റിൽ ചോദിക്കൂ?',
 cap_en='Know when ESIC becomes mandatory for your business in Kerala. Proper compliance saves you from penalties. Have questions about ESIC?',
 cap_mg='Business sthapanangalil ESI nirbandhamakunna saahacharyangal. Pathu jeevanakkarundengil registration edukanam. Ningalude doubts comment cheyyu?')
