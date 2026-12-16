# tm: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmt003', 'salon_clinic', 'A', 'teashop', '3 കാര്യം: TM ചിഹ്നം, R ചിഹ്നം, എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: TM ചിഹ്നം, R ചിഹ്നം, എന്ത് വ്യത്യാസം?'), ('V', 'V', 'അനൂ, TM ഫയൽ ചെയ്താൽ ചിഹ്നം ഉപയോഗിക്കാം.'), ('A', 'A', 'R ചിഹ്നം എപ്പോള് ഉപയോഗിക്കാം?'), ('V', 'wide', 'R രജിസ്ട്രേഷൻ പൂർത്തിയായ ശേഷം മാത്രം.'), ('V', 'V', 'TM മാത്രം ഉപയോഗിച്ച് ബ്രാൻഡ് സംരക്ഷിക്കാം.'), ('A', 'wide', 'ഇപ്പോൾ R അപേക്ഷിക്കാം.')],
 'TM ഉപയോഗം മുൻകൂർ, R പിന്നീടേ', topics.CTAS['tm'][1], theme='tip',
 cap_ml='ലൈസൻസ്, GST, FSSAI, ട്രേഡ്മാർക്ക്, ലോൺ, കേരളം. ഈ വിവരം അറിയാമോ?',
 cap_en='License, GST, FSSAI, trademark, loan, Kerala. Do you know this?',
 cap_mg='License, GST, FSSAI, trademark, loan, Kerala. Ithu arinjirikkunnu?')

