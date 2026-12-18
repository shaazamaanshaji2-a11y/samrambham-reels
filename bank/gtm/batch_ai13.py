# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmt034', 'local_shop_gtm', 'A', 'shop', '3 കാര്യം: പുതിയ കടയുടെ സെയിൽസ് പ്ലാൻ', [('A', 'wide', 'സുരേഷേ, പുതിയ കടയുടെ സെയിൽസ് പ്ലാൻ എങ്ങനെ തയ്യാറാക്കും?'), ('V', 'V', 'ബിനൂ, ആദ്യമായി നിങ്ങളുടെ ടാർഗെറ്റ് കസ്റ്റമർ ആരാണെന്ന് ഉറപ്പിക്കുക.'), ('A', 'A', 'അത് എങ്ങനെ കണ്ടെത്താം?'), ('V', 'wide', 'ഒരു നിഷ് കസ്റ്റമറെ മാത്രം ആദ്യം ലക്ഷ്യമിടുക.'), ('V', 'V', 'അവർക്കായി ഒരു പ്രധാന പ്രോബ്ലം സോൾവ് ചെയ്യുക.'), ('A', 'wide', 'ശരി, ഞാൻ ഇത് നോട്ട് ചെയ്തു വെക്കാം.')],
 'ഒരു നിഷ് തിരഞ്ഞെടുക്കുക,\nഒറ്റ പ്രശ്നം പരിഹരിക്കുക', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='കേരളത്തിലെ ലോക്കൽ കടകൾക്ക് പുതിയ കസ്റ്റമർമാരെ കിട്ടാൻ ജിടിഎം പ്ലാൻ സഹായിക്കും.',
 cap_en='Simple marketing plan for new shops in Kerala.',
 cap_mg='New shop thudangunnavar ithu ariyanam.')
