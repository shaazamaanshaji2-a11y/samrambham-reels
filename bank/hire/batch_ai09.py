# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrt026', 'hiring_mistake', 'A', 'office', '3 കാര്യം: ഇന്റർവ്യൂവിൽ ചോദിക്കേണ്ട\nചോദ്യങ്ങൾ എന്തൊക്കെ?', [('A', 'wide', 'രാഹുലേ, 3 കാര്യം: ഇന്റർവ്യൂവിൽ ചോദിക്കേണ്ട ചോദ്യങ്ങൾ എന്തൊക്കെ?'), ('V', 'V', 'നേഹേ, അവർ മുൻപ് ചെയ്ത ജോലിയെക്കുറിച്ച് ചോദിക്കുക.'), ('A', 'A', 'ഭാവിയിലെ കാര്യങ്ങൾ ചോദിച്ചാൽ പോരെ?'), ('V', 'wide', 'അല്ല, മുൻപ് ചെയ്ത കാര്യങ്ങൾ ചോദിക്കുന്നതാണ് നല്ലത്.'), ('V', 'V', 'ചെറിയൊരു പ്രായോഗിക ജോലിയും ചെയ്യിച്ചു നോക്കാം.'), ('A', 'wide', 'ഇത് തെറ്റായ ആളെ ഒഴിവാക്കാൻ സഹായിക്കും.')],
 'കൃത്യമായ ചോദ്യങ്ങൾ\nനല്ല ജീവനക്കാരെ തരും', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ഇന്റർവ്യൂവിൽ മുൻകാല ജോലിയെക്കുറിച്ച് ചോദിക്കുകയും ഒരു ചെറിയ ടാസ്ക് നൽകുകയും ചെയ്യുക. തെറ്റായ നിയമനങ്ങൾ ഒഴിവാക്കാം.',
 cap_en='Ask about past work and give a small task during interviews. Avoid wrong hires easily.',
 cap_mg='ഇന്റർവ്യൂവിൽ നല്ല ആളെ കണ്ടെത്താൻ സഹായിക്കുന്ന ഈ വിവരങ്ങൾ ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.')

