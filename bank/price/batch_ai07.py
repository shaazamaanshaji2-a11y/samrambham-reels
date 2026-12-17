# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prt016', 'price_raise', 'B', 'office', '3 കാര്യം: വില കൂട്ടിയാൽ കസ്റ്റമർ\nപോകുമോ?', [('A', 'wide', 'രാഹുലേ, വില കൂട്ടിയാൽ കസ്റ്റമർ പോകുമോ?'), ('V', 'V', 'നേഹേ, കാരണങ്ങൾ ബോധ്യപ്പെടുത്തിയാൽ കസ്റ്റമർമാർ സഹകരിക്കും.'), ('A', 'A', 'എങ്ങനെയാണ് ഇത് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'മുന്നറിയിപ്പ് നൽകി കൃത്യമായ കാരണം വ്യക്തമാക്കുക.'), ('V', 'V', 'ഗുണനിലവാരം ഉയർത്തുകയും ചെയ്യുക.'), ('A', 'wide', 'ഇനി കൃത്യമായ രീതിയിൽ മാറ്റങ്ങൾ വരുത്താം.')],
 'കാരണം വ്യക്തമാക്കുക\nമുന്നറിയിപ്പ് നൽകുക', topics.CTAS['price'][0], theme='tip',
 cap_ml='വില കൂട്ടേണ്ടി വരുമ്പോൾ കസ്റ്റമർമാരെ നഷ്ടപ്പെടാതെ എങ്ങനെ മുന്നോട്ട് കൊണ്ടുപോകാം? ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to raise prices without losing customers? Pay attention to these things. Send this info to your friend.',
 cap_mg='Vila koottendi varumbol customermare nashtappedathe engane munnott kondupokam? Ee karyangal sraddhikkuka. Ee vivaram ningalude suhruthinu ayachu kodukkoo.')

