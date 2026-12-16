# co: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kld001', 'new_shop', 'A', 'shop', 'കേരളത്തിൽ ഒരു കട തുടങ്ങാൻ ഏതൊക്കെ\nലൈസൻസ് വേണം?', [('A', 'wide', 'സുരേഷേ, കേരളത്തിൽ ഒരു കട തുടങ്ങാൻ ഏതൊക്കെ ലൈസൻസ് വേണം?'), ('V', 'V', 'ബിനൂ, പഞ്ചായത്തോ മുനിസിപ്പാലിറ്റിയിലോ കൊമേഴ്സൽ ലൈസൻസ് വേണം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് ചെയ്യുന്നത്?'), ('V', 'wide', 'ലൈസൻസ് ഫയൽ LCAS വഴി ഓൺലൈനായി സമർപ്പിക്കാം, 60 ദിവസത്തിനകം.'), ('V', 'V', 'ഷോപ്പ് ആക്ട് രജിസ്ട്രേഷൻ ഇല്ലാതെ ബിസിനസ് ആരംഭിക്കാൻ പാടില്ല.'), ('A', 'wide', 'ഇപ്പോൾ LCAS-ൽ അപേക്ഷിക്കാം.')],
 'ലൈസൻസ് ഇല്ലാതെ ബിസിനസ്\nതുടങ്ങരുത്.\nആക്ട് മറക്കരുത്.', topics.CTAS['co'][0], theme='new',
 cap_ml='ലൈസൻസ് ഇല്ലാതെ ബിസിനസ് ആരംഭിക്കാൻ പാടില്ല. GST, FSSAI എന്നിവയും ശ്രദ്ധിക്കുക. ലൈസൻസ് എടുക്കാൻ സഹായം വേണോ?',
 cap_en='Business cannot start without a license. Pay attention to GST and FSSAI as well. Need help obtaining a license?',
 cap_mg='License illaathe business thudangaan padhikkilla. GST, FSSAI um shradhikkuka. Licence edukkaan sahayam venamo?')

