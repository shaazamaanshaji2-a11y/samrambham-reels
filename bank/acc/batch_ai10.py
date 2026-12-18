# acc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd021', 'notice_holder', 'A', 'office', 'പഴയ ജിഎസ്ടി റിട്ടേൺ ഇപ്പോഴും\nചെയ്യാനാകുമോ?', [('A', 'wide', 'രാഹുലേ, കുറെ കാലമായി മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇപ്പോൾ ഫയൽ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, ഡ്യൂ ഡേറ്റ് കഴിഞ്ഞ് മൂന്ന് വർഷം കഴിഞ്ഞതാണെങ്കിൽ പോർട്ടൽ അത് ബ്ലോക്ക് ചെയ്യും.'), ('A', 'A', 'അത്രയും പഴയത് ചെയ്യാം എന്ന് വിചാരിച്ചാൽ നടക്കില്ലേ?'), ('V', 'wide', 'ഇല്ല, പുതിയ നിയമപ്രകാരം മൂന്ന് വർഷത്തിന് ശേഷമുള്ള ഫയലിംഗ് സിസ്റ്റം തടയും.'), ('V', 'V', 'അതുകൊണ്ട് വലിയ പിഴ വരുന്നതിന് മുൻപ് ബാക്കിയുള്ളവ വേഗം ചെയ്യണം.'), ('A', 'wide', 'എന്നാൽ എത്രയും പെട്ടെന്ന് നിലവിലെ റിട്ടേണുകൾ ഞാൻ ശരിയാക്കാം.')],
 'ഇത് പുതിയ കട തുടങ്ങാൻ\nആഗ്രഹിക്കുന്ന കൂട്ടുകാരന് അയച്ചു\nകൊടുക്കൂ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ജിഎസ്ടി റിട്ടേണുകൾ കാലഹരണപ്പെട്ടാൽ മൂന്ന് വർഷത്തിന് ശേഷം സിസ്റ്റം വഴി ഫയൽ ചെയ്യാൻ കഴിയില്ല. ഈ ഉപയോഗപ്രദമായ വിവരങ്ങൾ അടങ്ങിയ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='GST returns pending for more than 3 years get blocked by the portal. Send this video to a friend starting a new shop.',
 cap_mg='Pazhaya GST return 3 varsham kazhinjal portal block cheyyum. Ith puthiya business thudangunna koottukaranu ayachu kodukku.')

duo('act022', 'freelancer_itr', 'B', 'home', '3 കാര്യം: ഫ്രീലാൻസർ ഐടിആർ നൽകാൻ', [('A', 'wide', 'അരുണേ, ഫ്രീലാൻസിംഗ് ചെയ്യുന്ന എനിക്ക് ഐടിആർ ഫയൽ ചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'സ്നേഹേ, മൂന്ന് കാര്യങ്ങൾ പ്രധാനമായി വേണം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('V', 'wide', 'ബാങ്ക് സ്റ്റേറ്റ്മെന്റ്, ലഭിച്ച തുകയുടെ വിവരങ്ങൾ, നിങ്ങളുടെ പാന് കാർഡ് എന്നിവ.'), ('V', 'V', 'വരുമാനം അഞ്ച് ലക്ഷത്തിന് മുകളിലാണെങ്കിൽ കൃത്യസമയത്ത് നൽകിയില്ലെങ്കിൽ പിഴ വരും.'), ('A', 'wide', 'ഇവയെല്ലാം ശേഖരിച്ച് ഉടൻ തന്നെ ഐടിആർ സമർപ്പിക്കാം.')],
 'കൃത്യമായി ഐടിആർ ചെയ്യൂ\nസുരക്ഷിതമായിരിക്കൂ', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസർമാർക്ക് ഐടിആർ സമർപ്പിക്കാൻ ബാങ്ക് രേഖകളും പാൻ കാർഡും ആവശ്യമാണ്. ഉയർന്ന വരുമാനമുള്ളവർ വൈകിയാൽ ലേറ്റ് ഫീ നൽകേണ്ടി വരും. കൂടുതൽ അറിയാൻ ITR എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Freelancers need bank statements and PAN to file ITR. Late filing attracts penalties for income above 5 lakh. Comment ITR to know more.',
 cap_mg='Freelancer ITR filinginu bank statement, PAN card avashyamannu. Kooduthal ariyan ITR enn comment cheyyu.')

