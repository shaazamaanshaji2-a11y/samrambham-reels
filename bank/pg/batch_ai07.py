# pg: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd015', 'proprietor_pg', 'A', 'shop', 'പ്രൊപ്രൈറ്റർഷിപ്പ് ബിസിനസിന്\nപേയ്മെന്റ് ഗേറ്റുവേ കിട്ടുമോ?', [('A', 'wide', 'സുരേഷേ, എന്റെ പ്രൊപ്രൈറ്റർഷിപ്പ് കടയ്ക്ക് സ്വന്തമായി പേയ്മെന്റ് ഗേറ്റുവേ കിട്ടുമോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും കിട്ടും, ബിസിനസ് പേരിൽ ബാങ്ക് അക്കൗണ്ടും തെളിവും ഉണ്ടാകണം.'), ('A', 'A', 'അതിന് എന്തൊക്കെ രേഖകൾ വേണം?'), ('V', 'wide', 'ഉടമയുടെ തിരിച്ചറിയൽ രേഖ, വിലാസം, ബിസിനസ് തെളിവ്, ബാങ്ക് വിവരങ്ങൾ വേണം.'), ('V', 'V', 'പാൻ കാർഡിലെ പേരും ബാങ്ക് അക്കൗണ്ടിലെ പേരും ഒന്നുതന്നെ ആയിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ബാങ്ക് വിവരങ്ങൾ കൃത്യമായി ഒത്തുനോക്കി അപേക്ഷിക്കാം.')],
 'രേഖകൾ വ്യക്തമെങ്കിൽ\nഗേറ്റുവേ പെട്ടെന്ന് കിട്ടും', topics.CTAS['pg'][0], theme='faq',
 cap_ml='പ്രൊപ്രൈറ്റർഷിപ്പ് ബിസിനസിന് പേയ്മെന്റ് ഗേറ്റുവേ ലഭിക്കാൻ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം എന്ന് അറിയുക. പേര് ബാങ്ക് അക്കൗണ്ടിലും പാൻ കാർഡിലും ഒന്നായിരിക്കണം. ബിസിനസ് ഉള്ള സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how proprietorship businesses in Kerala can get a payment gateway setup properly. Ensure your documents match your bank details. Send this to a business owner friend.',
 cap_mg='Proprietorship business-inu payment gateway kittumo enn ariyamo? Bank details and PAN card names match cheyyanam. Ee video ningalude business ulla koottുകാരന് അയച്ചു കൊടുക്കൂ.')

duo('pgt017', 'online_seller_pg', 'A', 'home', '3 കാര്യം: ഗേറ്റുവേ അപേക്ഷ\nതള്ളാതിരിക്കാൻ', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ വിൽപ്പനയ്ക്ക് പേയ്മെന്റ് ഗേറ്റുവേ അപേക്ഷിക്കുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യമായി, പാൻ കാർഡും ബാങ്ക് അക്കൗണ്ടിലെ പേരും ഒന്നുതന്നെ ആയിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ബിസിനസ് പേരിൽ തന്നെ സെറ്റിൽമെന്റ് ബാങ്ക് അക്കൗണ്ട് വേണം.'), ('V', 'V', 'മൂന്നാമതായി, കെവൈസി രേഖകൾ കൃത്യമായി നൽകിയാൽ വേഗത്തിൽ അംഗീകാരം കിട്ടും.'), ('A', 'wide', 'എന്നാൽ ഈ രേഖകളെല്ലാം ശരിയാക്കി അപേക്ഷിക്കാം.')],
 'രേഖകൾ ശരിയാക്കൂ\nഗേറ്റുവേ വേഗത്തിൽ നേടൂ', topics.CTAS['pg'][1], theme='tip',
 cap_ml='ഓൺലൈൻ ബിസിനസുകൾക്ക് പേയ്മെന്റ് ഗേറ്റുവേ അപേക്ഷ തള്ളാതിരിക്കാൻ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. നിങ്ങളുടെ സംരംഭകരായ സുഹൃത്തുക്കൾക്ക് സഹായകരമാകും. ഈ വിവരങ്ങൾ മറ്റുള്ളവർക്കും ഷെയർ ചെയ്യൂ?',
 cap_en='3 essential tips to avoid payment gateway rejection for your online store in Kerala. Keep documents matched and updated. Share this helpful reel with others?',
 cap_mg='Online seller payment gateway rejection ozhivarakaan 3 karyangal. KYC records correct aayi nalkuka. Ee informative video mattullavarkkum share cheyyu?')

