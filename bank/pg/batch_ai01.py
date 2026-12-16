# pg: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd001', 'proprietor_pg', 'A', 'shop', 'പ്രൊപ്രൈറ്റർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ\nകിട്ടുമോ?', [('A', 'wide', 'സുരേഷേ, എന്റെ കടയ്ക്ക് സ്വന്തമായി പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടുമോ?'), ('V', 'V', 'ബിനൂ, പ്രൊപ്രൈറ്റർഷിപ്പ് ബിസിനസിനും പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടും.'), ('A', 'A', 'എന്തൊക്കെ രേഖകളാണ് കൊടുക്കേണ്ടത്?'), ('V', 'wide', 'ഉടമയുടെ തിരിച്ചറിയൽ രേഖയും വിലാസവും വേണം.'), ('V', 'V', 'ബിസിനസ് തെളിയിക്കുന്ന രേഖയും ബാങ്ക് വിവരങ്ങളും നൽകണം.'), ('A', 'A', 'ശരി, ഉടൻ തന്നെ അപേക്ഷിക്കാം.'), ('V', 'wide', 'പാൻ കാർഡിലെ പേരും ബാങ്ക് അക്കൗണ്ട് പേരും ഒന്നുതന്നെ ആയിരിക്കണം.'), ('A', 'wide', 'രേഖകൾ എല്ലാം ശരിയാക്കി ഞാൻ അപേക്ഷിക്കാം.')],
 'രേഖകളിലെ പേരുകൾ കൃത്യമാണെന്ന്\nഉറപ്പുവരുത്തുക', topics.CTAS['pg'][0], theme='faq',
 cap_ml='പ്രൊപ്രൈറ്റർഷിപ്പ് ബിസിനസ് ചെയ്യുന്നവർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എങ്ങനെ സ്വന്തമാക്കാം എന്ന് അറിയാം. നിങ്ങളുടെ ബാങ്ക് അക്കൗണ്ടിലെ പേരും പാൻ കാർഡിലെ പേരും ഒരുപോലെയാണെന്ന് ഉറപ്പാക്കണം. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Learn how sole proprietorship businesses in Kerala can get a payment gateway setup. Ensure account names match. Have questions?',
 cap_mg='Proprietorship business-n payment gateway engine labikkum? Bank details and PAN match aayirikkanam. Node check cheyyoo?')

duo('pgt003', 'online_seller_pg', 'B', 'home', '3 കാര്യം: വെബ്സൈറ്റ് ഇല്ലാതെ ഗേറ്റ്\u200cവേ\nകിട്ടുമോ?', [('A', 'wide', 'അരുണേ, വെബ്സൈറ്റ് ഇല്ലാതെ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, ചില ഗേറ്റ്\u200cവേകളിൽ വെബ്സൈറ്റ് നിർബന്ധമില്ല, മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'ഒന്ന്, ബിസിനസിന്റെ പേരിൽ ഉള്ള ബാങ്ക് അക്കൗണ്ട് വേണം.'), ('V', 'V', 'രണ്ട്, ഉടമയുടെ കെവൈസി രേഖകൾ കൃത്യമായി നൽകണം.'), ('A', 'A', 'മൂന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'മൂന്ന്, മുൻപ് സി കെവൈസി ഉണ്ടെങ്കിൽ പരിശോധന വേഗത്തിലാകും.'), ('A', 'wide', 'എന്നാൽ ഇപ്പോൾ തന്നെ രജിസ്ട്രേഷൻ ചെയ്യാം.')],
 'ബിസിനസ് പേരിലുള്ള\nബാങ്ക് അക്കൗണ്ട് ഉപയോഗിക്കൂ', topics.CTAS['pg'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റ് ഇല്ലാതെ ഓൺലൈൻ ബിസിനസ് ചെയ്യുന്നവർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കാൻ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ. സംശയങ്ങൾ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential things to know before applying for a payment gateway without a website. Got questions?',
 cap_mg='Website illathe payment gateway edukkan ariyendunna 3 karyangal. Doubt undo?')

