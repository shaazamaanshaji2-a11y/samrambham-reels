# acc: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd016', 'notice_holder', 'A', 'shop', 'മൂന്ന് വർഷം കഴിഞ്ഞ\nജിഎസ്റ്റി റിട്ടേൺ ഫയൽ ചെയ്യാമോ?', [('A', 'wide', 'സുരേഷേ, കുറേ കാലമായി മുടങ്ങിക്കിടക്കുന്ന ജിഎസ്റ്റി റിട്ടേൺ ഇപ്പോൾ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'ബിനൂ, പഴയ റിട്ടേണുകൾക്ക് ഇപ്പോൾ ഒരു പുതിയ സമയപരിധി വന്നിട്ടുണ്ട്.'), ('A', 'A', 'അതെന്താണ് പുതിയ നിയമം പറയുന്നത്?'), ('V', 'wide', 'ഡ്യൂ ഡേറ്റ് കഴിഞ്ഞ് മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ആ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.'), ('V', 'V', 'രണ്ടായിരത്തി ഇരുപത്തിയഞ്ച് ജൂലൈ മുതലാണ് ഈ പുതിയ നിയമം നിലവിൽ വന്നത്.'), ('A', 'wide', 'അപ്പോൾ വേഗം തന്നെ ബാക്കിയുള്ളവ തീർക്കണം അല്ലേ?')],
 'പഴയ റിട്ടേണുകൾ\nമൂന്ന് വർഷത്തിനുള്ളിൽ തീർക്കുക', topics.CTAS['acc'][1], theme='new',
 cap_ml='ജിഎസ്റ്റി പോർട്ടലിൽ റിട്ടേൺ ഫയൽ ചെയ്യുന്നതിന് പുതിയ സമയപരിധി നിശ്ചയിച്ചിട്ടുണ്ട്. മൂന്ന് വർഷം കഴിഞ്ഞാൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യപ്പെടും. ഇത് നിങ്ങളുടെ ബിസിനസ് ഗ്രൂപ്പുകളിലേക്ക് അയക്കൂ.',
 cap_en='The GST portal now blocks returns once 3 years have passed from the due date. Clear your pending filings soon. Share this in your business groups.',
 cap_mg='GST portalil return file cheyyan ippo 3 varshathe samayaparithi undu. Pazhaya pending returnukal vegam theerkkan sradhikkoo. Ithu ningalude business groupukalilekku ayakkoo.')
