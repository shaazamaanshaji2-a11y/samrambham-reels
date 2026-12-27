# co: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kld043', 'new_shop', 'A', 'shop', 'കേരളത്തിൽ ഒരു കട തുടങ്ങാൻ ഏതൊക്കെ\nലൈസൻസ് വേണം?', [('A', 'wide', 'സുരേഷേ, കേരളത്തിൽ ഒരു കട തുടങ്ങാൻ ഏതൊക്കെ ലൈസൻസ് വേണം?'), ('V', 'V', 'ബിനൂ, പ്രധാനമായും തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് ആണ് ആദ്യം വേണ്ടത്.'), ('A', 'A', 'പഞ്ചായത്തിലോ മുനിസിപ്പാലിറ്റിയിലോ ആണെങ്കിൽ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'അവിടങ്ങളിൽ നിന്ന് ട്രേഡ് ലൈസൻസ് നിർബന്ധമായും എടുക്കണം.'), ('V', 'V', 'കൂടാതെ ജിഎസ്ടി രജിസ്ട്രേഷനും എഫ്എസ്എസ്എഐയും ആവശ്യാനുസരണം വേണം.'), ('A', 'wide', 'ഇവയെല്ലാം കൃത്യമായി എടുത്താൽ പിന്നെ പ്രശ്നമില്ലല്ലോ.')],
 'കട തുടങ്ങും മുൻപേ\nലൈസൻസുകൾ ഉറപ്പാക്കൂ', topics.CTAS['co'][0], theme='faq',
 cap_ml='കേരളത്തിൽ പുതിയ കട തുടങ്ങുമ്പോൾ വേണ്ട പ്രധാന ലൈസൻസുകൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. ഈ വിവരം ഒരു പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know the essential licenses needed to start a new shop in Kerala. Share this with a friend starting a business.',
 cap_mg='Kerala-yil puthiya kada thudangumbol venda licences enthenkilum ennu nokku. ee vivaram oru puthiya business thudanguna friend-inu ayachu kodukku.')

duo('kld044', 'town_business', 'B', 'office', 'കെ-സ്മാർട്ടിൽ ട്രേഡ് ലൈസൻസ് എങ്ങനെ\nഎടുക്കാം?', [('A', 'wide', 'രാഹുലേ, കെ-സ്മാർട്ടിൽ ട്രേഡ് ലൈസൻസ് എങ്ങനെ എടുക്കാം?'), ('V', 'V', 'നേഹേ, നഗര പ്രദേശങ്ങളിലെ തദ്ദേശ സ്ഥാപന സേവനങ്ങൾക്കായി കെ-സ്മാർട്ട് പോർട്ടൽ ഉപയോഗിക്കാം.'), ('A', 'A', 'അത് ഓൺലൈൻ വഴിയാണോ ചെയ്യാൻ കഴിയുന്നത്?'), ('V', 'wide', 'അതെ, പൂർണ്ണമായും ഓൺലൈൻ ആയി അപേക്ഷ സമർപ്പിക്കാം.'), ('V', 'V', 'ആവശ്യമായ രേഖകൾ സഹിതം പോർട്ടൽ വഴി അപേക്ഷിച്ചാൽ ലൈസൻസ് ലഭിക്കും.'), ('A', 'wide', 'ഇത് നഗരങ്ങളിൽ വളരെ എളുപ്പമാക്കുമല്ലോ.')],
 'കെ-സ്മാർട്ട് പോർട്ടൽ വഴി\nഎളുപ്പത്തിൽ ലൈസൻസ് നേടാം', topics.CTAS['co'][1], theme='new',
 cap_ml='നഗരങ്ങളിൽ ട്രേഡ് ലൈസൻസ് എങ്ങനെ കെ-സ്മാർട്ട് വഴി എടുക്കാം എന്ന് അറിയാമോ. ഈ വിവരം ഒരു പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to get a trade license through K-Smart in towns. Share this with a friend starting a business.',
 cap_mg='Nagarangalil trade licence engane K-Smart vazhi edukam ennu ariyamo. ee vivaram oru puthiya business thudanguna friend-inu ayachu kodukku.')

duo('klt045', 'no_staff_shop', 'A', 'teashop', '3 കാര്യം: സ്റ്റാഫ് ഇല്ലാത്ത കടയ്ക്ക്\nഷോപ്സ് ആക്ട് വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: സ്റ്റാഫ് ഇല്ലാത്ത കടയ്ക്ക് ഷോപ്സ് ആക്ട് വേണോ?'), ('V', 'V', 'അനൂ, ആളുകൾ ഇല്ലാെങ്കിലും എല്ലാ വാണിജ്യ സ്ഥാപനങ്ങളും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ ചെയ്യണം.'), ('A', 'A', 'സ്റ്റാഫ് ഇല്ലെങ്കിലും ഇത് ബാധകമാണോ?'), ('V', 'wide', 'അതെ, തൊഴിലാളികൾ ഇല്ലെങ്കിലും കേരള ഷോപ്സ് ആൻഡ് കൊമേഴ്ഷ്യൽ എസ്റ്റാബ്ലിഷ്\u200cമെന്റ്സ് ആക്ട് പ്രകാരം രജിസ്ട്രേഷൻ വേണം.'), ('V', 'V', 'ബിസിനസ് തുടങ്ങി അറുപത് ദിവസത്തിനകം ഓൺലൈൻ വഴി ഇത് ചെയ്യണം.'), ('A', 'wide', 'ഇക്കാര്യം പലരും ശ്രദ്ധിക്കാറില്ലല്ലോ.')],
 'സ്റ്റാഫ് ഇല്ലെങ്കിലും ഷോപ്സ്\nആക്ട്\nരജിസ്ട്രേഷൻ നിർബന്ധമാണ്', topics.CTAS['co'][0], theme='tip',
 cap_ml='ജീവനക്കാർ ഇല്ലാത്ത കടകൾക്കും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ വേണോ എന്നറിയാമോ. ഈ വിവരം ഒരു പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do shops without staff need Shops Act registration? Share this with a friend starting a business.',
 cap_mg='Jeevanakkarkku illatha kadakkum Shops Act registration veno ennariyo. ee vivaram oru puthiya business thudanguna friend-inu ayachu kodukku.')

