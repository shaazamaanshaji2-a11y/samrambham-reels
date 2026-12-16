# co: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('klt006', 'home_office', 'A', 'home', 'വീട്ടിൽ നിന്ന് ബിസിനസ് ചെയ്യാൻ ലൈസൻസ്\nവേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്ന് ബിസിനസ് തുടങ്ങുമ്പോൾ ലൈസൻസ് വേണം?'), ('V', 'V', 'സ്നേഹേ, അതെ, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ നിർബന്ധം, ജീവനക്കാരില്ലെങ്കിലും.'), ('A', 'A', 'പക്ഷേ വീട്ടിൽ നിന്ന് തുടങ്ങുമ്പോൾ എങ്ങനെയാണ്?'), ('V', 'wide', 'ആദ്യമേ ലൊക്കൽ ബോഡി ലൈസൻസ് നേടണം, പിന്നെ LCAS വഴി രജിസ്റ്റർ ചെയ്യുക.'), ('V', 'V', 'മറക്കരുത്, പുതുതായി ആരംഭിച്ചാൽ 60 ദിവസത്തിനുള്ളിൽ അപേക്ഷിക്കണം.'), ('A', 'wide', 'അവസാനമായി, എങ്ങനെ പുതുക്കണം?')],
 'ലൈസൻസ് ഇല്ലാതെ ബിസിനസ് ചെയ്യരുത്\nപുതിയ രജിസ്ട്രേഷൻ ഉടൻ\nഅപേക്ഷിക്കുക', topics.CTAS['co'][0], theme='tip',
 cap_ml='ലൈസൻസ് ഇല്ലാതെ ബിസിനസ് തുടങ്ങാൻ സാധിക്കില്ല. വീട്ടിൽ നിന്ന് തുടങ്ങുമ്പോഴും ഷോപ്സ് ആക്ട് ബാധകം, 60 ദിവസത്തിനുള്ളിൽ രജിസ്റ്റർ ചെയ്യണം. ഇതിൽ സംശയമുണ്ടോ?',
 cap_en="You can't start a business without a license. Even if you operate from home, Shops Act applies, register within 60 days. Got any doubts?",
 cap_mg='License illaale business thudangam padhiyilla. Home ilum shop act apply, 60 days il register cheyyanam. Doubts undo?')
