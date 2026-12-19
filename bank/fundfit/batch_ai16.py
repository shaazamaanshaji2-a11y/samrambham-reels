# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd037', 'profitable_shop', 'B', 'shop', 'ലോൺ എടുക്കണോ ഇൻവെസ്റ്ററെ എടുക്കണോ?', [('A', 'wide', 'സുരേഷേ, ലോൺ എടുക്കണോ ഇൻവെസ്റ്ററെ എടുക്കണോ?'), ('V', 'V', 'ബിനൂ, ലാഭത്തിന്റെ പങ്ക് നൽകേണ്ടി വരില്ല ലോൺ എടുത്താൽ.'), ('A', 'A', 'പലിശ കൂടുതൽ ആണെങ്കിലോ?'), ('V', 'wide', 'ഇൻവെസ്റ്റർക്ക് നൽകുന്ന ലാഭ വിഹിതവുമായി താരതമ്യം ചെയ്യുക.'), ('V', 'V', 'സ്ഥിരമായി ലാഭമുള്ള ബിസിനസിന് ലോൺ ആണ് എപ്പോഴും നല്ലത്.'), ('A', 'wide', 'ശരി, ഞാൻ ബാങ്ക് ലോൺ നോക്കാം.')],
 'ബിസിനസ് ലോൺ പരിശോധിക്കുക\nപങ്ക് ലാഭത്തിൽ നൽകരുത്', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='സ്ഥിരമായി ലാഭമുള്ള ബിസിനസിന് ലോൺ ആണോ ഇൻവെസ്റ്റർ ആണോ നല്ലത്? കേരളത്തിലെ ബിസിനസുകാർ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Should you take a bank loan or bring in an investor for your profitable shop in Kerala?',
 cap_mg='Shop-ile business-il loan edukkanam ennano investor-e edukkanam ennano chinthikkunnathu? Ithu kaanu.')

duo('ffd038', 'stock_credit', 'B', 'teashop', 'കടമായി സ്റ്റോക്ക് എടുക്കുന്നതിന്റെ\nഒളിഞ്ഞ ചെലവ്', [('A', 'wide', 'വിഷ്ണൂ, കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ എന്ത് ചെലവാണ് ഉള്ളത്?'), ('V', 'V', 'അനൂ, സപ്ലൈയർമാരുടെ ക്രെഡിറ്റ് വില കൂടുതലായിരിക്കാം.'), ('A', 'A', 'അത് വലിയ വ്യത്യാസം വരുത്തുമോ?'), ('V', 'wide', 'നഷ്ടമാകുന്ന കാഷ് ഡിസ്കൗണ്ട് വലിയ തുകയാകാം.'), ('V', 'V', 'വർക്കിംഗ് ക്യാപിറ്റൽ ലോൺ പലപ്പോഴും ഇതിലും ലാഭകരമാണ്.'), ('A', 'wide', 'ഇനി കണക്ക് നോക്കിയിട്ട് മാത്രം സ്റ്റോക്ക് എടുക്കാം.')],
 'കട സ്റ്റോക്ക് വില പരിശോധിക്കുക\nവർക്കിംഗ് ക്യാപിറ്റൽ ഉപയോഗിക്കുക', topics.CTAS['fundfit'][1], theme='faq',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കുന്നതിന്റെ ഒളിഞ്ഞ ചെലവ് എന്താണ്? കേരളത്തിലെ കടയുടമകൾ അറിയേണ്ട ബിസിനസ് ടിപ്പുകൾ.',
 cap_en='The hidden cost of buying stock on credit for business owners in Kerala.',
 cap_mg='Kadamaayi stock edukkuvante hidden cost enthanennu ariyamo? Ithu ariyuka.')

