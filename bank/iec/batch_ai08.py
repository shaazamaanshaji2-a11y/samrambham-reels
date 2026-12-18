# iec: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied017', 'spice_trade', 'B', 'gulfoffice', 'ചെന്നൈയിലെ മസാല ഷോപ്പുകാരൻ ഗൾഫിലേക്ക്\nഅയക്കാൻ എന്ത് വേണം?', [('A', 'wide', 'ആസിഫേ, ചെന്നൈയിലെ മസാല ഷോപ്പുകാരൻ ഗൾഫിലേക്ക് അയക്കാൻ എന്ത് വേണം?'), ('V', 'V', 'ഷഹാനേ, മസാലയ്ക്ക് HS കോഡ്, പാക്കിംഗ്, ലേബൽ, ബിൽ ഓഫ് എന്റ്രി എന്നിവ ആവശ്യമാണ്.'), ('A', 'A', 'വിലാസം, HS കോഡ് എങ്ങനെ കണ്ടെത്തും?'), ('V', 'wide', 'HS കോഡ്, ഇനത്തിന്റെ തരം അനുസരിച്ച് DGFT ലിസ്റ്റ് കാണുക.'), ('V', 'V', 'സാധനങ്ങൾക്കായി ലേബൽ, മാപ്, MRP, നിയമം പാലിക്കാതെ കസ്റ്റംസ് തടയും.'), ('A', 'wide', 'ഇപ്പോൾ HS കോഡ് പരിശോധിച്ച് പാക്കിംഗ് തയ്യാറാക്കാം.')],
 'മസാലയുടെ HS കോഡ് നിർണ്ണായകം.\nപാക്കിംഗ്, ലേബൽ, ബിൽ ഓഫ്\nഎന്റ്രി.', topics.CTAS['iec'][0], theme='new',
 cap_ml='ഗൾഫിലേക്ക് മസാല അയയ്ക്കാൻ HS കോഡ്, പാക്കിംഗ്, ലേബൽ, ബിൽ ഓഫ് എന്റ്രി ആവശ്യമാണ്. ഈ reel സുഹൃത്തിനും അയയ്ക്കൂ!',
 cap_en='To ship spices to Gulf, you need HS code, packing, labeling, and Bill of Entry. Share with a friend!',
 cap_mg='Gulfil spices send cheyyan HS code, packing, labeling, Bill of Entry venam. Friendine share cheyyuka!')

