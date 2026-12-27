# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd044', 'small_trader_acc', 'B', 'shop', 'സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി\nറിട്ടേൺ ഫയൽ ചെയ്യണോ?', [('A', 'wide', 'സുരേഷേ, സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'ബിനൂ, കച്ചവടം നടന്നിട്ടില്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ നിർബന്ധമായും കൊടുക്കണം.'), ('A', 'A', 'അതായത് നിൽ റിട്ടേൺ കൊടുക്കേണ്ടി വരുമോ?'), ('V', 'wide', 'അതെ, പൂജ്യം കണക്കാണെങ്കിലും പോർട്ടലിൽ അത് ഫയൽ ചെയ്തിരിക്കണം.'), ('V', 'V', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ആ റിട്ടേൺ ലോക്ക് ചെയ്യും.'), ('A', 'wide', 'ശരി, ഇത് സമയം തെറ്റാതെ ചെയ്യാൻ ശ്രദ്ധിക്കണം.')],
 'കച്ചവടം ഇല്ലെങ്കിലും റിട്ടേൺ\nവേണം,\nവൈകിയാൽ ബ്ലോക്ക് ആകും.', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കച്ചവടം ഇല്ലെങ്കിൽ പോലും ജിഎസ്ടി റിട്ടേൺ കൃത്യമായി ഫയൽ ചെയ്യേണ്ടതുണ്ട്. മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ഇത് ലോക്ക് ചെയ്യും.',
 cap_en='GST returns must be filed even with zero sales. The portal locks returns after three years.',
 cap_mg='Kachavadam illenkilum GST return kachavattam illenkilum file cheyyanam. Portal 3 varsham kazhinjal lock akum.')

duo('acd045', 'freelancer_itr', 'A', 'cafe', 'ഫ്രീലാൻസർക്ക് ഐടിആർ ഫയൽ ചെയ്യാൻ\nഎന്തൊക്കെ വേണം?', [('A', 'wide', 'റോഷാ, ഫ്രീലാൻസർക്ക് ഐടിആർ ഫയൽ ചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ആൽവിനേ, വരുമാനത്തിന്റെ കണക്കും ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റും പ്രധാനമാണ്.'), ('A', 'A', 'പുതിയ നിയമപ്രകാരം എന്തെങ്കിലും മാറ്റമുണ്ടോ?'), ('V', 'wide', 'ഇൻകം ടാക്സ് ആക്ട് മാറിയതുവഴി പുതിയ സെക്ഷനുകളാണ് ബാധകം.'), ('V', 'V', 'വരുമാനത്തിന് അനുസരിച്ച് പ്രിസംപ്റ്റീവ് ടാക്സേഷനും നോക്കാം.'), ('A', 'wide', 'ഇത് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കാം.')],
 'ഫ്രീലാൻസർ സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ.', topics.CTAS['acc'][0], theme='crm',
 cap_ml='ഫ്രീലാൻസർമാർ ഐടിആർ ഫയൽ ചെയ്യുമ്പോൾ പുതിയ ടാക്സ് നിയമങ്ങളും സെക്ഷനുകളും അറിഞ്ഞിരിക്കണം. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Freelancers need proper income records and bank statements for ITR. Share this with a friend.',
 cap_mg='Freelancer ITR file cheyyan bank statementum varumanakkankum venam. Ith kootukarkku ayachu kodukku.')

duo('act046', 'small_trader_acc', 'B', 'teashop', '3 കാര്യം: അക്കൗണ്ടന്റ് ഇല്ലാതെ കണക്ക്\nസൂക്ഷിക്കാൻ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: അക്കൗണ്ടന്റ് ഇല്ലാതെ കണക്ക് സൂക്ഷിക്കാൻ?'), ('V', 'V', 'അനൂ, ആദ്യം എല്ലാ വരവും ചെലവും കൃത്യമായി എഴുതിവെക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ഡിജിറ്റൽ ബില്ലുകളും ഇൻവോയ്സുകളും സുരക്ഷിതമായി സൂക്ഷിക്കുക.'), ('V', 'V', 'മൂന്നാമതായി ജിഎസ്ടി കണക്കുകൾ കൃത്യമായ സമയത്ത് നോക്കുക.'), ('A', 'wide', 'ഇതുപോലെ സ്വയം ചെയ്യാവുന്നതാണ്.')],
 'കണക്കുകൾ സ്വയം സൂക്ഷിക്കാം,\nസൂക്ഷ്മതയോടെ മുന്നോട്ട് പോകൂ.', topics.CTAS['acc'][1], theme='tip',
 cap_ml='അക്കൗണ്ടന്റ് ഇല്ലാതെ ബിസിനസ് കണക്കുകൾ സ്വയം സൂക്ഷിക്കാൻ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ബില്ലുകളും വരവ് ചെലവുകളും കൃത്യമായി സൂക്ഷിക്കുക.',
 cap_en='Manage business accounts yourself by keeping proper track of income, expenses, and bills.',
 cap_mg='Accounts illathe kanakkukal suyamaai sookshikkan 3 karyangal sradhikkuka. Billum varavum chelavum ezhuthi vekkuka.')

