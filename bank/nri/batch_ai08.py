# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrt021', 'returnee_loan', 'A', 'teashop', '3 കാര്യം: നോർക്ക ലോൺ എടുക്കുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, നോർക്ക ലോൺ എടുക്കുമ്പോൾ എന്തൊക്കെയാണ് അറിയേണ്ടത്?'), ('V', 'V', 'അനൂ, ഒന്ന്, രണ്ട് വർഷം എങ്കിലും വിദേശത്ത് ജോലി ചെയ്തിരിക്കണം.'), ('V', 'V', 'രണ്ട്, പാർട്ണർ ബാങ്കുകൾ വഴിയാണ് ഈ വായ്പ നൽകുന്നത്.'), ('V', 'wide', 'മൂന്ന്, കൃത്യമായി തിരിച്ചടച്ചാൽ പലിശയിളവും ലഭിക്കും.'), ('V', 'V', 'മുപ്പത് ലക്ഷം വരെയാണ് ബാങ്ക് വഴി വായ്പ ലഭിക്കുന്നത്.'), ('A', 'wide', 'ഞാൻ ഈ വിവരം നാട്ടിൽ തിരിച്ചെത്തിയ സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'നോർക്ക ലോൺ\nശ്രദ്ധിക്കേണ്ടവ', topics.CTAS['nri'][1], theme='tip',
 cap_ml='നോർക്ക വഴി ബിസിനസ് ലോൺ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ. തിരിച്ചടവ് കൃത്യമായാൽ സബ്\u200cസിഡിയും ആനുകൂല്യങ്ങളും ലഭിക്കും. ഈ വിവരം നാട്ടിൽ തിരിച്ചെത്തിയ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three things to know when taking a Norka loan. Send this to your friend who returned home.',
 cap_mg='Norka vazi business loan edukkumpol arinjirikkanam. Send this to your friend who returned home.')

