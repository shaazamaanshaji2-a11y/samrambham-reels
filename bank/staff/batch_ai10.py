# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd019', 'training_bond', 'B', 'office', 'ട്രെയിനിംഗ് ബോണ്ട് തുക മുഴുവൻ\nഈടാക്കാനാകുമോ?', [('A', 'wide', 'രാഹുലേ, ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിച്ചാൽ മുഴുവൻ തുകയും ഈടാക്കാനാകുമോ?'), ('V', 'V', 'നേഹേ, ഇല്ല, കോടികൾ ഈടാക്കാൻ നിയമപരമായി ബുദ്ധിമുട്ടാണ്.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ഈ തുക കണക്കാക്കുന്നത്?'), ('V', 'wide', 'യഥാർത്ഥ പരിശീലന ചിലവ് മാത്രമെ കോടതി അനുവദിക്കൂ.'), ('V', 'V', 'റീസണബിൾ ആയ തുക മാത്രമെ ബോണ്ടിൽ വയ്ക്കാൻ പാടൂ.'), ('A', 'wide', 'അപ്പോൾ ബോണ്ട് വെക്കുമ്പോൾ ഈ കാര്യം ശ്രദ്ധിക്കണം അല്ലേ.')],
 'യഥാർത്ഥ ചിലവ് മാത്രം ബോണ്ടിൽ\nവെക്കുക.\nനിയമപരമായ വശങ്ങൾ പരിശോധിക്കുക.', topics.CTAS['staff'][0], theme='new',
 cap_ml='ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിക്കുമ്പോൾ മുഴുവൻ തുകയും തിരികെ ചോദിക്കാൻ നിയമപരമായി സാധിക്കില്ല. യഥാർത്ഥ പരിശീലന ചിലവ് മാത്രമെ ഈടാക്കാൻ പറ്റൂ. ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Training bonds and enforceable compensation limits in business. Send this reel to a friend starting a business.',
 cap_mg='Training bond oppduvikkumbol muzhuvan thukayum thirike chodikkan sadikkilla. Ee reel puthiya business thudangunna suhruthinu ayachu kodukkoo.')
