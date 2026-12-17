# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fst019', 'packaged_food', 'B', 'office', '3 കാര്യം: ഫുഡ് പാക്കറ്റിൽ നിർബന്ധം', [('A', 'wide', 'രാഹുലേ, പാക്ക് ചെയ്ത ഭക്ഷണത്തിൽ ലേബൽ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'നേഹേ, ഒന്ന്, ഉൽപ്പന്നത്തിന്റെ പേരും ചേരുവകളും കൃത്യമായി രേഖപ്പെടുത്തണം.'), ('V', 'V', 'രണ്ട്, പതിനാല് അക്ക എഫ്എസ്എസ്എഐ നമ്പറും ലോഗോയും വ്യക്തമായി കാണിക്കണം.'), ('V', 'wide', 'മൂന്ന്, നിർമ്മാണ തീയതിയും ഉപയോഗ കാലാവധിയും കൃത്യമായി പ്രിന്റ് ചെയ്യണം.'), ('A', 'A', 'ഇവ പാലിച്ചില്ലെങ്കിൽ എന്തെങ്കിലും പ്രശ്നം വരുമോ?'), ('V', 'V', 'ചട്ടങ്ങൾ പാലിക്കാത്ത ഉൽപ്പന്നങ്ങൾ വിറ്റാൽ വലിയ പിഴയും നിയമ നടപടിയും വരാം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ലേബൽ പരിശോധിച്ചു തിരുത്താം.')],
 'പാക്കറ്റിൽ ലേബൽ ഇല്ലാെങ്കിൽ\nവലിയ പിഴ വരാം.', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='ഭക്ഷണ സാധനങ്ങൾ പാക്ക് ചെയ്ത് വിൽക്കുന്നവർ ലേബലിൽ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ഫുഡ് ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important labelling rules for packaged food business owners. Share this with your business friends.',
 cap_mg='Food packaging cheyyunna koottukarkku ee reel share cheyyu.')

