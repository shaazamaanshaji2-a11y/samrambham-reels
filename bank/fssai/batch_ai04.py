# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd007', 'cloud_kitchen', 'A', 'office', 'ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ എന്തൊക്കെ വേണം?', [('A', 'wide', 'രാഹുലേ, വീട്ടിൽ ഒരു ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'നേഹേ, പ്രധാനമായും എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷനും ടൗൺ പ്ലാനിങ് അനുമതിയും വേണം.'), ('A', 'A', 'ഡെലിവറി ആപ്പുകളിൽ വിൽക്കാൻ ലൈസൻസ് വേണോ?'), ('V', 'wide', 'അതെ, ഡെലിവറി ആപ്പുകൾ വഴി വിൽക്കാൻ 14 ഡിജിറ്റ് എഫ്എസ്എസ്എഐ നമ്പർ നിർബന്ധമാണ്.'), ('V', 'V', 'ഇത് സ്ഥലത്തെ അടിസ്ഥാനമാക്കിയാണ് നൽകുന്നത്. ബിസിനസ്സ് തുടങ്ങുന്നതിന് മുൻപ് നമ്പർ എടുക്കണം.'), ('A', 'wide', 'എന്നാൽ വേഗം തന്നെ പോർട്ടലിൽ അപേക്ഷിക്കാം.')],
 'ഫുഡ് ബിസിനസ് തുടങ്ങും മുൻപ്\nഎഫ്എസ്എസ്എഐ നിയമങ്ങൾ അറിയുക', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്കായി ഫുഡ് ലൈസൻസ് എഫ്എസ്എസ്എഐ വിവരങ്ങൾ. കേരളത്തിൽ പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn the basic FSSAI licence requirements for starting a cloud kitchen in Kerala. FSSAI registration is mandatory for food platforms. Send this to a friend who is starting a food business.',
 cap_mg='Cloud kitchen thudangan agrahikkunnavarkkayi food licence FSSAI vivarangal. Keralathil puthiya business thudangumbol FSSAI registration nirbandhamanu. Ningalude suhruthinnu ithu ayachu kodukkoo.')

duo('fst009', 'home_baker', 'A', 'home', '3 കാര്യം: ഹോം ബേക്കർമാർ അറിയാൻ', [('A', 'wide', 'അരുണേ, വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കാൻ എഫ്എസ്എസ്എഐ വേണോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, ഹോം ബേക്കർമാർക്കും എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('A', 'A', 'വരുമാനം കുറവാണെങ്കിലും എടുക്കണോ?'), ('V', 'wide', 'അതെ, ഒരു കോടി അമ്പത് ലക്ഷം വരെ വിറ്റുവരവുള്ളവർക്ക് ബേസിക് രജിസ്ട്രേഷൻ മതി.'), ('V', 'V', '14 ഡിജിറ്റ് രജിസ്ട്രേഷൻ നമ്പർ പാക്കിംഗിലും പരസ്യത്തിലും വ്യക്തമായി കാണിക്കണം.'), ('A', 'wide', 'ഇന്നുതന്നെ അപേക്ഷ സമർപ്പിക്കാം.')],
 'ഹോം ബേക്കിംഗ് സുരക്ഷിതമാക്കൂ\nലൈസൻസ് സ്വന്തമാക്കൂ', topics.CTAS['fssai'][1], theme='tip',
 cap_ml='കേരളത്തിലെ ഹോം ബേക്കർമാർ അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന എഫ്എസ്എസ്എഐ നിയമങ്ങൾ. ചെറിയ രീതിയിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നവർക്കും ഫുഡ് രജിസ്ട്രേഷൻ വേണം. നിങ്ങളുടെ സംരംഭക കൂട്ടുകാർക്ക് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='3 essential FSSAI registration tips for home bakers in Kerala. Even small home baking businesses need a valid 14-digit FSSAI number. Is your home business registered?',
 cap_mg='Keralathile home baker-mar arinjirikkenda 3 pradhana FSSAI niyamangal. Cheriya reethiyil cake undakki vilkkunnavarkkum food registration venam. Ningalude samrambhaka koottukaarkku ithu share cheyyoo.')

