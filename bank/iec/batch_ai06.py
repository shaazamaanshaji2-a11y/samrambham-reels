# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('iet014', 'service_export', 'A', 'cafe', '3 കാര്യം: സർവീസ് എക്സ്പോർട്ട്\nനിയമങ്ങൾ!', [('A', 'wide', 'റോഷാ, 3 കാര്യം: സർവീസ് എക്സ്പോർട്ട് നിയമങ്ങൾ!'), ('V', 'V', 'ആൽവിനേ, ആദ്യമായി സേവനങ്ങൾ കയറ്റുമതി ചെയ്യുമ്പോൾ അറിയേണ്ടത്.'), ('A', 'A', 'സർവീസിന് ഐഇസി വേണോ?'), ('V', 'wide', 'ആനുകൂല്യങ്ങൾ എടുക്കുമ്പോൾ ഐഇസി നിർബന്ധമാണ്.'), ('V', 'V', 'ബില്ലിംഗ് ചെയ്യുന്ന തീയതിയിൽ ഐഇസി കയ്യിൽ ഉണ്ടായിരിക്കണം.'), ('A', 'A', 'പഴയ സ്കീമുകൾ ഇപ്പോഴും കിട്ടുമോ?'), ('V', 'wide', 'ഇല്ല, പഴയ പല സ്കീമുകളും നിലവിലില്ല.'), ('A', 'wide', 'ഇക്കാര്യം ഞാൻ ശ്രദ്ധിക്കാം.')],
 'ബില്ലിംഗ് ചെയ്യുന്നതിന് മുൻപ്\nഐഇസി എടുക്കുക', topics.CTAS['iec'][1], theme='tip',
 cap_ml='സർവീസ് എക്സ്പോർട്ട് ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Important things to know when exporting services to foreign clients.',
 cap_mg='Service export cheyumbol arinjirikkenda pradhana karyangal.')

