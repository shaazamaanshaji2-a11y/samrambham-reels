# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sft025', 'staff_left', 'B', 'cafe', '3 കാര്യം: ജോലി വിട്ട സ്റ്റാഫ്', [('A', 'wide', 'റോഷാ, 3 കാര്യം: ജോലി വിട്ട സ്റ്റാഫ് കസ്റ്റമറെ കൊണ്ടുപോയാൽ?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം തന്നെ കോൺഫിഡൻഷ്യൽ കരാർ ഉണ്ടോ എന്ന് പരിശോധിക്കുക.'), ('A', 'A', 'പിന്നെ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'കമ്പനിയുടെ ഡാറ്റയും ലാപ്ടോപ്പും തിരികെ വാങ്ങണം.'), ('V', 'V', 'തൊഴിലിൽ ഇരിക്കുമ്പോൾ നോൺ സോളിസിറ്റേഷൻ ക്ലോസ് ബാധകമാണ്.'), ('A', 'wide', 'ഈ നിയമങ്ങൾ ഉടൻ തന്നെ നടപ്പിലാക്കാം.')],
 'ജോലി വിട്ടുപോയാലും\nവിവരങ്ങൾ സുരക്ഷിതം.', topics.CTAS['staff'][0], theme='tip',
 cap_ml='സ്റ്റാഫ് ജോലി വിട്ടുപോകുമ്പോൾ ബിസിനസ്സ് ഉടമകൾ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Things business owners should know when staff leave. Share this with others.',
 cap_mg='Staff joli vittu pokumbol sradhikkenda karyangal. Ethu friendin ayakku.')

