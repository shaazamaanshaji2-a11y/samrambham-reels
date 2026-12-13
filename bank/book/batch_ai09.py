# book: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd039', 'clinic', 'A', 'office', 'ക്ലിനിക്കിൽ റിമൈൻഡർ നൽകി\nനോ-ഷോ കുറയ്ക്കാം', [('A', 'wide', 'രാഹുലേ, ബുക്ക് ചെയ്തിട്ട് ആളുകൾ വരാതിരിക്കുന്നത് വലിയ നഷ്ടമല്ലേ?'), ('V', 'V', 'നേഹേ, അപ്പോയിന്റ്മെന്റ് എടുത്തവർക്ക് കൃത്യസമയത്ത് മെസ്സേജ് പോകുന്ന സംവിധാനം ഉണ്ടല്ലോ.'), ('A', 'A', 'ഓട്ടോമാറ്റിക് റിമൈൻഡർ പോയാൽ അവർ വരാനുള്ള സാധ്യത കൂടുമോ?'), ('V', 'wide', 'തീർച്ചയായും, വരാൻ പറ്റാത്തവർ നേരത്തെ അറിയിക്കാനും ഇത് സഹായിക്കും.')],
 'കൃത്യമായ റിമൈൻഡർ\nനഷ്ടം ഒഴിവാക്കും', topics.CTAS['book'][0], theme='faq',
 cap_ml='കേരളത്തിലെ ക്ലിനിക്കുകളിൽ നോ-ഷോ കുറക്കാൻ ഓൺലൈൻ അപ്പോയിന്റ്മെന്റ് സിസ്റ്റം സഹായിക്കും. റിമൈൻഡറുകൾ കൃത്യമായി നൽകുന്നത് എങ്ങനെ എന്ന് അറിയണോ? കൂടുതൽ വിവരങ്ങൾക്കായി മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Reduce no-shows in your clinic with automated reminders. Learn how a booking system manages your schedule efficiently. Send a message for details.',
 cap_mg='Clinic-il no-show kurakkan online appointment system sahayikkum. Reminder nalkunnathine patti ariyan message cheyyu.')

duo('bkd040', 'salon', 'A', 'shop', 'സലൂണിൽ സ്ലോട്ട് ബുക്കിംഗ്\nഎങ്ങനെ തുടങ്ങാം?', [('A', 'wide', 'സുരേഷേ, കടയിൽ തിരക്ക് കൂടുമ്പോൾ കസ്റ്റമേഴ്സ് തിരിച്ചുപോകുന്നത് തടയാൻ വഴിയുണ്ടോ?'), ('V', 'V', 'ബിനൂ, ഓരോ സ്റ്റാഫിനും പ്രത്യേകമായി സമയം സെറ്റ് ചെയ്ത് ബുക്കിംഗ് നൽകാം.'), ('A', 'A', 'അപ്പോൾ അവർക്ക് ഇഷ്ടമുള്ള സമയം ഫോണിലൂടെ തന്നെ തിരഞ്ഞെടുക്കാമല്ലേ?'), ('V', 'wide', 'അതെ, സ്ലോട്ട് മുൻകൂട്ടി കാണുന്നത് കസ്റ്റമേഴ്സിനും ബിസിനസിനും ഒരുപോലെ നല്ലതാണ്.')],
 'കൃത്യമായ സ്ലോട്ട്\nതിരക്ക് ഒഴിവാക്കും', topics.CTAS['book'][0], theme='new',
 cap_ml='സലൂൺ ബിസിനസിൽ കസ്റ്റമർക്ക് ഇഷ്ടമുള്ള സ്ലോട്ട് ബുക്ക് ചെയ്യാൻ ഓൺലൈൻ സംവിധാനം ഒരുക്കാം. ഇത് സ്റ്റാഫ് മാനേജ്\u200cമെന്റ് എളുപ്പമാക്കും. കൂടുതൽ അറിയാൻ ബുക്കിംഗ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Allow customers to book their preferred slots at your salon online. This simplifies staff management and scheduling. Comment BOOKING to learn more.',
 cap_mg='Salon business-il customer-ku slot book cheyyan online system orukkam. Kooduthal ariyan BOOKING ennu comment cheyyu.')

