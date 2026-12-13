# qr: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd001', 'cafe', 'B', 'cafe', 'മെനു മാറ്റുമ്പോൾ പ്രിന്റ് ടാക്കേണ്ടേ?', [('A', 'wide', 'റോഷാ, പ്രെപ്പർട്ട് മെനു മാറ്റുമ്പോൾ പേപ്പർ വേസ്റ്റ്.'), ('V', 'V', 'ആൽവിനേ, എങ്കിൽ എങ്ങനെയാ നോട്ടിസ് ചെയ്യിക്കേണ്ടത്?'), ('A', 'A', 'ക്യൂആർ കോഡ് സ്ക്രീനിലേക്ക് ലിങ്ക് ചെയ്യൂ, ഡാറ്റ മാറ്റിയാൽ മതി.'), ('V', 'wide', 'പേപ്പർ ഇല്ലാതെ, വേഗത്തിൽ മാറ്റം വരുത്താം.')],
 'ഡിജിറ്റൽ മെനു\nസമയം ലാഭിക്കും.', topics.CTAS['qr'][0], theme='faq',
 cap_ml='കഫെയുടെ മെനു മാറ്റുമ്പോൾ പേപ്പർ പ്രിന്റ് ചെയ്യാൻ വേദനിക്കുന്നുണ്ടോ? ക്യൂആർ കോഡ് ഉപയോഗിച്ച് ഡിജിറ്റൽ മെനു വികസിപ്പിക്കാം. നിങ്ങളുടെ ബിസിനസിലും ഇത് ചെയ്യാൻ മനസിലായോ?',
 cap_en='Tired of reprinting paper menus for your cafe? A QR code can link to a digital menu that updates instantly. Do you want to try this in your business?',
 cap_mg='Kafe-ude menu mattumbol paper print cheyyaana vedanikkoondu? QR code upayogikil digital menu vikashippikkam. Ningalkude business-ilum idu cheyyaana manasillaayo?')

duo('qrd002', 'restaurant', 'A', 'canteen', 'ക്യൂആർ സ്കാനായ്\u200cതോട്ടേ ഓർഡർ വരൂ?', [('A', 'wide', 'അമലേ, സ്ക്രീനിൽ കണ്ടപ്പോൾ ഓർഡർ ചെയ്യാൻ വേടില്ലേ?'), ('V', 'V', 'ആതിരേ, അതെ, ലിങ്ക് ചെയ്താൽ നേരിട്ട് അപ്പിലേക്ക് പോകും.'), ('A', 'A', 'ഓർഡർ ഫോം അല്ല, നേരിട്ട് ആപ്പിലേക്കോ വാട്സ്ആപ്പിലേക്കോ.'), ('V', 'wide', 'കമ്യൂണിക്കേഷൻ ലേറ്റൻസി ഇല്ലാതെ ചെയ്യാം.')],
 'സ്ക്രീനിൽ നിന്ന്\nനേരിട്ട് ഓർഡർ.', topics.CTAS['qr'][0], theme='new',
 cap_ml='ക്യൂആർ കോഡ് സ്കാൻ ചെയ്യുമ്പോൾ നേരിട്ട് ഓർഡർ ചെയ്യാൻ കഴിയുമോ? യെസ്, ലിങ്ക് ചെയ്താൽ ഒരു മാർഗ്ഗം സാധ്യമാണ്. നിങ്ങളുടെ റെസ്റ്റോറന്റിൽ ഇത് ഉപയോഗിക്കാൻ താൽപ്പര്യമുണ്ടോ?',
 cap_en='Can customers order directly when scanning a QR code? Yes, if linked properly, it can redirect to an app or chat. Are you interested in using this in your restaurant?',
 cap_mg='QR code scan cheyyumbol neriddu order cheyyaana kazhiyum? Yes, link cheyytha oru margam sadhyamaanu. Ningalkude restaurant-il idu upayogikkaana thalpariyamundo?')

