# pg: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd029', 'app_founder_pg', 'B', 'office', 'കമ്പനിക്ക് പേയ്മെന്റ് ഗേറ്റുവേ അപേക്ഷ\nനിരസിക്കാൻ കാരണമെന്താണ്?', [('A', 'wide', 'രാഹുലേ, ഞങ്ങളുടെ കമ്പനിയുടെ പേയ്മെന്റ് ഗേറ്റുവേ അപേക്ഷ നിരസിക്കപ്പെട്ടു!'), ('V', 'V', 'നേഹേ, പാൻ കാർഡിലെ പേരും ബാങ്ക് അക്കൗണ്ടിലെ പേരും ഒന്നുതന്നെയാണോ?'), ('A', 'A', 'അതിൽ ചെറിയ വ്യത്യാസമുണ്ട്, അത് കുഴപ്പമാണോ?'), ('V', 'wide', 'തീർച്ചയായും! പേര് മാറിയാൽ പേയ്മെന്റ് ഗേറ്റുവേ കെവൈസി തള്ളും.'), ('V', 'V', 'ഇൻകോർപ്പറേഷൻ രേഖകളും ഡയറക്ടർമാരുടെ വിവരങ്ങളും കൃത്യമായിരിക്കണം.'), ('A', 'wide', 'ശരിയാണ്, രേഖകൾ മാറ്റി വീണ്ടും അപേക്ഷിക്കാം.')],
 'രേഖകളിലെ പേര്\nകൃത്യമായി പരിശോധിക്കൂ', topics.CTAS['pg'][0], theme='faq',
 cap_ml='കമ്പനികൾ പേയ്മെന്റ് ഗേറ്റുവേ അപേക്ഷിക്കുമ്പോൾ പാൻ, ബാങ്ക് അക്കൗണ്ട് വിവരങ്ങളിലെ പേര് കൃത്യമായിരിക്കണം. തെറ്റുകൾ ഒഴിവാക്കാൻ ബിസിനസ് രേഖകൾ കൃത്യമായി നൽകുക. ഓൺലൈൻ പേയ്മെന്റ് സ്വീകരിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn why payment gateway applications get rejected for private limited companies. Ensure your company PAN and bank account details match exactly to pass RBI KYC norms. Send this to a founder friend.',
 cap_mg='Company payment gateway application reject aakan karanam enthaanu? PAN card um bank account name um match aakanam. Online payment edukkunna friend inu ithu ayachu kodukkoo.')

duo('pgt031', 'proprietor_pg', 'A', 'shop', '3 കാര്യം: പ്രൊപ്രൈറ്റർ പേയ്മെന്റ്\nഗേറ്റുവേ അപേക്ഷിക്കുമ്പോൾ', [('A', 'wide', 'സുരേഷേ, പ്രൊപ്രൈറ്റർഷിപ്പ് കടയ്ക്ക് പേയ്മെന്റ് ഗേറ്റുവേ കിട്ടാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ബിനൂ, ആദ്യമായി ഉടമയുടെ തിരിച്ചറിയൽ രേഖയും വിലാസവും വേണം.'), ('A', 'A', 'ബിസിനസ് അക്കൗണ്ട് നിർബന്ധമാണോ?'), ('V', 'wide', 'അതെ, പ്രൊപ്രൈറ്ററുടെയോ സ്ഥാപനത്തിന്റെയോ പേരിൽ ബാങ്ക് അക്കൗണ്ട് വേണം.'), ('V', 'V', 'രണ്ടാമത് ജിഎസ്ടി അല്ലെങ്കിൽ ലൈസൻസ് പോലുള്ള ബിസിനസ് തെളിവ് വേണം.'), ('A', 'wide', 'ശരി, ബാങ്ക് പേരും പാൻ കാർഡ് പേരും ഒന്നാണെന്ന് ഉറപ്പാക്കാം.')],
 'ബിസിനസ് രേഖകൾ\nകൃത്യമായി കരുതുക', topics.CTAS['pg'][0], theme='tip',
 cap_ml='പ്രൊപ്രൈറ്റർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് പേയ്മെന്റ് ഗേറ്റുവേ ലഭിക്കാൻ ആവശ്യമായ 3 കാര്യങ്ങൾ. വ്യക്തിഗത രേഖകളും ബിസിനസ് തെളിവുകളും കൃത്യമായി നൽകുക. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='3 essential things required for sole proprietors in Kerala to get a payment gateway approved. Ensure bank details and identity proofs match KYC guidelines. What is your business type?',
 cap_mg='Proprietorship business inu payment gateway kittaan 3 karyangal. Identity proof, business proof, bank account missing aakaruthu. Ningalude doubt comment cheyyoo.')

