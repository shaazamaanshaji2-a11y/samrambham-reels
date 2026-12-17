# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd016', 'partnership_raise', 'A', 'office', 'ഈട് ഇല്ലാതെ ലോൺ കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, ഈട് ഇല്ലാതെ ലോൺ കിട്ടുമോ?'), ('V', 'V', 'നേഹേ, സിജിറ്റ്എംഎസ്ഇ പദ്ധതി വഴി ഈട് ഇല്ലാതെ ലോൺ കിട്ടും.'), ('A', 'A', 'അത് ആർക്കൊക്കെയാണ് ലഭിക്കുന്നത്?'), ('V', 'wide', 'അർഹരായ ചെറുകിട സംരംഭകർക്ക് ബാങ്ക് വഴി അപേക്ഷിക്കാം.'), ('V', 'V', 'തുകയുടെ പരിധി പത്ത് കോടി വരെയാണ്.'), ('A', 'wide', 'ഞാൻ ഇതിന്റെ വിവരങ്ങൾ നോക്കാം.')],
 'ഈടില്ലാത്ത ലോണിനായി\nപദ്ധതികൾ പരിശോധിക്കൂ.', topics.CTAS['fundfit'][0], theme='new',
 cap_ml='ഈട് ഇല്ലാതെ ലോൺ കിട്ടുന്നത് എങ്ങനെയെന്ന് അറിയാമോ? കേരളത്തിലെ സംരംഭകർക്കായി പ്രധാനപ്പെട്ട വിവരങ്ങൾ. ഈ വീഡിയോ ആർക്കാണ് അയച്ചു കൊടുക്കേണ്ടത്?',
 cap_en='Can you get a loan without collateral? Important details for Kerala entrepreneurs. Send this to someone who needs a loan.',
 cap_mg='Eedu illathe loan kittunnathu eppadiyenru ariyamo? Keralathile samrambharkkayi pradhanappetta vivarangal. Ee video arkkanu ayachu kodukkendathu?')