duo('qrd004', 'supermarket', 'A', 'office', 'ക്യൂആർ മെനു എങ്ങനെ ഉണ്ടാക്കാം?', [('A', 'wide', 'രാഹുലേ, പേപ്പർ മെനു പ്രിന്റ് ചെയ്യാൻ സമയമെടുക്കും.'), ('V', 'V', 'നേഹേ, എങ്കിൽ എങ്ങനെയാ വേഗം മെനു മാറ്റേണ്ടത്?'), ('A', 'A', 'ഡിജിറ്റൽ ഫോമിൽ മെനു ഉണ്ടാക്കി, ക്യൂആർ കോഡ് ജനറേറ്റ് ചെയ്യൂ.'), ('V', 'wide', 'സ്ക്രീനിൽ കാണിക്കാം, പേപ്പർ ഇല്ലാതെ.')],
 'ഡിജിറ്റൽ മെനു\nസമയം ലാഭിക്കും.', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ക്യൂആർ മെനു എങ്ങനെ ഉണ്ടാക്കാം? ഡിജിറ്റൽ ഫോമിൽ മെനു തയ്യാറാക്കി ക്യൂആർ കോഡ് ജനറേറ്റ് ചെയ്യാം. നിങ്ങളുടെ ബിസിനസിലും ഇത് ചെയ്യാൻ മനസിലായോ?',
 cap_en='How to create a QR menu? Prepare the menu in a digital form and generate a QR code. Do you understand how to do this in your business?',
 cap_mg='QR menu engane undakkam? Digital form-il menu thayaraakki QR code generate cheyyaam. Ningalkude business-ilum idu cheyyaana manasillaayo?')

duo('qrd006', 'cafe', 'B', 'cafe', 'ഈ ക്യൂആർ മെനു നിന്റെ കഫെയിലും വേണോ?', [('A', 'wide', 'റോഷാ, പേപ്പർ മെനു പ്രിന്റ് ചെയ്യാൻ സമയമെടുക്കും.'), ('V', 'V', 'ആൽവിനേ, എങ്കിൽ എങ്ങനെയാ വേഗം മെനു മാറ്റേണ്ടത്?'), ('A', 'A', 'ഡിജിറ്റൽ ഫോമിൽ മെനു ഉണ്ടാക്കി, ക്യൂആർ കോഡ് ജനറേറ്റ് ചെയ്യൂ.'), ('V', 'wide', 'സ്ക്രീനിൽ കാണിക്കാം, പേപ്പർ ഇല്ലാതെ.')],
 'ഇത് അയക്കൂ\nകഫെ കമാൻഡറുടേക്ക്.', topics.CTAS['qr'][0], theme='crm',
 cap_ml='കഫെ മെനു പ്രിന്റ് ചെയ്യാൻ സമയമെടുക്കുന്നുണ്ടോ? ക്യൂ ആർ കോഡ് ഉപയോഗിച്ച് ഡിജിറ്റൽ മെനു അപ്\u200cഡേറ്റ് ചെയ്യാം. ഇത് അയക്കൂ നിങ്ങളുടെ കഫെ കമാൻഡറുടേക്ക്.',
 cap_en='Does it take time to print your cafe menu? You can update the digital menu using a QR code. Send this to your cafe commander.',
 cap_mg='Kafe menu print cheyyaana samaymedukkundo? QR code upayogikil digital menu update cheyyaam. Idu ayakkum ningalkude cafe commander-udekk.')

duo('qrt007', 'restaurant', 'A', 'office', '3 കാര്യം: ക്യൂആർ മെനു തരം', [('A', 'wide', 'രാഹുലേ, ക്യൂആർ മെനു തരം തിരഞ്ഞെടുക്കുമ്പോൾ 3 കാര്യം.'), ('V', 'V', 'നേഹേ, എന്തൊക്കെയാ പരിഗണിക്കേണ്ടത്?'), ('A', 'A', 'ഉപയോഗശേഷി, അപ്\u200cഡേറ്റ് സൗകര്യം, ലിങ്ക് ഓപ്ഷൻ.'), ('V', 'wide', 'ഇവ ഏറെങ്കിലും മനസിലാക്കി തിരഞ്ഞെടുക്കൂ.')],
 'ശരിയായ തരം\nതിരഞ്ഞെടുക്കൂ.', topics.CTAS['qr'][0], theme='tip',
 cap_ml='ക്യൂ ആർ മെനു തരം തിരഞ്ഞെടുക്കുമ്പോൾ 3 കാര്യം പരിഗണിക്കൂ. ഉപയോഗശേഷി, അപ്\u200cഡേറ്റ് സൗകര്യം, ലിങ്ക് ഓപ്ഷൻ. നിങ്ങൾക്ക് ഇവ മനസിലായില്ലേ?',
 cap_en='Consider 3 things when choosing a QR menu type. Usability, update convenience, link option. Did you understand these?',
 cap_mg='QR menu tarum thirandethukkumbol 3 karyam parigonaikkoo. Upayogasheshi, update saukaryam, link option. Ngingalkku ivu manasillaayille?')

