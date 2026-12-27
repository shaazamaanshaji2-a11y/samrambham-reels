# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd036', 'cloud_kitchen', 'A', 'teashop', 'ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ എന്തൊക്കെ വേണം?', [('A', 'wide', 'വിഷ്ണൂ, ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'അനൂ, ഓരോ യൂണിറ്റിനും പ്രത്യേകം എഫ്എസ്എസ്എഐ ലൈസൻസ് വേണം.'), ('A', 'A', 'ഒരു സ്ഥലത്ത് ഒന്നിൽ കൂടുതൽ ലൈസൻസ് കിട്ടുമോ?'), ('V', 'wide', 'ഇല്ല, ഒരു പ്രിമിസസിന് ഒരു ലൈസൻസ് മാത്രമേ നൽകൂ.'), ('V', 'V', 'ഡെലിവറി ആപ്പുകൾ ഈ നമ്പർ നിർബന്ധമായും ചോദിക്കും.'), ('A', 'wide', 'ഇപ്പോൾ തന്നെ ഞാൻ പോർട്ടൽ പരിശോധിക്കാം.')],
 'യൂണിറ്റുകൾക്ക് ലൈസൻസ്\nഉറപ്പാക്കുക\nഫോസ്കോസിൽ പരിശോധിക്കാം', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ എഫ്എസ്എസ്എഐ ലൈസൻസ് നിർബന്ധമാണ്. ഓരോ യൂണിറ്റിനും പ്രത്യേകം ലൈസൻസ് എടുക്കണം. ഡെലിവറി ആപ്പുകൾ ഈ നമ്പർ പരിശോധിക്കും.',
 cap_en='Cloud kitchens need an FSSAI license for each unit. Delivery apps require this number before listing.',
 cap_mg='Cloud kitchen thudangan FSSAI licence anivaryamanu. Ovvoru unitinum separate licence venam.')

duo('fsd037', 'packaged_food', 'A', 'shop', 'എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷനും ലൈസൻസും\nതമ്മിൽ എന്ത് വ്യത്യാസം?', [('A', 'wide', 'സുരേഷേ, എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷനും ലൈസൻസും തമ്മിൽ എന്ത് വ്യത്യാസം?'), ('V', 'V', 'ബിനൂ, ടേർണോവർ അനുസരിച്ചാണ് രജിസ്ട്രേഷനും ലൈസൻസും മാറുന്നത്.'), ('A', 'A', 'എത്ര തുക വരെയാണ് രജിസ്ട്രേഷൻ കിട്ടുക?'), ('V', 'wide', 'ഒന്നര കോടി രൂപ വരെ വിറ്റുവരവുള്ളവർക്ക് രജിസ്ട്രേഷൻ മതി.'), ('V', 'V', 'അതിന് മുകളിൽ ഉള്ളവർക്ക് സ്റ്റേറ്റ് ലൈസൻസ് എടുക്കേണ്ടി വരും.'), ('A', 'wide', 'ഈ പരിധി കൃത്യമായി നോക്കി ചെയ്യാം.')],
 'വിറ്റുവരവ് നോക്കി തിരഞ്ഞെടുക്കുക\nഫോസ്കോസ് പോർട്ടൽ നോക്കുക', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷനും ലൈസൻസും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? വിറ്റുവരവ് അനുസരിച്ചാണ് ഇത് തീരുമാനിക്കുന്നത്.',
 cap_en='Understand the difference between FSSAI registration and license based on your annual turnover.',
 cap_mg='FSSAI registrationum licencum thammilulla vyathyasam enthannu ariyuka. Turnover anusarichanu ithu marunnathu.')

duo('fst038', 'home_baker', 'A', 'home', '3 കാര്യം: ഹോം ബേക്കർമാർ അറിയാൻ', [('A', 'wide', 'അരുണേ, 3 കാര്യം: ഹോം ബേക്കർമാർ അറിയാൻ'), ('V', 'V', 'സ്നേഹേ, ഒന്ന്, എല്ലാ ഹോം ബേക്കർമാർക്കും എഫ്എസ്എസ്എഐ നിർബന്ധമാണ്.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, പാക്കറ്റിൽ പതിനാല് അക്ക നമ്പർ കൃത്യമായി പ്രിന്റ് ചെയ്യണം.'), ('V', 'V', 'മൂന്ന്, ലേബലിൽ ചേരുവകളും പോഷക വിവരങ്ങളും നൽകണം.'), ('A', 'wide', 'ഈ വിവരങ്ങൾ ശ്രദ്ധിച്ച് ലേബൽ തയ്യാറാക്കാം.')],
 'ഹോം ബേക്കേഴ്സ് ശ്രദ്ധിക്കുക\nലേബൽ നിയമങ്ങൾ പാലിക്കുക', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='ഹോം ബേക്കർമാർ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things every home baker should know about FSSAI compliance and labeling. Send this to a friend starting a food business.',
 cap_mg='Home bakers arinjirikkanulla three pradhana karyangal. Business thudangunna koottukaran ithu ayachu kodukku.')

