# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyt052', 'salary_split', 'A', 'teashop', 'ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?', [('A', 'wide', 'വിഷ്ണൂ, ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?'), ('V', 'V', 'അനൂ, അലവൻസ് അമ്പത് ശതമാനത്തിൽ അധികമായാൽ കൂട്ടും.'), ('A', 'A', 'അത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'നിയമപ്രകാരം ബാക്കി തുകയും വേതനത്തിൽ ചേരും.'), ('V', 'V', 'വ്യക്തതയ്ക്ക് ലേബർ പ്രൊഫഷണലിന്റെ സഹായം തേടാം.'), ('A', 'wide', 'ഞാൻ ഇക്കാര്യം പരിശോധിക്കാം.')],
 'ശമ്പളം വിഭജിക്കുമ്പോൾ\nനിയമങ്ങൾ ശ്രദ്ധിക്കുക.', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ശമ്പള വിഭജനവും പിഎഫ് കണക്കുകൂട്ടലുകളും എങ്ങനെയാണെന്ന് പരിശോധിക്കുക.',
 cap_en='Understand how salary structure affects your PF calculations.',
 cap_mg='Salary split cheyyumpol ulla niyamangal ariyuka.')

