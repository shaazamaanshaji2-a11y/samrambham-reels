# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd038', 'nil_filer', 'A', 'shop', 'സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി\nറിട്ടേൺ ഫയൽ ചെയ്യണോ?', [('A', 'wide', 'സുരേഷേ, സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'ബിനൂ, കച്ചവടം നടന്നിട്ടില്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ നിർബന്ധമാണ്.'), ('A', 'A', 'അതായത് നിൽ റിട്ടേൺ നൽകണം എന്നാണോ?'), ('V', 'wide', 'അതെ, സെയിൽ ഇല്ലെങ്കിൽ പോലും നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണം.'), ('V', 'V', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ വഴി ഫയൽ ചെയ്യാൻ കഴിയില്ല.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ബാക്കി കണക്കുകൾ ശരിയാക്കാം.')],
 'കച്ചവടം ഇല്ലെങ്കിലും\nറിട്ടേൺ മുടക്കരുത്', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കച്ചവടം ഒന്നും നടന്നിട്ടില്ലെങ്കിൽ പോലും ജിഎസ്ടി റിട്ടേൺ നൽകാൻ ശ്രദ്ധിക്കുക. കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Remember to file GST returns even if there are no sales. Keep your accounts updated. Send this to your business friend.',
 cap_mg='Kachavadam onnum nadannitillenkil polum GST return nalkaan sradhikkuka. Kanakkukal kooti vekkuka. Ithu business cheyyunnu suhruthinu ayachu kodukku.')

duo('acd039', 'small_trader_acc', 'B', 'teashop', 'അക്കൗണ്ടന്റ് ഇല്ലാതെ കണക്ക് എങ്ങനെ\nസൂക്ഷിക്കാം?', [('A', 'wide', 'വിഷ്ണൂ, അക്കൗണ്ടന്റ് ഇല്ലാതെ ചെറിയ കടയുടെ കണക്ക് എങ്ങനെ സൂക്ഷിക്കാം?'), ('V', 'V', 'അനൂ, ചെറിയ ബിസിനസുകൾക്ക് ഇപ്പോൾ ഡിജിറ്റൽ ആപ്പുകൾ വഴി കണക്ക് നോക്കാം.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് പ്രധാന ഗുണം?'), ('V', 'wide', 'വരവും ചെലവും കൃത്യമായി രേഖപ്പെടുത്താൻ ഇത് എളുപ്പമാണ്.'), ('V', 'V', 'ടാക്സ് ഫയൽ ചെയ്യുന്ന സമയത്ത് തെറ്റുകൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ഈ ആപ്പ് ഡൗൺലോഡ് ചെയ്ത് നോക്കാം.')],
 'ഡിജിറ്റൽ ആപ്പുകൾ വഴി\nകണക്കുകൾ സൂക്ഷിക്കാം', topics.CTAS['acc'][1], theme='new',
 cap_ml='ചെറിയ കടകൾ നടത്തുന്നവർക്ക് അക്കൗണ്ടന്റ് ഇല്ലാതെ തന്നെ കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കാൻ വഴികളുണ്ട്. ഈ വിവരം നിങ്ങളുടെ കട നടത്തുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Small business owners can manage accounts digitally without an accountant. Send this to your friend running a shop.',
 cap_mg='Cheriya kadakal nadathunnavarkku accountant illathe thanne kanakkukal sradhikkam. Ithu kada nadathunna suhruthinu ayachu kodukku.')

duo('act040', 'freelancer_itr', 'B', 'home', '3 കാര്യം: ഫ്രീലാൻസർ ഐടിആർ ഫയൽ ചെയ്യാൻ', [('A', 'wide', 'അരുണേ, ഫ്രീലാൻസർമാർ ഐടിആർ ഫയൽ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം നിങ്ങളുടെ ആനുവൽ വരുമാനത്തിന്റെ കണക്കുകൾ ശേഖരിക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ബിസിനസ് ചെലവുകൾ കൃത്യമായി രേഖപ്പെടുത്തി വെക്കുക.'), ('V', 'V', 'മൂന്നാമതായി പുതിയ നിയമപ്രകാരമുള്ള ടാക്സ് സ്ലാബ് പരിശോധിക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഞാൻ ഇനിമുതൽ കൃത്യമായി പാലിക്കാം.')],
 'ഫ്രീലാൻസർമാർ വരുമാന കണക്കുകൾ\nകൃത്യമായി സൂക്ഷിക്കുക', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസർമാർ ഐടിആർ ഫയൽ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ഈ വിവരം ഫ്രീലാൻസർ ആയ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things freelancers should know while filing ITR. Send this to your freelancer friend.',
 cap_mg='Freelancers ITR file cheyyumbol arinjirikkanam karyangal. Ithu freelancer aaya suhruthinu ayachu kodukku.')

