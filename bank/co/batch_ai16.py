# co: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kld032', 'new_shop', 'A', 'teashop', 'കേരളത്തിൽ പുതിയ കടയ്ക്ക് ഏതൊക്കെ\nലൈസൻസ് വേണം?', [('A', 'wide', 'വിഷ്ണൂ, കേരളത്തിൽ പുതിയ കട തുടങ്ങാൻ ഏതൊക്കെ ലൈസൻസ് ആണ് വേണ്ടത്?'), ('V', 'V', 'അനൂ, തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും നിർബന്ധമാണ്.'), ('A', 'A', 'ജിഎസ്ടി എടുത്താൽ ഈ ലൈസൻസുകൾ വേറെ എടുക്കേണ്ട ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, ജിഎസ്ടി ഉണ്ടെങ്കിലും തദ്ദേശ ലൈസൻസും ഷോപ്സ് രജിസ്ട്രേഷനും പകരമാകില്ല.'), ('V', 'V', 'തുടങ്ങി 60 ദിവസത്തിനകം എൽസിഎഎസ് പോർട്ടൽ വഴി ഷോപ്സ് രജിസ്ട്രേഷൻ ചെയ്യണം.'), ('A', 'wide', 'എന്നാൽ ഉടൻ തന്നെ ഈ രണ്ട് അപേക്ഷകളും പൂർത്തിയാക്കാം.')],
 'കട തുടങ്ങും മുൻപ്\nലൈസൻസ് കൃത്യമാക്കൂ', topics.CTAS['co'][0], theme='faq',
 cap_ml='കേരളത്തിൽ പുതിയ കട ആരംഭിക്കുമ്പോൾ തദ്ദേശ സ്ഥാപന ലൈസൻസും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും വേണം. ജിഎസ്ടി എടുത്തതുകൊണ്ട് തദ്ദേശ ലൈസൻസ് ഒഴിവാകില്ല. കട തുടങ്ങാൻ പ്ലാനുള്ള കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When starting a new shop in Kerala, local body licence and Shops Act registration are required. Having GST does not replace local body licence. Send this to a friend planning to start a shop.',
 cap_mg='Keralathil puthiya kada thudangumbol local body licencum Shops Act registrationum venam. GST eduthathukondu local body licence ozhivakilla. Kada thudangan planulla koothukaranu ithu ayachu kodukkoo.')
