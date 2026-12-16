# fssai: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd006', 'packaged_food', 'B', 'shop', 'എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷനും ലൈസൻസും\nതമ്മിൽ എന്ത് വ്യത്യാസം?', [('A', 'wide', 'സുരേഷേ, എഫ്എസ്എസ്എഐ രജിസ്ട്രേഷനും ലൈസൻസും തമ്മിൽ എന്ത് വ്യത്യാസം?'), ('V', 'V', 'ബിനൂ, രജിസ്ട്രേഷൻ 1.5 കോടി വരുമാനമുള്ളവർക്കും, ലൈസൻസ് 1.5-50 കോടി, 50+ കോടി കേന്ദ്രം.'), ('A', 'A', 'എന്നാൽ എന്റെ ഉൽപ്പന്നം 1 കോടി വരുമാനം വരുമോ?'), ('V', 'wide', '1.5 കോടി വരെ വരുമാനമുണ്ടെങ്കിൽ രജിസ്ട്രേഷൻ മതി, അല്ലെങ്കിൽ ലൈസൻസ് വേണം.'), ('V', 'V', 'ലൈസൻസിന് FoSCoS വഴി അപേക്ഷിക്കാം, മാറ്റം സ്വയം, നമ്പർ മാറില്ല.'), ('A', 'wide', 'അത് സഹോദരന് അയക്കാം.')],
 '1.5-50 കോടി ലൈസൻസ്\nമാറ്റം സ്വയം', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='FSSAI, ലിസൻസ്, GST, കെറള, ലോൺ, ട്രേഡ്മാർക്ക്\nലൈസൻസ്, രജിസ്ട്രേഷൻ വ്യത്യാസം മനസ്സിലാക്കൂ.\nഇത് സഹോദരന് അയക്കൂ',
 cap_en='FSSAI, licence, GST, Kerala, loan, trademark\nUnderstand the difference between licence and registration.\nSend this to your brother',
 cap_mg='FSSAI, licence, GST, Kerala, loan, trademark\nUnderstand the difference between licence and registration.\nSend this to your brother')

