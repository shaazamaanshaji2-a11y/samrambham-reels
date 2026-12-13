# book: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd034', 'clinic', 'A', 'office', 'ക്ലിനിക്കിന് ഓൺലൈൻ അപ്പോയിന്റ്മെന്റ്\nസിസ്റ്റം എങ്ങനെ വർക്ക് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, ക്ലിനിക്കിൽ പേഷ്യന്റ്സ് വരുന്നത് മാനേജ് ചെയ്യാൻ നല്ല ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'നേഹേ, ഓൺലൈൻ ലിങ്ക് വഴി അവർക്ക് തന്നെ സ്ലോട്ട് എടുക്കാൻ പറ്റില്ലേ?'), ('A', 'A', 'പറ്റും, ഡോക്ടറുടെ സമയം നോക്കി അവർക്ക് ബുക്ക് ചെയ്യാം, കൺഫർമേഷൻ മെസ്സേജും പോകും.'), ('V', 'wide', 'തിരക്ക് ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.')],
 'സിസ്റ്റം വന്നാൽ\nതിരക്ക് കുറക്കാം', topics.CTAS['book'][0], theme='new',
 cap_ml='ക്ലിനിക് ബുക്കിംഗ് സിസ്റ്റം എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്ന് നോക്കാം. പേഷ്യന്റ്സിന് നേരിട്ട് സമയം തിരഞ്ഞെടുക്കാൻ ഇത് സഹായിക്കും. ഇത് നിങ്ങളുടെ ബിസിനസ്സിന് ഗുണകരമാകുമോ?',
 cap_en='Learn how clinic appointment systems work in Kerala. Let patients pick their own slots easily. Is this useful for your practice?',
 cap_mg='Clinic booking system engane work cheyyum ennu nokkam. Patientsnu nerittu samayam thiranjedukkan ithu sahayikkum. Ith ninkalude businessnu gunakaramaakumo?')

duo('bkd035', 'tuition', 'A', 'classroom', 'ട്യൂഷൻ സെന്ററിൽ സ്ലോട്ട് ബുക്കിംഗ്\nഎങ്ങനെ കൊണ്ടുവരാം?', [('A', 'wide', 'ആദർശേ, കുട്ടികളുടെ ബാച്ച് ഓരോ ദിവസവും മാറുന്നത് കൺഫ്യൂഷൻ ഉണ്ടാക്കുന്നു.'), ('V', 'V', 'നിമ്മീ, ഓരോ ബാച്ചിലും എത്ര സീറ്റ് ഉണ്ടെന്ന് വെബ്സൈറ്റിൽ കാണിച്ചാൽ പോരെ?'), ('A', 'A', 'അതെ, സീറ്റ് ഉള്ള ബാച്ചിൽ മാത്രം അവർക്ക് ബുക്ക് ചെയ്യാൻ പറ്റും.'), ('V', 'wide', 'അഡ്മിൻ വർക്ക് പകുതി കുറയും.')],
 'ബാച്ച് മാനേജ്\u200cമെന്റ്\nഇനി എളുപ്പമാക്കാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='ട്യൂഷൻ സെന്ററിലെ ബാച്ചുകൾ എളുപ്പത്തിൽ മാനേജ് ചെയ്യാം. ഓരോ സ്ലോട്ടിലും ഉള്ള സീറ്റുകൾ കുട്ടികൾക്ക് തന്നെ കാണാൻ സാധിക്കും. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇത് വേണോ?',
 cap_en='Manage tuition batches easily with slot booking. Let students see available seats in each batch. Do you need this for your center?',
 cap_mg='Tuition center-ile batches eluppathil manage cheyyam. Oro slot-ilulla seatukal kuttikalkku thanne kaanan sadhikkum. Ningalude sthapanathil ithu veno?')

duo('bkd036', 'homestay', 'A', 'hotellobby', 'ഹോംസ്റ്റേയിൽ അഡ്വാൻസ് പേമെന്റ്\nനിർബന്ധമാണോ?', [('A', 'wide', 'ജെയ്സൺ, ഗസ്റ്റ് ബുക്ക് ചെയ്തിട്ട് വരാതിരുന്നാൽ ആ റൂം വെറുതെ കിടക്കില്ലേ?'), ('V', 'V', 'നീതൂ, ബുക്കിംഗ് സമയത്ത് കുറഞ്ഞ തുക അഡ്വാൻസ് വാങ്ങുന്നത് ഒഴിവാക്കാൻ പറ്റില്ല.'), ('A', 'A', 'ഇത് ഓരോ ബിസിനസ്സിന്റെയും പോളിസി അനുസരിച്ചാണ് തീരുമാനിക്കുന്നത്.'), ('V', 'wide', 'ക്യാൻസലേഷൻ റൂൾസ് കൃത്യമായിരിക്കണം.')],
 'ബുക്കിംഗ് പോളിസി\nനേരത്തെ തീരുമാനിക്കൂ', topics.CTAS['book'][0], theme='new',
 cap_ml='ഹോംസ്റ്റേ ബിസിനസ്സിൽ ബുക്കിംഗ് ഉറപ്പാക്കാൻ അഡ്വാൻസ് വാങ്ങുന്നതിനെ കുറിച്ച് അറിയുക. ഇത് നിങ്ങളുടെ പോളിസി അനുസരിച്ച് തീരുമാനിക്കാം. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Learn about taking advance payments for homestay bookings in Kerala. This depends on your business policy. What is your opinion?',
 cap_mg='Homestay business-il booking urappakkan advance vangunnathine kurichu ariyuka. Ith ningalude policy anusarichu theerumanikkam. Ningalude abhiprayam enthanu?')

duo('bkd038', 'clinic', 'A', 'teashop', 'ഡോക്ടറുടെ സമയം എങ്ങനെ\nഓൺലൈനിൽ കാണിക്കാം?', [('A', 'wide', 'വിഷ്ണൂ, ഡോക്ടർ ഉള്ള സമയം മാത്രം പേഷ്യന്റ്സ് ബുക്ക് ചെയ്യണമെന്ന് നിർബന്ധമുണ്ട്.'), ('V', 'V', 'അനൂ, സ്റ്റാഫ് കലണ്ടർ സിസ്റ്റം വഴി ഇത് എളുപ്പത്തിൽ നിയന്ത്രിക്കാം.'), ('A', 'A', 'അവധി ദിവസങ്ങൾ മുൻകൂട്ടി ബ്ലോക്ക് ചെയ്യാനും ഇതിൽ ഓപ്ഷൻ ഉണ്ട്.'), ('V', 'wide', 'കൺഫ്യൂഷൻ ഇല്ലാതെ മാനേജ് ചെയ്യാം.')],
 'സമയം കൃത്യമായി\nമാനേജ് ചെയ്യാം', topics.CTAS['book'][0], theme='faq',
 cap_ml='ഡോക്ടർമാരുടെ സമയം കൃത്യമായി ഓൺലൈനിൽ കാണിക്കാൻ കലണ്ടർ സിസ്റ്റം സഹായിക്കും. അവധി ദിവസങ്ങൾ എളുപ്പത്തിൽ ബ്ലോക്ക് ചെയ്യാം. ഇത് നിങ്ങളുടെ ക്ലിനിക്കിന് ആവശ്യമാണോ?',
 cap_en='Show doctor availability accurately online using a calendar system. Block holidays easily. Is this required for your clinic?',
 cap_mg='Doctor-marude samayam krithyamayi online-il kaanikkan calendar system sahayikkum. Avadhi divasangal eluppathil block cheyyam. Ith ningalude clinic-nu aavashyamano?')

