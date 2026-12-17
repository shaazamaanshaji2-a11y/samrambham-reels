# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmt032', 'distributor_route', 'B', 'office', '3 കാര്യം: ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ\nനേരിട്ടോ?', [('A', 'wide', 'രാഹുലേ, ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ സാധനങ്ങൾ വിൽക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, മാർജിൻ നോക്കി വേണം ഇത് തീരുമാനിക്കാൻ.'), ('A', 'A', 'എങ്ങനെയാണ് ഇത് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'കടകളുടെയും ഡിസ്ട്രിബ്യൂട്ടറുടെയും കമ്മീഷൻ കൂട്ടുക.'), ('V', 'V', 'ചെലവ് കഴിഞ്ഞ് ലാഭം കിട്ടുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഞാൻ ഇത് ബിസിനസ് നടത്തുന്ന സഹോദരന് അയക്കാം.')],
 'മാർജിൻ കണക്കാക്കൂ,\nലാഭം ഉറപ്പാക്കൂ.', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='സാധനങ്ങൾ വിപണിയിൽ ഇറക്കുമ്പോൾ മാർജിനും ചെലവും കൃത്യമായി നോക്കണം. ഗൾഫിലോ കേരളത്തിലോ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to decide between direct sales and distributors for your products. Send this to a friend who manages a business.',
 cap_mg='Sadhanangal vipaniyil irakkumbol marginum chelavum krithyamayi nokkanam. Gulfilo Keralathilo business cheyyunna suhruthinu ithu ayachu kodukku.')

