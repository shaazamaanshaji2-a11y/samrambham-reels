# dpr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd013', 'mudra_dpr', 'B', 'teashop', 'പ്രോജക്ട് റിപ്പോർട്ട് ബാങ്ക്\nതള്ളാൻ കാരണം എന്താകും?', [('A', 'wide', 'വിഷ്ണൂ, ഞാൻ കൊടുത്ത പ്രോജക്ട് റിപ്പോർട്ടിൽ ബാങ്ക് ചില സംശയങ്ങൾ പറഞ്ഞു.'), ('V', 'V', 'അനൂ, യാഥാർത്ഥ്യമില്ലാത്ത വിൽപ്പന കണക്കുകൾ കാണിച്ചാൽ ബാങ്കുകൾ ചോദ്യം ചെയ്യും.'), ('A', 'A', 'കണക്കുകൾ കൂട്ടിക്കാണിച്ചാൽ ലോൺ വേഗത്തിൽ കിട്ടില്ലേ?'), ('V', 'wide', 'ഇല്ല, പ്രൊജക്ഷനുകളും ചെലവുകളും തമ്മിൽ പൊരുത്തക്കേടുണ്ടെങ്കിൽ അപേക്ഷ നിരസിക്കപ്പെടാം.'), ('V', 'V', 'ബാങ്കിന്റെയോ സ്കീമിന്റെയോ ഫോർമാറ്റ് അനുസരിച്ച് റിപ്പോർട്ട് നൽകുന്നതാണ് സുരക്ഷിതം.'), ('A', 'wide', 'ശരിയാണ്, ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരോട് ഇത് പറയാം.')],
 'പുതിയ സംരംഭം തുടങ്ങുന്ന\nകൂട്ടുകാർക്ക് ഇത് അയച്ചു\nകൊടുക്കൂ', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='കേരളത്തിൽ ബിസിനസ് ലോൺ അപേക്ഷ നിരസിക്കപ്പെടാനുള്ള പ്രധാന കാരണം ഡിപിആറിലെ പൊരുത്തക്കേടുകളാണ്. പുതിയ സംരംഭം തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Common reasons why Detailed Project Reports get rejected by banks in Kerala. Send this to a friend starting a new business.',
 cap_mg='Kerala-yil business loan DPR reject aavaanulla kaaranangal. Puthiya samrambham thudangunna koottukaarkanu ithu share cheyyoo.')

