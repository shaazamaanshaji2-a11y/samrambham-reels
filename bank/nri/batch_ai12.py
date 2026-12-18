# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrt032', 'returnee_loan', 'A', 'teashop', '3 കാര്യം: പ്രവാസി ബിസിനസ് വായ്പകൾ', [('A', 'wide', 'വിഷ്ണൂ, പ്രവാസികൾക്കായി നാട്ടിൽ ബിസിനസ് ലോൺ എടുക്കുമ്പോൾ എന്തൊക്കെ അറിയണം?'), ('V', 'V', 'അനൂ, ആദ്യം തന്നെ രണ്ട് വർഷമെങ്കിലും വിദേശത്ത് ജോലി ചെയ്തിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ബാങ്ക് വഴിയാണ് ലോൺ അനുവദിക്കുന്നത്, സബ്\u200cസിഡി വ്യവസ്ഥകൾ അറിയുക.'), ('V', 'V', 'കൃത്യമായ തിരിച്ചടവ് ഉണ്ടെങ്കിൽ മാത്രമേ പലിശ ഇളവ് ലഭിക്കുകയുള്ളൂ.'), ('A', 'wide', 'ഇക്കാര്യങ്ങൾ ഇനി ഓർമ്മ വെച്ച് മുന്നോട്ട് പോകാം.')],
 'പ്രവാസി വായ്പകൾക്ക്\nകൃത്യമായ രേഖകൾ വേണം', topics.CTAS['nri'][1], theme='tip',
 cap_ml='പ്രവാസികൾ ബിസിനസ് വായ്പ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ഈ വിവരം ഗൾഫിൽ നിന്ന് മടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things to know when taking business loans as a NRI returnee. Share this with your returning friend.',
 cap_mg='Pravasikal business loan edukkumbol ariyendya karyangal. Share this with your returning friend.')

