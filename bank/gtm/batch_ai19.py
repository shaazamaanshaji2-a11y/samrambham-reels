# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmd049', 'd2c_launch', 'B', 'office', 'പ്രോഡക്റ്റ് റെഡി, പക്ഷേ സെയിൽ ഇല്ല:\nഎന്താണ് തെറ്റ്?', [('A', 'wide', 'രാഹുലേ, പ്രോഡക്റ്റ് റെഡി, പക്ഷേ സെയിൽ ഇല്ല എന്താണ് തെറ്റ്?'), ('V', 'V', 'നേഹേ, ആർക്കാണ് വിൽക്കുന്നത് എന്ന് വ്യക്തത ഇല്ലാത്തതാണ് പ്രശ്നം.'), ('A', 'A', 'ഞാൻ എല്ലാവർക്കും വേണ്ടിയാണ് ഇത് ഉണ്ടാക്കിയത്.'), ('V', 'wide', 'എല്ലാവർക്കും എന്ന് പറഞ്ഞാൽ ആർക്കും അല്ലാത്തതുപോലെയാകും.'), ('V', 'V', 'ഒരു പ്രത്യേക വിഭാഗം ആളുകളെ മാത്രം ലക്ഷ്യമിടുക.'), ('A', 'wide', 'ശരി, ഇനി മുതൽ ആ രീതി മാറ്റിപ്പിടിക്കാം.')],
 'ആളുകളെ മനസ്സിലാക്കുക\nസെയിൽസ് കൂട്ടുക', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='കേരളത്തിൽ ബിസിനസ് നടത്തുന്നവർ സെയിൽസ് കൂട്ടാൻ കസ്റ്റമർമാരെ കൃത്യമായി തിരഞ്ഞെടുക്കണം.',
 cap_en='Improve sales in Kerala business by targeting the right customers.',
 cap_mg='Kerala business nadathunnavar sales koottan customersine thiranj edukkanam.')

duo('gmt050', 'distributor_route', 'A', 'shop', '3 കാര്യം: ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ\nനേരിട്ടോ?', [('A', 'wide', 'സുരേഷേ, സാധനങ്ങൾ വിൽക്കാൻ ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ നല്ലത്?'), ('V', 'V', 'ബിനൂ, ഇത് നിങ്ങളുടെ പ്രോഡക്റ്റിന്റെ സ്വഭാവത്തെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'ഏതാണ് പെട്ടെന്ന് വിജയിക്കുക?'), ('V', 'wide', 'തുടക്കത്തിൽ ഫൗണ്ടർ നേരിട്ട് വിറ്റ് കസ്റ്റമർ അഭിപ്രായങ്ങൾ അറിയുക.'), ('V', 'V', 'പിന്നീട് കൂടുതൽ സ്ഥലങ്ങളിലേക്ക് ഡിസ്ട്രിബ്യൂട്ടർ വഴി നൽകാം.'), ('A', 'wide', 'ഈ വിവരം എന്റെ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'ഡിസ്ട്രിബ്യൂട്ടർ വഴി\nവളർച്ച നേടാം', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='കേരളത്തിലെ കടകൾക്കായി ജിടിഎം പ്ലാൻ തയ്യാറാക്കുമ്പോൾ ഈ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this to a friend starting a shop in Kerala to plan their distribution.',
 cap_mg='Kerala kadakkai GTM plan thayarakumbol ee koottukaranithu ayachu kodukku.')

