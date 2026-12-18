# co: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('klt031', 'new_shop', 'A', 'cafe', '3 കാര്യം: പുതിയ കടയ്ക്കുള്ള ലൈസൻസുകൾ', [('A', 'wide', 'റോഷാ, കേരളത്തിൽ ഒരു പുതിയ കട തുടങ്ങാൻ ഏതൊക്കെ ലൈസൻസ് ആണ് ആദ്യം വേണ്ടത്?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം തദ്ദേശ സ്ഥാപനത്തിൽ നിന്ന് ലൈസൻസ് എടുക്കണം, നഗരങ്ങളിൽ ഇത് കെ-സ്മാർട്ട് വഴി കിട്ടും.'), ('A', 'A', 'അത് കഴിഞ്ഞാൽ അടുത്തത് എന്താണ്?'), ('V', 'wide', 'രണ്ടാമത്, ആളെത്ര ഉണ്ടെങ്കിലും എൽസിഎഎസ് പോർട്ടൽ വഴി ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കണം.'), ('V', 'V', 'മൂന്നാമത്, സ്ഥാപനത്തിന് ബാധകമെങ്കിൽ ജീവനക്കാരുടെ തൊഴിൽ നികുതി തദ്ദേശ സ്ഥാപനത്തിൽ അടയ്ക്കണം.'), ('A', 'wide', 'ഇ കാര്യങ്ങൾ ഞാൻ കൃത്യമായി നോക്കിക്കോളാം.')],
 'ലൈസൻസുകൾ കൃത്യമായി എടുത്ത്\nബിസിനസ് ചെയ്യാം', topics.CTAS['co'][0], theme='tip',
 cap_ml='കേരളത്തിൽ ഒരു പുതിയ കട തുടങ്ങുമ്പോൾ പ്രാദേശിക ലൈസൻസും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും നിർബന്ധമാണ്. ആവശ്യമായ വിവരങ്ങൾ മനസ്സിലാക്കി ബിസിനസ് നിയമപരമായി നടത്താം. സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Starting a new shop in Kerala requires a local body licence and Shops Act registration via LCAS. Keep your business compliant right from the start. Comment below if you have questions.',
 cap_mg='Keralathil puthiya kada thudangubol local body licence-um Shops Act registration-um nirbandham aanu. Aavashyamaya vivarangal manassilakki business niyamaparamaayi nadathuk. Samshayangal thazhe comment cheyyu.')

