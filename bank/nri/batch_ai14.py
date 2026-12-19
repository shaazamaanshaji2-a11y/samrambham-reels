# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrt037', 'returnee_loan', 'A', 'home', '3 കാര്യം: പ്രവാസി വായ്പ എടുക്കുമ്പോൾ\nഅറിഞ്ഞിരിക്കാൻ', [('A', 'wide', 'അരുണേ, പ്രവാസികൾ നാട്ടിൽ വന്ന് ലോൺ എടുക്കുമ്പോൾ എന്തൊക്കെ അറിയണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം തന്നെ കുറഞ്ഞത് രണ്ട് വർഷം വിദേശത്ത് ജോലി ചെയ്തിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ് പ്രധാനമായി ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ബാങ്ക് വഴിയാണ് ലോൺ അനുവദിക്കുന്നതും സബ്\u200cസിഡി തീരുമാനിക്കുന്നതും.'), ('V', 'V', 'മൂന്നാമതായി പണം കൃത്യമായി തിരിച്ചടച്ചാൽ മാത്രമേ ആനുകൂല്യങ്ങൾ കിട്ടൂ.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ അറിഞ്ഞത് ബിസിനസ് തുടങ്ങാൻ വലിയ സഹായമായി.')],
 'പ്രവാസി വായ്പക്ക്\nഇക്കാര്യങ്ങൾ അറിയുക', topics.CTAS['nri'][1], theme='tip',
 cap_ml='പ്രവാസികൾ നാട്ടിൽ വന്ന് വായ്പ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ഇത് വിദേശത്തു നിന്ന് വരാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things for Gulf returnees applying for business loans in Kerala. Send this to someone starting a business.',
 cap_mg='Gulf returnee loan edukkuppol aririyenda karyangal. Share cheyyu koottukarkku.')

