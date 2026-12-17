# co: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('klt023', 'new_shop', 'A', 'teashop', '3 കാര്യം: കേരളത്തിൽ ലൈസൻസുകൾ', [('A', 'wide', 'വിഷ്ണൂ, കേരളത്തിൽ ഒരു കട തുടങ്ങാൻ ഏതൊക്കെ ലൈസൻസ് വേണം?'), ('V', 'V', 'അനൂ, ലോക്കൽ ബോഡി ലൈസൻസും ഷോപ്സ് ആക്ടും പ്രധാനമാണ്.'), ('A', 'A', 'മറ്റെന്തെങ്കിലും ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'ജിഎസ്ടിയും എഫ്എസ്എസ്എഐയും ബിസിനസ് അനുസരിച്ച് വേണം.'), ('V', 'V', 'ഓരോ സ്ഥാപനത്തിനും ആവശ്യമായ രേഖകൾ വ്യത്യാസപ്പെടാം.'), ('A', 'A', 'ഇത് വളരെ ഉപകാരപ്രദമായ വിവരമാണ്.'), ('V', 'wide', 'നിയമപരമായ കാര്യങ്ങൾ ആദ്യം തന്നെ ശരിയാക്കുക.'), ('A', 'wide', 'ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കാം.')],
 'ശരിയായ ലൈസൻസുകൾ എടുക്കുക\nബിസിനസ് വിജയിപ്പിക്കുക', topics.CTAS['co'][0], theme='tip',
 cap_ml='കേരളത്തിൽ കട തുടങ്ങുമ്പോൾ വേണ്ട പ്രധാന ലൈസൻസുകൾ ഏതൊക്കെയാണ്? ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='What are the main licenses needed to start a shop in Kerala? Send this to friends starting a new business.',
 cap_mg='Keralathil kada thudangumbol venda pradhana licenses ethokkeyanu? ee vivaram puthiya business thudangunna friendsnu ayachu kodukku.')

