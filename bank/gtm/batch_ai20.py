# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmd051', 'local_shop_gtm', 'A', 'shop', 'പുതിയ കടയ്ക്ക് ആദ്യ കസ്റ്റമർമാർ\nഎങ്ങനെ?', [('A', 'wide', 'സുരേഷേ, പുതിയ കടയ്ക്ക് ആദ്യ കസ്റ്റമർമാർ എങ്ങനെ?\nഞാൻ ലോക്കൽ ആയി കട തുടങ്ങി.'), ('V', 'V', 'ബിനൂ, ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ വഴി\nആളുകൾക്ക് ലോക്കൽ സെർച്ച് കാണിച്ചു കൊടുക്കാം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ആളുകൾ എവിടെ സമയം ചിലവഴിക്കുന്നുവോ\nഅവിടെ നിങ്ങളുടെ കടയുടെ വിവരം എത്തിക്കണം.'), ('V', 'V', 'റഫറലുകൾ വഴിയും നേരിട്ടുള്ള കോളുകൾ വഴിയും\nആദ്യത്തെ കസ്റ്റമർമാരെ അകത്തേക്ക് കൂട്ടാം.'), ('A', 'wide', 'ഞാൻ ഗൂഗിൾ പ്രൊഫൈൽ ഉടൻ ശരിയാക്കാം.')],
 'ലോക്കൽ സെർച്ച് കൂട്ടുക\nആദ്യ കസ്റ്റമർമാരെ കണ്ടെത്തുക', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='കേരളത്തിൽ പുതിയ കട തുടങ്ങുമ്പോൾ കസ്റ്റമർമാരെ കിട്ടാൻ ജിടിഎം പ്ലാൻ എങ്ങനെ സഹായിക്കും എന്ന് അറിയാമോ?',
 cap_en='How to get first customers for a new local shop in Kerala. Simple GTM and business growth tips.',
 cap_mg='Kerala-yil puthiya kada thudangumbol customersine kittan GTM plan engane sahayikkum. Ithu aniyanthinu ayachukodukku.')

duo('gmt052', 'distributor_route', 'B', 'office', '3 കാര്യം: ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ\nനേരിട്ടോ?', [('A', 'wide', 'രാഹുലേ, ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ സാധനങ്ങൾ\nവിൽക്കേണ്ടത് എന്ന് കൺഫ്യൂഷൻ ഉണ്ട്.'), ('V', 'V', 'നേഹേ, 3 കാര്യം ശ്രദ്ധിക്കുക.\nഒന്ന്, നിങ്ങളുടെ മാർജിൻ നോക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, ഡിസ്ട്രിബ്യൂട്ടർക്കും കടകൾക്കും\nഅവരുടെ സ്വന്തം മാർജിൻ നൽകേണ്ടതുണ്ട്.'), ('V', 'V', 'മൂന്ന്, ഷെൽഫ് വില കണക്കാക്കി\nഅതിൽ നിന്നും പിന്നോട്ട് പോയി വില നിശ്ചയിക്കണം.'), ('A', 'wide', 'ഇത് ഞാൻ നോട്ട് ചെയ്തു വെക്കാം.')],
 'മാർജിൻ നോക്കി വിൽക്കൂ\nവില കണക്കാക്കി തുടങ്ങൂ', topics.CTAS['gtm'][1], theme='tip',
 cap_ml='കേരളത്തിൽ ബിസിനസ് ചെയ്യുമ്പോൾ ഡിസ്ട്രിബ്യൂട്ടർ വഴി സാധനം വിൽക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Distributor route vs direct sales for Kerala businesses. Important GTM margins and pricing tips.',
 cap_mg='Kerala business-il distributor vazhi sadhanam vilkkumbol sredhikkenda karyangal. Ithu start cheyyunna koottukarkku ayachukodukku.')

