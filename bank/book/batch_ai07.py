# book: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd033', 'consultant', 'B', 'gulfoffice', 'കൺസൾട്ടന്റിന് ഓൺലൈൻ ബുക്കിംഗ് എങ്ങനെ?', [('A', 'wide', 'ആസിഫേ, ഓരോരുത്തരായി വിളിച്ച് സമയം ചോദിച്ചു മടുത്തോ?'), ('V', 'V', 'ഷഹാനേ, ഇതിന് എന്താണ് എളുപ്പവഴി?'), ('A', 'A', 'ക്ലയന്റുകൾക്ക് സ്വന്തമായി സ്ലോട്ട് തിരഞ്ഞെടുക്കാം.'), ('V', 'wide', 'സ്റ്റാഫ് കലണ്ടർ നോക്കി സമയം കൃത്യമായി ക്രമീകരിക്കാം.')],
 'സമയം ലാഭിക്കാൻ\nഓൺലൈൻ ബുക്കിംഗ് ബെസ്റ്റ്', topics.CTAS['book'][0], theme='faq',
 cap_ml='കൺസൾട്ടന്റിന് ഓൺലൈൻ ബുക്കിംഗ് എങ്ങനെ? ക്ലയന്റുകൾക്ക് സ്വന്തമായി സ്ലോട്ട് തിരഞ്ഞെടുക്കാം. ഈ വിവരം കൂട്ടുകാർക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='How online booking works for consultants. Clients can pick their own slots. Share this info with friends.',
 cap_mg='Consultant-nu online booking engane? Clients-nu sonthamayi slot theranjedukkaam. Ith koottukarkku share cheyyoo.')
