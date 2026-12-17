# co: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kld011', 'new_shop', 'B', 'shop', 'കുടിയാനില്\u200d കട തുടങ്ങാന്\u200d ഏത് ലൈസൻസ്\nവേണം?', [('A', 'wide', 'സുരേഷേ, കുടിയാനില്\u200d കട തുടങ്ങാന്\u200d ഏത് ലൈസൻസ് വേണം?'), ('V', 'V', 'ബിനൂ, ലോക്കല്\u200d ബോഡി ലൈസൻസ്, ഷോപ്സ് ആക്റ്റ് രജിസ്ട്രേഷന്\u200d ആവശ്യമാണ്.'), ('A', 'A', 'ഇവ രണ്ടും ഒരുമിച്ച് എവിടെ അപേക്ഷിക്കാം?'), ('V', 'wide', 'K‑SMART പോർട്ടലോ മുനിസിപ്പാലിറ്റി വെബ്സൈറ്റോ വഴി ഓണ്\u200dലൈന്\u200d അപേക്ഷ.'), ('V', 'V', '60 ദിവസത്തിനുള്ളില്\u200d രജിസ്ട്രേഷന്\u200d പൂർത്തിയാക്കി, സര്\u200dട്ടിഫിക്കറ്റ്\u200c വര്\u200dഷംതോറും പുതുക്കണം.'), ('A', 'wide', 'ഇപ്പൊള്\u200d പ്ലാന്\u200d തയ്യാറാക്കി അപേക്ഷിക്കും.')],
 'ലൈസന്\u200dസ് ഇല്ലാതെ കട തുറക്കില്ല\nപുതുക്കല്\u200d മറക്കരുത്', topics.CTAS['co'][0], theme='faq',
 cap_ml='ഒരു കട തുടങ്ങുമ്പോൾ ലൈസൻസ്, GST, ഷോപ്സ് ആക്റ്റ് എന്നിവ അറിയണം. അപേക്ഷകൾ ഓൺലൈൻ ആയി എളുപ്പത്തിൽ പൂർത്തിയാക്കാം. നിങ്ങളുടെ സംശയങ്ങൾ എന്താണ്?',
 cap_en='When starting a shop, know about licence, GST and Shops Act. Applications can be completed online easily. What doubts do you have?',
 cap_mg='Oru kad thudangumbol licence, GST, shops act ariyanam. Application online easy aakum. Any doubts?')

duo('klt012', 'no_staff_shop', 'A', 'shop', '3 കാര്യങ്ങൾ: സ്റ്റാഫില്ലാത്ത കടയുടെ\nലൈസൻസ്?', [('A', 'wide', 'സുരേഷേ, 3 കാര്യങ്ങൾ: സ്റ്റാഫില്ലാത്ത കടയുടെ ലൈസൻസ്?'), ('V', 'V', 'ബിനൂ, ഷോപ്സ് ആക്റ്റ് രജിസ്ട്രേഷൻ എല്ലാത്തിനും ആവശ്യമാണ്, തൊഴിലാളി ഇല്ലെങ്കിലും.'), ('A', 'A', 'എന്തുകൊണ്ട്?'), ('V', 'wide', 'നിയമപരമായ ആവശ്യകതയും, പ്രൊഫഷണല്\u200d ടാക്\u200cസ്\u200c കൂടെ.'), ('V', 'V', 'LCAS-ല്\u200d 60 ദിവസത്തിനുള്ളില്\u200d അപേക്ഷ, വര്\u200dഷംതോറും പുതുക്കണം.'), ('A', 'wide', 'ഇത് എന്റെ സഹോദരന്\u200d ഗൾഫില്\u200d അയയ്ക്കണം.')],
 'റജിസ്ട്രേഷൻ = സുരക്ഷ\nപുതുക്കല്\u200d = തുടരൽ', topics.CTAS['co'][1], theme='tip',
 cap_ml='സ്റ്റാഫില്ലാത്ത കടയ്ക്ക് രജിസ്ട്രേഷൻ അനിവാര്യമാണ്, നിയമപരമായ സുരക്ഷ നൽകും. LCAS-ൽ ഓൺലൈൻ അപേക്ഷിച്ച് പുതുക്കൽ മറക്കരുത്. ഗൾഫിലെ സഹോദരന്\u200d ഇത് അയക്കൂ!',
 cap_en='Even a shop without staff needs registration for legal safety. Apply online via LCAS and don’t miss renewal. Send this to your brother in the Gulf!',
 cap_mg='Staff illaatha shopinu registration mandatory aakum, legal safety. LCAS il online apply cheyyuka, renewal miss cheyyaruth. Gulf il brotherinu send cheyyuka!')

