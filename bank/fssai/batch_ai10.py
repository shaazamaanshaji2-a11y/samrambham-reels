# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd024', 'cloud_kitchen', 'B', 'shop', 'എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷനും ലൈസൻസും\nവ്യത്യാസം എന്താണ്?', [('A', 'wide', 'സുരേഷേ, ക്ലൗഡ് കിച്ചൻ തുടങ്ങുമ്പോൾ രജിസ്ട്രേഷനും ലൈസൻസും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്?'), ('V', 'V', 'ബിനൂ, വരുമാന പരിധി അനുസരിച്ചാണ് ഇത് മാറുന്നത്, ചെറിയ യൂണിറ്റുകൾക്ക് രജിസ്ട്രേഷൻ മതിയാകും.'), ('A', 'A', 'വലിയ തോതിൽ ആണെങ്കിലോ?'), ('V', 'wide', 'കൂടുതൽ വിറ്റുവരവ് ഉള്ളവർ സ്റ്റേറ്റ് ലൈസൻസ് എടുക്കേണ്ടി വരും.'), ('V', 'V', 'ഓൺലൈൻ ഫുഡ് ഡെലിവറി ആപ്പുകൾക്ക് ഈ നമ്പർ നിർബന്ധമാണ്.'), ('A', 'wide', 'ഞാൻ എന്റെ കിച്ചന്റെ കാറ്റഗറി പരിശോധിച്ചു നോക്കാം.')],
 'കൃത്യമായ ലൈസൻസ്,\nബിസിനസിന് സുരക്ഷിതത്വം', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ഫുഡ് ബിസിനസ് നടത്തുന്നവർക്ക് എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷനും ലൈസൻസും തമ്മിലുള്ള വ്യത്യാസം എന്താണെന്ന് അറിയാം. ഇത് ഫുഡ് ഡെലിവറി ആപ്പുകൾക്ക് അത്യാവശ്യമാണ്.',
 cap_en='Know the difference between FSSAI registration and licence for food businesses in Kerala.',
 cap_mg='Fssai registrationyum licencum thammulla vyathyasam ariyam. Send this to your friend starting a food business.')
