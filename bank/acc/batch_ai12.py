# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act026', 'freelancer_itr', 'B', 'home', '3 കാര്യം: ഫ്രീലാൻസർ ഐടിആർ ഫയൽ ചെയ്യാൻ', [('A', 'wide', 'അരുണേ, ഫ്രീലാൻസർക്ക് ഐടിആർ ഫയൽ ചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'സ്നേഹേ, വരുമാനത്തിന്റെ രേഖകളും ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റും പ്രധാനമാണ്.'), ('A', 'A', 'മറ്റെന്തെങ്കിലും വിവരങ്ങൾ ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'ചെലവുകളുടെ ബില്ലുകളും നികുതി രേഖകളും സൂക്ഷിക്കണം.'), ('V', 'V', 'പ്രൊഫഷണലുകൾക്കായി പ്രിസംപ്റ്റീവ് ടാക്സേഷൻ ലഭ്യമാണ്.'), ('A', 'wide', 'ഞാൻ ഈ രേഖകൾ എല്ലാം തയ്യാറാക്കാം.')],
 'ഫ്രീലാൻസർമാർ വരുമാന രേഖകൾ\nസൂക്ഷിക്കുക\nകൃത്യമായി ഐടിആർ നൽകുക', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസർമാർക്ക് ഐടിആർ ഫയൽ ചെയ്യാൻ ഏതൊക്കെ രേഖകളാണ് ആവശ്യം? ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റ്, ചെലവ് രേഖകൾ എന്നിവ നിർബന്ധമായും വേണം. ഐടിആർ ഫയൽ ചെയ്യേണ്ട ഫ്രീലാൻസർ കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What do freelancers need to file ITR? Bank statements, income records, and expense bills are essential. Share this video with freelancers who need to file their taxes.',
 cap_mg='freelancersinu itr file cheyyan entokke venam? bank statementum varumana rekakalum venam. ithu ariyendatulla freelancernu share cheythu kodukku.')

