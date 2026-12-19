# co: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kld035', 'new_shop', 'A', 'shop', 'കേരളത്തിൽ ഒരു കട തുടങ്ങാൻ ഏതൊക്കെ\nലൈസൻസ് വേണം?', [('A', 'wide', 'സുരേഷേ, കേരളത്തിൽ പുതിയ കട തുടങ്ങാൻ ഏതൊക്കെ ലൈസൻസ് വേണം?'), ('V', 'V', 'ബിനൂ, പ്രധാനമായി ലോക്കൽ ബോഡി ലൈസൻസും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും വേണം.'), ('A', 'A', 'ജിഎസ്ടി ഇതിൽ ഉൾപ്പെടുമോ?'), ('V', 'wide', 'ഇല്ല, ജിഎസ്ടി വേറെയാണ്, തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് നിർബന്ധമാണ്.'), ('V', 'V', 'പഞ്ചായത്ത്, മുനിസിപ്പാലിറ്റി അല്ലെങ്കിൽ കോർപ്പറേഷൻ അനുമതിയാണ് പ്രധാനം.'), ('A', 'wide', 'ഇത് എപ്പോൾ എടുക്കണം എന്ന് നോക്കാം.')],
 'കട തുടങ്ങും മുൻപ്\nലൈസൻസ് ഉറപ്പാക്കുക', topics.CTAS['co'][0], theme='faq',
 cap_ml='കേരളത്തിൽ പുതിയ കട തുടങ്ങുമ്പോൾ എടുക്കേണ്ട പ്രധാന ലൈസൻസുകൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know the essential licences needed to start a new shop in Kerala. Send this to friends planning to start a business.',
 cap_mg='Kerala-yil puthiya kada thudangumbol edukenda licences-ukal enthanennu nokku. Ee vivaram business thudangAN agrahikkunna koottukarkku ayachu kodukku.')

duo('kld036', 'town_business', 'A', 'office', 'കെ-സ്മാർട്ടിൽ ട്രേഡ് ലൈസൻസ് എങ്ങനെ\nഎടുക്കാം?', [('A', 'wide', 'രാഹുലേ, കെ-സ്മാർട്ടിൽ ട്രേഡ് ലൈസൻസ് എങ്ങനെ എടുക്കാം?'), ('V', 'V', 'നേഹേ, നഗരങ്ങളിലെ തദ്ദേശ സ്ഥാപനങ്ങളിൽ കെ-സ്മാർട്ട് പോർട്ടൽ വഴി അപേക്ഷിക്കാം.'), ('A', 'A', 'ഇത് ഓൺലൈൻ വഴി മാത്രമാണോ?'), ('V', 'wide', 'അതെ, എല്ലാ നടപടികളും ഓൺലൈൻ വഴിയാണ് ഇപ്പോൾ ചെയ്യുന്നത്.'), ('V', 'V', 'ആവശ്യമായ രേഖകൾ കൃത്യമായി അപ്\u200cലോഡ് ചെയ്യാൻ ശ്രദ്ധിക്കുക.'), ('A', 'wide', 'ഇത് ഏറെ എളുപ്പമാക്കിയിട്ടുണ്ട്.')],
 'കെ-സ്മാർട്ട് വഴി\nലൈസൻസ് എളുപ്പമാക്കാം', topics.CTAS['co'][1], theme='new',
 cap_ml='നഗരങ്ങളിൽ കെ-സ്മാർട്ട് പോർട്ടൽ വഴി ട്രേഡ് ലൈസൻസ് എങ്ങനെ എടുക്കാം എന്ന് അറിയാമോ? ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to get a trade licence through the K-SMART portal in towns. Send this to friends planning to start a business.',
 cap_mg='Nagarangalil K-SMART portal vazhi trade licence engane edukkanam ennu ariyamo? Ee vivaram business thudangAN agrahikkunna koottukarkku ayachu kodukku.')

duo('klt037', 'no_staff_shop', 'B', 'shop', '3 കാര്യം: സ്റ്റാഫ് ഇല്ലാത്ത കടയ്ക്ക്\nഷോപ്സ് ആക്ട് വേണോ?', [('A', 'wide', 'സുരേഷേ, സ്റ്റാഫ് ഇല്ലാത്ത കടയ്ക്ക് ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ വേണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും വേണം, തൊഴിലാളികൾ ഇല്ലെങ്കിലും ഈ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('A', 'A', 'ഇത് എപ്പോഴാണ് എടുക്കേണ്ടത്?'), ('V', 'wide', 'ബിസിനസ് തുടങ്ങി അറുപത് ദിവസത്തിനകം ഓൺലൈനായി ചെയ്യണം.'), ('V', 'V', 'എല്ലാ വർഷവും ഇത് കൃത്യമായി പുതുക്കാനും മറക്കരുത്.'), ('A', 'wide', 'ഇത് വളരെ ഉപകാരപ്രദമായ വിവരമാണ്.')],
 'സ്റ്റാഫ് ഇല്ലെങ്കിലും\nഷോപ്സ് ആക്ട് വേണം', topics.CTAS['co'][0], theme='tip',
 cap_ml='ജീവനക്കാർ ഇല്ലാത്ത കടകൾക്കും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ ആവശ്യമുണ്ടോ? ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Does a shop without staff need Shops Act registration? Send this to friends planning to start a business.',
 cap_mg='Jeevanakkarkkar illatha kadakkum Shops Act registration avashyam undo? Ee vivaram business thudangAN agrahikkunna koottukarkku ayachu kodukku.')

