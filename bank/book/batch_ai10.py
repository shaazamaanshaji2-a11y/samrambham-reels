# book: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd045', 'clinic', 'B', 'office', 'ക്ലിനിക്കിൽ നോ-ഷോ കുറയ്ക്കാൻ \nറിമൈൻഡർ വഴി സാധിക്കുമോ?', [('A', 'wide', 'രാഹുലേ, ബുക്ക് ചെയ്തിട്ട് വരാത്തവർ കാരണം ഒരുപാട് സമയം നഷ്ടമാകുന്നുണ്ട്.'), ('V', 'V', 'നേഹേ, ഓട്ടോമാറ്റിക് റിമൈൻഡറുകൾ വഴി ഇത് ഒരു പരിധിവരെ തടയാൻ കഴിയും.'), ('A', 'A', 'അപ്പോയിന്റ്മെന്റിന് മുൻപേ കസ്റ്റമർക്ക് നോട്ടിഫിക്കേഷൻ അയക്കുന്നതാണ് ഇതിന്റെ രീതി.'), ('V', 'wide', 'കൃത്യസമയത്ത് വിവരം അറിയിച്ചാൽ ആളുകൾ വരാനുള്ള സാധ്യത കൂടും.')],
 'സമയം ലാഭിക്കാൻ \nറിമൈൻഡറുകൾ സഹായിക്കും', topics.CTAS['book'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ക്ലിനിക്കിൽ ബുക്കിംഗ് സിസ്റ്റം ഉണ്ടോ? റിമൈൻഡറുകൾ നൽകുന്നതിനെക്കുറിച്ച് നിങ്ങൾ ചിന്തിച്ചിട്ടുണ്ടോ?',
 cap_en='Do you have a booking system for your clinic? Have you thought about automated reminders?',
 cap_mg='Ningalude clinic-il booking system undo? Reminders nalkunnathine kurichu chinthichittundo?')

duo('bkd046', 'salon', 'A', 'shop', 'സലൂണിൽ സ്ലോട്ട് ബുക്കിംഗ് \nസെറ്റ് ചെയ്യാൻ എന്തൊക്കെ വേണം?', [('A', 'wide', 'സുരേഷേ, വെബ്സൈറ്റിൽ ഓരോ സ്റ്റാഫിനും പ്രത്യേകം സ്ലോട്ടുകൾ നൽകാൻ പറ്റുമോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, സ്റ്റാഫിന്റെ എണ്ണവും ഓരോ സർവീസിന്റെ സമയവും നോക്കിയാണ് ഇത് തീരുമാനിക്കുന്നത്.'), ('A', 'A', 'ക്യാൻസലേഷൻ നിയമങ്ങളും മുൻകൂട്ടി നിശ്ചയിച്ചാൽ കാര്യങ്ങൾ എളുപ്പമാകും.'), ('V', 'wide', 'ഓരോ സർവീസിനും എടുക്കുന്ന സമയം അനുസരിച്ച് സ്ലോട്ടുകൾ ക്രമീകരിക്കാം.')],
 'കൃത്യമായ സ്ലോട്ടുകൾ \nബിസിനസ് എളുപ്പമാക്കും', topics.CTAS['book'][0], theme='faq',
 cap_ml='സലൂൺ ബിസിനസ്സിൽ സ്ലോട്ട് ബുക്കിംഗ് കൊണ്ടുവരുന്നത് എങ്ങനെയെന്ന് അറിയണോ? സർവീസുകൾ കൃത്യമായി മാനേജ് ചെയ്യാം.',
 cap_en='Want to know how to bring slot booking to your salon business? Manage services accurately.',
 cap_mg='Salon business-il slot booking konduvarunnathu enganeyennu ariyano? Services krithyamayi manage cheyyam.')

