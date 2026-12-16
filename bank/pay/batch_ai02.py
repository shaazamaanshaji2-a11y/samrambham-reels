# pay: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyt004', 'new_hires_incentive', 'B', 'office', 'പുതിയ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ പിഎഫ്\nഎങ്ങനെ ഇല്ലേ?', [('A', 'wide', 'രാഹുലേ, പുതിയ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ പിഎഫ് എങ്ങനെ ഇല്ലേ?'), ('V', 'V', 'നേഹേ, 20+ ജീവനക്കാരുണ്ടെങ്കിൽ EPF നിർബന്ധം, 10+ൽ ESIC.'), ('A', 'A', 'എന്താണ് രജിസ്റ്റർ ചെയ്യേണ്ടത്?'), ('V', 'wide', 'EPFO, ESIC പോർട്ടൽ തുറന്ന്, ഫോം 10, 11 സമർപ്പിക്കുക.'), ('V', 'V', 'PM-VBRY പ്രകാരം പുതിയ നിയമനത്തിന് 3,000 വരെ ലഭിക്കും, 6 മാസം ജോലി തുടരണം.'), ('A', 'wide', 'ഇത് ഇപ്പോൾ ചെയ്യാം, സുഹൃത്തേ!')],
 'പുതിയ നിയമനത്തിൽ പിഎഫ്\nസജ്ജമാക്കൂ\nവേഗം രജിസ്റ്റർ ചെയ്യൂ', topics.CTAS['pay'][1], theme='tip',
 cap_ml='പുതിയ സ്റ്റാഫിനായി പിഎഫ് രജിസ്\u200cട്രേഷൻ അത്യാവശ്യം. ESIC, EPFO പോർട്ടൽ തുറന്ന് ഫോം 10, 11 സമർപ്പിക്കുക. ഇതിന് PM-VBRY വഴി 3,000 വരെ ലഭിക്കും. ഇത് ചെയ്തു നോക്കിയിട്ടുണ്ടോ?',
 cap_en='Register EPF for new staff. Submit forms 10 and 11 on EPFO and ESIC portals. You can get up to 3,000 through PM-VBRY. Have you done this yet?',
 cap_mg='New staff EPF register cheyyanam. EPFO, ESIC portal-il form 10, 11 submit cheyyuka. PM-VBRY-nte through 3,000 kittum. Ithu cheythittundallo?')

