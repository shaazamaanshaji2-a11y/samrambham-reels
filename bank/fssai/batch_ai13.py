# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fst031', 'packaged_food', 'B', 'shop', '3 കാര്യം: ഫുഡ് ലേബലിൽ നിർബന്ധം', [('A', 'wide', 'സുരേഷേ, പാക്ക് ചെയ്ത ഭക്ഷണ സാധനങ്ങൾ വിൽക്കുമ്പോൾ ലേബലിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം?'), ('V', 'V', 'ബിനൂ, ഒന്നാമതായി, ഉൽപ്പന്നത്തിന്റെ പേരും ചേരുവകളുടെ വിവരങ്ങളും ഭാരക്രമത്തിൽ കൃത്യമായി എഴുതണം.'), ('V', 'V', 'രണ്ടാമതായി, പതിനാലക്ക എഫ്എസ്എസ്എഐ നമ്പറും അതിന്റെ ലോഗോയും പാക്കറ്റിന് പുറത്ത് ഉണ്ടായിരിക്കണം.'), ('V', 'wide', 'മറ്റൊന്ന്, നിർമ്മാതാവിന്റെ വിവരങ്ങളും വെജിറ്റേറിയൻ അല്ലെങ്കിൽ നോൺ വെജിറ്റേറിയൻ ചിഹ്നവും നിർബന്ധമാണ്.'), ('A', 'A', 'ഇവ ഇല്ലാതിരുന്നാൽ എന്തെങ്കിലും പ്രശ്നം വരുമോ?'), ('V', 'V', 'കൃത്യമായ വിവരങ്ങൾ ഇല്ലാതെ വിപണനം ചെയ്താൽ വലിയ പിഴയും നിയമനടപടികളും വരാം.'), ('A', 'wide', 'പാക്കിംഗ് നടത്തുമ്പോൾ ഇക്കാര്യങ്ങൾ ഇനി മുതൽ ശ്രദ്ധിക്കാം.')],
 'പാക്കറ്റുകളിൽ ലേബൽ നിർബന്ധം,\nനിയമങ്ങൾ പാലിക്കുക.', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='പാക്ക് ചെയ്ത ഭക്ഷ്യ ഉൽപ്പന്നങ്ങളുടെ ലേബലിൽ എന്തൊക്കെ വേണം? ബിസിനസ് ചെയ്യുന്ന ഒരു സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What is mandatory on packaged food labels? Send this video to someone starting a food packing business.',
 cap_mg='Pack cheytha food itemsile labelil enthellam venam? Food business thudangunna oru frindinu ee reel ayach kodukku.')