duo('bkd047', 'tuition', 'B', 'classroom', 'ഫോണിൽ ബുക്കിംഗ് എടുത്ത് \nമടുത്ത ട്യൂഷൻ സെന്ററുകൾ ഉണ്ടോ?', [('A', 'wide', 'ആദർശേ, ഓരോ ബാച്ചിനും കുട്ടികളെ ചേർക്കാൻ എപ്പോഴും ഫോൺ വിളിക്കുന്നത് ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'നിമ്മീ, ഒരു ഓൺലൈൻ പോർട്ടൽ വഴി കുട്ടികൾക്ക് നേരിട്ട് സ്ലോട്ടുകൾ തിരഞ്ഞെടുക്കാം.'), ('A', 'A', 'ബാച്ചിലെ ഒഴിവുകൾ തത്സമയം കാണാൻ കഴിഞ്ഞാൽ അനാവശ്യ കോളുകൾ ഒഴിവാക്കാം.'), ('V', 'wide', 'ഡിജിറ്റൽ സിസ്റ്റം വഴി അഡ്മിഷൻ പ്രോസസ്സ് വേഗത്തിലാക്കാൻ സാധിക്കും.')],
 'അനാവശ്യ കോളുകൾ ഒഴിവാക്കി \nസമയം ലാഭിക്കാം', topics.CTAS['book'][0], theme='crm',
 cap_ml='ട്യൂഷൻ സെന്ററുകൾക്ക് ഒരു ഓൺലൈൻ അഡ്മിഷൻ പോർട്ടൽ ആവശ്യമുണ്ടോ? കൂടുതൽ വിവരങ്ങൾക്കായി കമന്റ് ചെയ്യൂ.',
 cap_en='Do tuition centers need an online admission portal? Comment for more details.',
 cap_mg='Tuition center-ukalkku oru online admission portal aavashyamundo? Kooduthal vivarangalkkayi comment cheyyoo.')

duo('bkd049', 'consultant', 'B', 'office', 'കൺസൾട്ടന്റിന് ഓൺലൈൻ ബുക്കിംഗ് \nവഴി എന്താണ് ഗുണം?', [('A', 'wide', 'രാഹുലേ, എന്റെ ഒഴിവുള്ള സമയം കസ്റ്റമർക്ക് എങ്ങനെ കാണാൻ സാധിക്കും?'), ('V', 'V', 'നേഹേ, നിങ്ങളുടെ കലണ്ടർ വെബ്സൈറ്റുമായി ബന്ധിപ്പിച്ചാൽ അവർക്ക് നേരിട്ട് സമയം തിരഞ്ഞെടുക്കാം.'), ('A', 'A', 'ഓരോ മീറ്റിംഗിനും നിശ്ചിത സമയം മാറ്റിവെക്കാൻ ഇതിലൂടെ സാധിക്കും.'), ('V', 'wide', 'വ്യക്തിഗതമായ പ്ലാനിംഗിന് ഇത്തരം സിസ്റ്റങ്ങൾ വലിയ സഹായമാണ്.')],
 'കലണ്ടർ സിൻക് ചെയ്ത് \nഷെഡ്യൂൾ കൃത്യമാക്കാം', topics.CTAS['book'][0], theme='faq',
 cap_ml='കൺസൾട്ടന്റുമാർക്ക് അവരുടെ സമയം ഫലപ്രദമായി ഉപയോഗിക്കാൻ ഒരു ഓൺലൈൻ കലണ്ടർ സഹായിക്കും. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='An online calendar helps consultants use their time effectively. Tell us your opinion.',
 cap_mg='Consultant-umarkku avarude samayam phalapradhamayi upayogikkan oru online calendar sahayikkum. Ningalude abhiprayam parayu.')

duo('bkd050', 'salon', 'B', 'shop', 'കട തുടങ്ങാൻ പോകുന്നവർക്ക് \nബുക്കിംഗ് സിസ്റ്റം ആവശ്യമാണോ?', [('A', 'wide', 'സുരേഷേ, പുതിയ ഷോപ്പ് തുടങ്ങുമ്പോൾ തന്നെ വെബ്സൈറ്റ് വേണോ?'), ('V', 'V', 'ബിനൂ, തിരക്ക് നിയന്ത്രിക്കാനും കസ്റ്റമർക്ക് നല്ല അനുഭവം നൽകാനും ഇത് നല്ലതാണ്.'), ('A', 'A', 'ആദ്യമേ ഒരു സിസ്റ്റം ഉണ്ടെങ്കിൽ ബിസിനസ് വളരുന്നതിനനുസരിച്ച് മാറ്റങ്ങൾ വരുത്താം.'), ('V', 'wide', 'ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന \nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['book'][0], theme='new',
 cap_ml='പുതിയതായി ഷോപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this video to your friend who is starting a new shop.',
 cap_mg='Puthiyathayi shop thudangunna ningalude suhruthinu ee video ayachu kodukkoo.')

duo('bkt051', 'clinic', 'B', 'office', '3 കാര്യം: ബുക്കിംഗ് സിസ്റ്റം \nതുടങ്ങും മുൻപ് ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'രാഹുലേ, വെബ്സൈറ്റിൽ ബുക്കിംഗ് തുടങ്ങുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, ആദ്യം നിങ്ങളുടെ സ്ലോട്ട് ദൈർഘ്യം എത്രയാണെന്ന് തീരുമാനിക്കണം.'), ('A', 'A', 'രണ്ടാമത് സ്റ്റാഫ് കലണ്ടറുകളും മൂന്നാമത് ക്യാൻസലേഷൻ റൂളുകളും കൃത്യമാക്കണം.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ വ്യക്തമായാൽ സിസ്റ്റം കൃത്യമായി പ്രവർത്തിക്കും.')],
 'പ്ലാനിംഗ് ഉണ്ടെങ്കിൽ \nഎല്ലാം എളുപ്പമാകും', topics.CTAS['book'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ ക്ലിനിക്കിലോ സലൂണിലോ ബുക്കിംഗ് സിസ്റ്റം തുടങ്ങാൻ ഉദ്ദേശിക്കുന്നുണ്ടോ? ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ.',
 cap_en='Are you planning to start a booking system in your clinic or salon? Keep these things in mind.',
 cap_mg='Ningalude clinic-ilo salon-ilo booking system thudangan uddheshikkunnundo? Ee karyangal shraddhikkoo.')

