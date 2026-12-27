# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd037', 'proprietor_pg', 'B', 'shop', 'പ്രൊപ്രൈറ്റർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ\nകിട്ടുമോ?', [('A', 'wide', 'സുരേഷേ, പ്രൊപ്രൈറ്റർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടുമോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും, പ്രൊപ്രൈറ്റർമാർക്കും പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടും.'), ('A', 'A', 'അതിന് എന്തൊക്കെ രേഖകൾ വേണം?'), ('V', 'wide', 'ഐഡി പ്രൂഫ്, അഡ്രസ് പ്രൂഫ്, ബിസിനസ് പ്രൂഫ് പിന്നെ ബാങ്ക് ഡീറ്റെയിൽസ് വേണം.'), ('V', 'V', 'എല്ലാ രേഖകളിലെയും പേരും പാനും ഒരേപോലെ ആയിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ഈ രേഖകൾ ഉടൻ ശരിയാക്കാം.')],
 'പേരും പാനും ഒരേപോലെ\nനൽകുക.\nഇത് ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.', topics.CTAS['pg'][1], theme='faq',
 cap_ml='പ്രൊപ്രൈറ്റർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടുമോ? ആവശ്യമായ രേഖകൾ എന്തൊക്കെയാണെന്ന് അറിയാം.',
 cap_en='Can a proprietor get a payment gateway? Know the required documents.',
 cap_mg='Proprietorkku payment gateway kittumo? Avasyamaya rekhakal enthennanu ariyam. Ithu business thudangunna koottukarkku ayachu kodukkoo.')

duo('pgd038', 'online_seller_pg', 'A', 'office', 'യുപിഐ ലിങ്കും പേയ്മെന്റ് ഗേറ്റ്\u200cവേയും\nതമ്മിൽ എന്ത് വ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, യുപിഐ ലിങ്കും പേയ്മെന്റ് ഗേറ്റ്\u200cവേയും തമ്മിൽ എന്ത് വ്യത്യാസം?'), ('V', 'V', 'നേഹേ, രണ്ടും പണം വാങ്ങാനാണ്, പക്ഷെ പ്രൊസീജർ വ്യത്യാസമുണ്ട്.'), ('A', 'A', 'ഏതാണ് ഓൺലൈൻ ബിസിനസിന് നല്ലത്?'), ('V', 'wide', 'ഗേറ്റ്\u200cവേയ്ക്ക് കൃത്യമായ കെവൈസി വെരിഫിക്കേഷൻ വേണം.'), ('V', 'V', 'ബാങ്ക് അക്കൗണ്ടും പാനും ബിസിനസ് പേരും ഒരേപോലെ ആയിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇത് പരിശോധിച്ചു നോക്കാം.')],
 'വ്യത്യാസങ്ങൾ അറിഞ്ഞു മാത്രം\nഅപേക്ഷിക്കുക.', topics.CTAS['pg'][0], theme='crm',
 cap_ml='യുപിഐ ലിങ്കും പേയ്മെന്റ് ഗേറ്റ്\u200cവേയും തമ്മിലുള്ള വ്യത്യാസങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='What is the difference between UPI link and payment gateway?',
 cap_mg='UPI linkum payment gatewayum thammilulla vyathyasangal enthennanu?')

duo('pgt039', 'new_company_pg', 'A', 'home', '3 കാര്യം: പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ\nനൽകാൻ', [('A', 'wide', 'അരുണേ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യം എന്താണ്?'), ('V', 'V', 'സ്നേഹേ, ഒന്ന്, ബാങ്ക് അക്കൗണ്ടും ബിസിനസ് പേരും ഒരേപോലെ ആകണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, ഐഡി പ്രൂഫും അഡ്രസ് പ്രൂഫും കൃത്യമായി നൽകുക.'), ('V', 'V', 'മൂന്ന്, പാനും രജിസ്ട്രേഷനും തമ്മിൽ വിവരങ്ങൾ ഒത്തുപോകണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഞാൻ ശ്രദ്ധിക്കാം.')],
 'കൃത്യമായ രേഖകൾ നൽകുക\nഅപേക്ഷ തള്ളാതിരിക്കാൻ.', topics.CTAS['pg'][1], theme='tip',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ.',
 cap_en='Three things to keep in mind while applying for a payment gateway.',
 cap_mg='Payment gateway abpeksha nalkumbol shraddhikkenda moonnu karyangal.')