duo('bkd042', 'tuition', 'B', 'classroom', 'ട്യൂഷൻ സെന്ററിൽ ബാച്ചുകൾ\nഎളുപ്പത്തിൽ മാനേജ് ചെയ്യാം', [('A', 'wide', 'ആദർശേ, ഓരോ ബാച്ചിലും എത്ര കുട്ടികൾ ഉണ്ടെന്ന് നോക്കാൻ എപ്പോഴും ബുക്ക് തുറക്കണം.'), ('V', 'V', 'നിമ്മീ, ഓൺലൈൻ പോർട്ടൽ ഉണ്ടെങ്കിൽ ബാക്കി ഉള്ള സീറ്റുകൾ കസ്റ്റമർക്ക് തന്നെ കാണാം.'), ('A', 'A', 'അപ്പോൾ ഡ്യൂപ്ലിക്കേറ്റ് ബുക്കിംഗ് വരാനുള്ള സാധ്യത ഇല്ലല്ലോ?'), ('V', 'wide', 'ഇല്ല, സീറ്റ് നിറഞ്ഞാൽ സിസ്റ്റം തനിയെ ആ സ്ലോട്ട് ബ്ലോക്ക് ചെയ്യും.')],
 'സീറ്റ് ലിമിറ്റ്\nസിസ്റ്റം നോക്കിക്കോളും', topics.CTAS['book'][0], theme='new',
 cap_ml='ട്യൂഷൻ സെന്ററുകളിലെ ബാച്ച് ബുക്കിംഗ് ഇനി ഓൺലൈൻ വഴി ലളിതമാക്കാം. സീറ്റ് ലഭ്യത അനുസരിച്ച് കുട്ടികൾക്ക് അഡ്മിഷൻ എടുക്കാൻ ഇത് സഹായിക്കും. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Simplify batch bookings for your tuition center online. This helps in tracking seat availability in real-time. Message us for more details.',
 cap_mg='Tuition center-ile batch booking ini online vazhi lalithamakkam. Kooduthal ariyan message cheyyu.')

duo('bkt044', 'salon', 'A', 'shop', '3 കാര്യം: സലൂൺ ബുക്കിംഗ്\nസിസ്റ്റം തുടങ്ങും മുൻപ്', [('A', 'wide', 'സുരേഷേ, സലൂണിന് ഒരു ബുക്കിംഗ് വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ബിനൂ, ആദ്യം ഓരോ സർവീസിനും എത്ര സമയം വേണമെന്ന് തീരുമാനിക്കണം.'), ('A', 'A', 'സ്റ്റാഫിന്റെ അവധി ദിവസങ്ങൾ ഇതിൽ മുൻകൂട്ടി നൽകാൻ പറ്റുമോ?'), ('V', 'wide', 'അതെ, അവധി ദിവസങ്ങളും ബ്രേക്ക് ടൈമും നോക്കി വേണം സ്ലോട്ട് നൽകാൻ.')],
 'കൃത്യമായ പ്ലാനിംഗ്\nനല്ല തുടക്കം', topics.CTAS['book'][0], theme='tip',
 cap_ml='സലൂണിനായി ഓൺലൈൻ ബുക്കിംഗ് തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. സർവീസ് സമയം, സ്റ്റാഫ് അവധി, ക്യാൻസലേഷൻ നിയമങ്ങൾ എന്നിവ ഇതിൽ പ്രധാനമാണ്. വിവരങ്ങൾക്കായി മെസ്സേജ് ചെയ്യൂ.',
 cap_en='3 things to consider before starting an online booking system for your salon. Service duration and staff schedules are key factors. Message us to learn more.',
 cap_mg='Salon-u vendi online booking thudangumbol sredhikkenda 3 karyangal. Kooduthal ariyan message cheyyu.')

