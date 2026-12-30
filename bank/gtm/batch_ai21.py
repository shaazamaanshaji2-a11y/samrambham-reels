# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmd053', 'first_customers', 'A', 'office', 'ആദ്യത്തെ പത്ത് കസ്റ്റമർമാരെ എങ്ങനെ\nകിട്ടും?', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ പത്ത് കസ്റ്റമർമാരെ എങ്ങനെ കിട്ടും?'), ('V', 'V', 'നേഹേ, ഒരേ ഒരു നഗരത്തിലോ നിഷിലോ മാത്രം ശ്രദ്ധിക്കുക.'), ('A', 'A', 'അത് എങ്ങനെ സഹായിക്കും?'), ('V', 'wide', 'അവർ എവിടെ സമയം ചിലവഴിക്കുന്നു എന്ന് മനസ്സിലാക്കാം.'), ('V', 'V', 'ഫൗണ്ടർ നേരിട്ട് വിറ്റ് കസ്റ്റമർ എതിർപ്പുകൾ പഠിക്കണം.'), ('A', 'wide', 'ശരി, ഞാൻ അത് ഇന്ന് തന്നെ നോക്കാം.')],
 'ആദ്യ സെയിൽസ്\nഫൗണ്ടർ തന്നെ ചെയ്യുക', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ ആദ്യത്തെ കസ്റ്റമർമാരെ കണ്ടെത്താൻ ജിടിഎം പ്ലാൻ സഹായിക്കും. ഇത് നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Find your first customers with a proper Go-To-Market plan. Send this to a friend who is starting a business.',
 cap_mg='Business thudangumbol adhyathe customersne kandethan GTM plan sahayamakum. Ith nte koottukaran ayachu kodukku.')

duo('gmd054', 'local_shop_gtm', 'B', 'shop', 'പുതിയ കടയ്ക്ക് ആദ്യ കസ്റ്റമർമാർ\nഎങ്ങനെ?', [('A', 'wide', 'സുരേഷേ, പുതിയ കടയ്ക്ക് ആദ്യ കസ്റ്റമർമാർ എങ്ങനെ?'), ('V', 'V', 'ബിനൂ, ഒരു പ്രധാന ചാനൽ വഴി മാത്രം ആദ്യം ടെസ്റ്റ് ചെയ്യുക.'), ('A', 'A', 'ഏത് ചാനൽ ആണ് നല്ലത്?'), ('V', 'wide', 'വാട്സാപ്പ്, ഇൻസ്റ്റഗ്രാം അല്ലെങ്കിൽ നേരിട്ടുള്ള കോളുകൾ.'), ('V', 'V', 'കടകളിൽ കൊടുക്കുമ്പോൾ അവരുടെ മാർജിൻ കൂടി നോക്കണം.'), ('A', 'wide', 'ഞാൻ മാർജിൻ കണക്കാക്കി വില നിശ്ചയിക്കാം.')],
 'ഷെൽഫ് വില\nമുൻകൂട്ടി കണക്കാക്കുക', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='പുതിയ കടകളിലേക്ക് സാധനങ്ങൾ നൽകാൻ ജിടിഎം പ്ലാൻ അത്യന്താപേക്ഷിതമാണ്. ഇത് കട നടത്തുന്ന സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Learn how to launch a local shop with a GTM plan. Send this to your friend starting a shop.',
 cap_mg='Puthiya kadakalilekku sadhanam nalkan GTM plan athyandapekshithamanu. Ith kada nadathuna suhruthin ayakku.')

duo('gmt055', 'distributor_route', 'A', 'teashop', '3 കാര്യം: ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ\nനേരിട്ടോ?', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ?'), ('V', 'V', 'അനൂ, ആദ്യം ഒരു നിഷ് കസ്റ്റമറെ തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'പ്രോഡക്റ്റിന്റെ വില കസ്റ്റമർ വാല്യൂ നോക്കി ഇടുക.'), ('V', 'V', 'ലഭിക്കുന്ന ലാഭം വെച്ച് ചാനലുകൾ പരിശോധിക്കുക.'), ('A', 'wide', 'ഇത് പ്രൊജക്റ്റ് റിപ്പോർട്ടിനും വേണം അല്ലേ?')],
 'ചെലവ് നോക്കി\nചാനലുകൾ മാറ്റുക', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='ഡിസ്ട്രിബ്യൂട്ടർ വഴി വിൽക്കണോ നേരിട്ട് വിൽക്കണോ എന്ന് ജിടിഎം പ്ലാൻ നോക്കി തീരുമാനിക്കുക. ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Decide the best route to market for your products. Send this to a business friend in Kerala.',
 cap_mg='Distributor vazhi vilkano nerittu vilkano ennu GTM plan nokki thirumanikku. Business cheyyuna suhruthin ayakku.')

