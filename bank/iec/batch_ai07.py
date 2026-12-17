# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied016', 'service_export', 'B', 'cafe', 'സർവീസ് എക്സ്പോർട്ടിന് ഐഇസി\nനിർബന്ധമാണോ?', [('A', 'wide', 'റോഷാ, സർവീസ് എക്സ്പോർട്ടിന് ഐഇസി നിർബന്ധമാണോ?'), ('V', 'V', 'ആൽവിനേ, സേവനങ്ങൾ കയറ്റി അയക്കുമ്പോൾ എപ്പോഴും ഐഇസി വേണമെന്നില്ല.'), ('A', 'A', 'പിന്നെ എപ്പോഴാണ് ഇത് ആവശ്യമായി വരുന്നത്?'), ('V', 'wide', 'ഫോറിൻ ട്രേഡ് പോളിസി പ്രകാരം ആനുകൂല്യങ്ങൾ എടുക്കുമ്പോൾ ഐഇസി വേണം.'), ('V', 'V', 'ബില്ലിംഗ് ചെയ്യുന്ന തീയതിക്ക് മുൻപ് തന്നെ ഇത് കയ്യിൽ കരുതണം.'), ('A', 'A', 'പഴയതുപോലെ ക്യാഷ് ഇൻസെന്റീവ് കിട്ടുമോ?'), ('V', 'wide', 'ഇല്ല, പഴയ എസ്ഇഐഎസ് സ്കീം നിലവിലില്ല, നിയമങ്ങൾ ശ്രദ്ധിക്കുക.'), ('A', 'wide', 'വിശദാംശങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കാം.')],
 'സേവനങ്ങൾ നൽകും മുൻപ്\nഐഇസി കരുതുക', topics.CTAS['iec'][0], theme='new',
 cap_ml='സർവീസ് എക്സ്പോർട്ട് ചെയ്യുന്നവർ പുതിയ നിയമങ്ങൾ അറിഞ്ഞിരിക്കുക. ഫോറിൻ ട്രേഡ് പോളിസി മാറ്റങ്ങൾ പരിശോധിക്കൂ.',
 cap_en='Service export IEC rules in Kerala. Know when you need code under FTP policy.',
 cap_mg='Service export-nu IEC nirmandamano? Foreign trade policy anugrahangal edukkumbozhe ithu thev varunnu.')

