# iec: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied018', 'spice_trade', 'A', 'gulfoffice', 'ഗൾഫിലെ സുഹൃത്തിന് മസാല അയക്കാൻ\nഎന്തൊക്കെ വേണം?', [('A', 'wide', 'ആസിഫേ, മസാല എക്\u200cസ്\u200cപോർട്ടിന് ഐഇസി ആവശ്യമാണ്.'), ('V', 'V', 'ഷഹാനേ, ഐഇസി ഇല്ലാതെ കസ്റ്റംസ് ക്ലിയറൻസ്, ബാങ്ക് അംഗീകാരം ഇല്ല.'), ('A', 'A', 'ഇത് എങ്ങനെ നേടാം?'), ('V', 'wide', 'ഡിജി\u200cഎഫ്\u200cടി പോർട്ടലിൽ ഫോം പൂരിച്ച്, പി\u200cഎൻ അപ്ലോഡ് ചെയ്യുക.'), ('V', 'V', 'എച്ച്\u200cഎസ് കോഡ് കണ്ടെത്തി, ബി\u200cസിഡി, ഐജിസ്ടി, സൊഷ്യൽ വേൽഫെയർ സർചാർജ് കണക്കാക്കുക.'), ('A', 'wide', 'ഇപ്പോൾ എന്റെ സഹോദരന് അയച്ചു, ഗൾഫിലെ ഷോപ്പിന് സഹായം.')],
 'ഗൾഫിലെ സഹോദരന് ഇത് അയക്കൂ\nഐഇസി ഇല്ലാതെ എക്\u200cസ്\u200cപോർട്ട്\nസാധ്യമല്ല', topics.CTAS['iec'][1], theme='faq',
 cap_ml='ഐഇസി, ലൈസന്\u200dസ്, ജി\u200cഎസ്\u200cടി, കേരളം. ഗൾഫിലേക്ക് മസാല അയക്കാൻ ഐഇസി നിർബന്ധം. ഗൾഫിലെ സഹോദരന് അയക്കൂ',
 cap_en='IEC, licence, GST, Kerala. IEC is mandatory to send spices to the Gulf. Send to your brother in Gulf.',
 cap_mg='IEC, licence, GST, Kerala. Gulf-le spices ayakkan IEC mandatory. Gulf brother-ine ayakkuka.')

