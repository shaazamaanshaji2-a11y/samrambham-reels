# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sft007', 'consultant_intern', 'B', 'cafe', '3 കാര്യം: കൺസൾട്ടന്റിന്\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ മതിയോ?', [('A', 'wide', 'റോഷാ, കൺസൾട്ടന്റായി ജോലിക്ക് വരുന്നവർക്ക് സാധാരണ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകിയാൽ മതിയോ?'), ('V', 'V', 'ആൽവിനേ, തീർച്ചയായും പോരാ, അവർക്കായി പ്രത്യേകം കൺസൾട്ടന്റ് കരാർ തന്നെ വേണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് അതിൽ പ്രധാനമായും ഉൾപ്പെടുത്തേണ്ടത്?'), ('V', 'wide', 'ജോലിയുടെ വ്യാപ്തി, പ്രതിഫലം, ഐപി അസൈൻമെന്റ് എന്നിവ വ്യക്തമായി എഴുതിയിരിക്കണം.'), ('V', 'V', 'ഇത് സ്റ്റാഫ് നിയമന കരാറിൽ നിന്നും തികച്ചും വ്യത്യസ്തമാണ്.'), ('A', 'wide', 'ഇനിമുതൽ കൺസൾട്ടന്റുകൾക്ക് പ്രത്യേക കരാർ നൽകാം.')],
 'കൺസൾട്ടന്റ് കരാർ\nവ്യക്തമായി തയ്യാറാക്കുക', topics.CTAS['staff'][0], theme='tip',
 cap_ml='കൺസൾട്ടന്റുകളെയും ഫ്രീലാൻസർമാരെയും നിയമിക്കുമ്പോൾ സാധാരണ അപ്പോയിന്റ്മെന്റ് ലെറ്ററിന് പകരം എന്ത് കരാറാണ് വേണ്ടത്?',
 cap_en='Why consultants and freelancers need a separate agreement instead of a standard employee appointment letter.',
 cap_mg='Consultant agreements versus employee appointment letters for businesses.')

