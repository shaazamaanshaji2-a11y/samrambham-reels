# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sft022', 'staff_left', 'A', 'teashop', '3 കാര്യം: ജോലി വിട്ട സ്റ്റാഫിന്റെ\nഡാറ്റ സുരക്ഷിതമാക്കാൻ', [('A', 'wide', 'വിഷ്ണൂ, ജോലി വിട്ടുപോകുന്ന സ്റ്റാഫിന്റെ കയ്യിലെ ഡാറ്റ എങ്ങനെ തിരികെ വാങ്ങും?'), ('V', 'V', 'അനൂ, ആദ്യം തന്നെ ലാപ്ടോപ്പും അക്കൗണ്ടുകളും തിരികെ വാങ്ങിയിരിക്കണം.'), ('A', 'A', 'പിന്നെ വേറെ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'രണ്ടാമതായി ക്ലയന്റ് വിവരങ്ങളും കോൺടാക്റ്റുകളും ചോർന്നുപോകില്ലെന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'മൂന്നാമതായി കമ്മ്യൂണിക്കേഷൻ ആക്സസ് പൂർണ്ണമായി ബ്ലോക്ക് ചെയ്യണം.'), ('A', 'wide', 'ഇത് എന്റെ കടയിൽ പുതിയ ജോലിക്ക് കയറുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'സ്റ്റാഫ് പോകുമ്പോൾ\nഡാറ്റ തിരികെ വാങ്ങുക', topics.CTAS['staff'][0], theme='tip',
 cap_ml='ജോലി വിട്ടുപോകുന്ന സ്റ്റാഫിന്റെ കയ്യിൽ നിന്നും ഡാറ്റയും ലാപ്ടോപ്പും തിരികെ വാങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ.',
 cap_en='3 important things to handle when an employee leaves your business.',
 cap_mg='Joli vittupokunna staffinte kayyil ninnum datayum laptopum thirike vangumbol sradhikkenda 3 karyangal. പുതുതായി ബിസിനസ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.')

