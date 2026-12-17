# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrt013', 'returnee_loan', 'A', 'teashop', '3 കാര്യം: പ്രവാസി ലോൺ എടുക്കുമ്പോൾ\nഅറിയാൻ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: പ്രവാസി ലോൺ എടുക്കുമ്പോൾ അറിയാൻ.'), ('V', 'V', 'അനൂ, ആദ്യമായി കുറഞ്ഞത് രണ്ട് വർഷം വിദേശത്ത് ജോലി ചെയ്ത് സ്ഥിരമായി മടങ്ങിയവർ ആയിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ബാങ്ക് വഴിയാണ് ലോൺ പരിശോധനയും അനുമതിയും നൽകുന്നത്.'), ('V', 'V', 'മൂന്നാമതായി കൃത്യമായി തിരിച്ചടച്ചാൽ മാത്രമേ സബ്\u200cസിഡി ആനുകൂല്യങ്ങൾ കിട്ടൂ.'), ('A', 'wide', 'ഇത് നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ നോക്കുന്ന പ്രവാസി കൂട്ടുകാരന് അയച്ചു കൊടുക്കാം.')],
 'ലോൺ ശരിയാക്കാൻ\nകൃത്യമായ രേഖകൾ', topics.CTAS['nri'][1], theme='tip',
 cap_ml='പ്രവാസി ലോണുകൾ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Essential points to know when applying for returnee loans.',
 cap_mg='Pravasi loans edukkumbol ariyendi varunna karyangal.')

