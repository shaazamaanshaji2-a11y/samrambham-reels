# co: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kld007', 'town_business', 'A', 'office', 'നഗരങ്ങളിൽ ട്രേഡ് ലൈസൻസ് എടുക്കുന്നത്\nഎങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, നഗരസഭ പരിധിയിൽ കട തുടങ്ങുമ്പോൾ ലൈസൻസ് എവിടെയാണ് അപേക്ഷിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, മുനിസിപ്പാലിറ്റികളിലും കോർപ്പറേഷനുകളിലും കെ-സ്മാർട്ട് പോർട്ടൽ വഴിയാണ് അപേക്ഷ നൽകേണ്ടത്.'), ('A', 'A', 'ഓൺലൈൻ ആയി അപേക്ഷിച്ചാൽ മതിയോ?'), ('V', 'wide', 'അതെ, കെ-സ്മാർട്ടിൽ രജിസ്റ്റർ ചെയ്ത് വിവരങ്ങളും രേഖകളും സമർപ്പിക്കാം.'), ('V', 'V', 'ജിഎസ്ടി ഉണ്ടെങ്കിലും തദ്ദേശ സ്ഥാപനത്തിന്റെ ഈ ലൈസൻസ് നിർബന്ധമാണ്.'), ('A', 'wide', 'ഇപ്പോൾ കാര്യങ്ങൾ കൂടുതൽ എളുപ്പമായല്ലോ.')],
 'കട തുടങ്ങുന്ന സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['co'][1], theme='faq',
 cap_ml='നഗരങ്ങളിൽ പുതിയ കടയോ സ്ഥാപനമോ തുടങ്ങുമ്പോൾ തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് അത്യന്താപേക്ഷിതമാണ്. കെ-സ്മാർട്ട് പോർട്ടൽ വഴി ഇതിനായി അപേക്ഷിക്കാം. കട തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Learn how to get a trade licence through K-SMART for businesses in Kerala municipalities and corporations. Send this to a friend starting a shop.',
 cap_mg='Nagarangalil puthiya kada thudangubol local body licence edukkan K-SMART portal vazhi apekshikyam. Kada thudangan ulla koottukaranu ithu ayachukodukku.')

duo('kld008', 'no_staff_shop', 'A', 'shop', 'ആളില്ലാത്ത കടയ്ക്ക് ഷോപ്സ് ആക്ട് വേണോ?', [('A', 'wide', 'സുരേഷേ, ഞാൻ തനിയെ നടത്തുന്ന കടയ്ക്ക് ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ വേണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും വേണം, ജീവനക്കാർ ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കണം.'), ('A', 'A', 'എപ്പോഴാണ് ഇതിന് അപേക്ഷിക്കേണ്ടത്?'), ('V', 'wide', 'സ്ഥാപനം തുടങ്ങി അറുപത് ദിവസത്തിനകം എൽസിഎഎസ് പോർട്ടൽ വഴി അപേക്ഷിക്കണം.'), ('V', 'V', 'തദ്ദേശ സ്ഥാപനത്തിൽ നിന്നുള്ള ലൈസൻസ് കോപ്പി ഇതിനായി സമർപ്പിക്കണം.'), ('A', 'wide', 'ഉടൻ തന്നെ ഓൺലൈനായി അപേക്ഷിക്കാം.')],
 'ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ\nഎല്ലാവർക്കും നിർബന്ധമാണ്', topics.CTAS['co'][0], theme='crm',
 cap_ml='കേരളത്തിൽ ജീവനക്കാർ ഇല്ലാത്ത ചെറിയ കടകൾക്കും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. ബിസിനസ് തുടങ്ങി 60 ദിവസത്തിനകം എൽസിഎഎസ് പോർട്ടൽ വഴി ഓൺലൈനായി അപേക്ഷിക്കണം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ?',
 cap_en='Shops and Commercial Establishments Act registration is mandatory in Kerala even if you have no employees. Apply online via LCAS within 60 days. Have questions?',
 cap_mg='Kerala-yil staff illatha kadakalikkum Shops Act registration nirbandham aanu. 60 divasathinakam LCAS portal vazhi apekshikyam. Ningaludeya doubts comment cheyyu?')

duo('klt009', 'salaried_staff_kl', 'A', 'cafe', '3 കാര്യങ്ങൾ: ഷോപ്സ് ലൈസൻസ്\nപുതുക്കുമ്പോൾ', [('A', 'wide', 'റോഷാ, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ പുതുക്കാൻ വൈകിയാൽ പ്രയാസമാകുമോ?'), ('V', 'V', 'ആൽവിനേ, കാലാവധി തീരുന്നതിന് മുപ്പത് ദിവസം മുമ്പെങ്കിലും പുതുക്കാൻ അപേക്ഷിക്കണം.'), ('A', 'A', 'അപ്പോൾ വേഗത്തിൽ പുതുക്കി കിട്ടുമോ?'), ('V', 'wide', 'കൃത്യസമയത്ത് അപേക്ഷിച്ചാൽ എൽസിഎഎസ് പോർട്ടൽ വഴി സ്വയം പുതുക്കപ്പെടും.'), ('V', 'V', 'ഓരോ വർഷവും ലൈസൻസ് പുതുക്കാൻ ഓർമ്മ വേണം.'), ('A', 'wide', 'കലണ്ടറിൽ തീയതി അടയാളപ്പെടുത്തി വെക്കാം.')],
 'കൃത്യസമയത്ത് പുതുക്കൂ\nതടസ്സങ്ങൾ ഒഴിവാക്കൂ', topics.CTAS['co'][0], theme='tip',
 cap_ml='ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ പുതുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. കാലാവധി തീരുന്നതിന് 30 ദിവസം മുമ്പ് അപേക്ഷിച്ചാൽ വേഗത്തിൽ പ്രക്രിയ പൂർത്തിയാകും. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ?',
 cap_en='Important tips for renewing your Shops and Commercial Establishments Act registration in Kerala. Apply at least 30 days before expiry via LCAS. Comment for more details.',
 cap_mg='Shops Act registration renew cheyyumbol sradhikkaam. Expiry-kku 30 divasam munpu LCAS portal vazhi apekshikyam. Kooduthal ariyan comment cheyyu?')

