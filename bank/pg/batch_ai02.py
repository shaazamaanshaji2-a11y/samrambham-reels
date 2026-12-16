# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd004', 'online_seller_pg', 'B', 'office', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ റിജക്ട്\nആകുന്നത് എന്തുകൊണ്ട്?', [('A', 'wide', 'രാഹുലേ, എന്റെ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ തള്ളിപ്പോയി.'), ('V', 'V', 'നേഹേ, പേരിലെ വ്യത്യാസമാകാം പ്രധാന കാരണം.'), ('A', 'A', 'അതായത് പാനും ബാങ്കും തമ്മിലാണോ?'), ('V', 'wide', 'പാൻ, ബാങ്ക് അക്കൗണ്ട്, രജിസ്ട്രേഷൻ എന്നിവയിലെ പേരുകൾ ഒരേപോലെ ആകണം.'), ('V', 'V', 'ഇല്ലെങ്കിൽ ആക്ടിവേഷൻ വൈകുകയോ തള്ളുകയോ ചെയ്യും.'), ('A', 'wide', 'ഞാൻ ഉടൻ വിവരങ്ങൾ പരിശോധിക്കാം.')],
 'പേരുകളിലെ ചെറിയ വ്യത്യാസം പോലും\nഅപേക്ഷ തള്ളാൻ കാരണമാകും', topics.CTAS['pg'][1], theme='crm',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ റിജക്ട് ആകാനുള്ള പ്രധാന കാരണങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? ഓൺലൈൻ ബിസിനസ്സ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know why payment gateway applications get rejected. Send this to friends doing online business.',
 cap_mg='Payment gateway application reject avanulla reasons entannu ariyo? Online business cheyyunna friends-nu send cheyyu.')

