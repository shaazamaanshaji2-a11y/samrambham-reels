# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act012', 'freelancer_itr', 'B', 'gulfoffice', '3 കാര്യം: ഫ്രീലാൻസർ ഐടിആർ ഫയൽ ചെയ്യാൻ', [('A', 'wide', 'ആസിഫേ, ഫ്രീലാൻസർക്ക് ഐടിആർ ഫയൽ ചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ഷഹാനേ, മൂന്ന് പ്രധാന കാര്യങ്ങളാണ് ഇതിനായി ശ്രദ്ധിക്കേണ്ടത്.'), ('A', 'A', 'ആദ്യം എന്താണ് നോക്കേണ്ടത്?'), ('V', 'wide', 'ആകെയുള്ള വരവും ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റും കൃത്യമായി എടുക്കണം.'), ('V', 'V', 'പിന്നെ പ്രെസെംറ്റീവ് ടാക്സേഷൻ രീതികളും നോക്കണം.'), ('A', 'wide', 'ഇനി ഇത് നോക്കി ബാക്കി ചെയ്യാം.')],
 'ഫ്രീലാൻസർ ഐടിആർ\nകൃത്യമായി ഫയൽ ചെയ്യൂ', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസർമാർ ഐടിആർ ഫയൽ ചെയ്യുമ്പോൾ ബാങ്ക് രേഖകളും വരുമാന കണക്കുകളും സൂക്ഷിക്കണം. പുതിയ നിയമങ്ങൾ അറിഞ്ഞിരിക്കുക. ഈ വിവരം ഫ്രീലാൻസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Freelancers need proper bank records and income details for ITR filing. Know the latest tax rules. Send this to a freelancer friend.',
 cap_mg='freelancers itr file cheyumbol bank rekohalum varumana kanakukalum sookshikanam. puthiya niyamangal arinjirikkuka. ithu freelancersnodu parayu.')

