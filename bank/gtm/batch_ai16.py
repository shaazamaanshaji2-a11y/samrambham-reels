# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmd041', 'first_customers', 'B', 'teashop', 'ആദ്യത്തെ പത്ത് കസ്റ്റമർമാരെ എങ്ങനെ\nകിട്ടും?', [('A', 'wide', 'വിഷ്ണൂ, ആദ്യത്തെ പത്ത് കസ്റ്റമർമാരെ എങ്ങനെ കിട്ടും?'), ('V', 'V', 'അനൂ, ആളുകൾ ഒത്തുകൂടുന്ന ഒരിടം കണ്ടെത്തി തുടങ്ങുക.'), ('A', 'A', 'എല്ലാ സ്ഥലത്തും പരസ്യങ്ങൾ കൊടുക്കണ്ടേ?'), ('V', 'wide', 'ആദ്യം ഒരു നിഷ് വിഭാഗത്തിൽ മാത്രം ശ്രദ്ധിക്കുക.'), ('V', 'V', 'അവർ എവിടെ സമയം ചെലവിടുന്നു എന്ന് നോക്കുക.'), ('A', 'wide', 'ഞാൻ ഉടനെ ഈ വഴി നോക്കാം.')],
 'ആദ്യം ഒരു കൂട്ടരെ മാത്രം\nകണ്ടെത്തി വിൽക്കുക', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ ആദ്യത്തെ കസ്റ്റമർമാരെ കണ്ടെത്താൻ ജിടിഎം പ്ലാൻ സഹായിക്കും. കേരളത്തിലെ സംരംഭകർ ഇത് അറിയേണ്ടതുണ്ട്. ആദ്യ സെയിൽസ് എങ്ങനെ ഉണ്ടാക്കും?',
 cap_en='How to get your first customers in Kerala business. Go to market plan tips for startup owners.',
 cap_mg='Kerala business owner karkkayi first customersine kittan enthu cheyyanam? GTM plan tips.')

duo('gmd042', 'd2c_launch', 'A', 'office', 'പ്രോഡക്റ്റ് റെഡി, പക്ഷേ സെയിൽ ഇല്ല:\nഎന്താണ് തെറ്റ്?', [('A', 'wide', 'രാഹുലേ, പ്രോഡക്റ്റ് റെഡി, പക്ഷേ സെയിൽ ഇല്ല: എന്താണ് തെറ്റ്?'), ('V', 'V', 'നേഹേ, ആളുകൾ എവിടെയാണെന്ന് നോക്കാതെ ഇറക്കിയതാകാം.'), ('A', 'A', 'ഞാൻ നല്ല പ്രോഡക്റ്റ് അല്ലേ ഉണ്ടാക്കിയത്?'), ('V', 'wide', 'പ്രശ്നം പ്രോഡക്റ്റിൽ അല്ല, കസ്റ്റമറിലാണ്.'), ('V', 'V', 'അവർ എവിടെ വാങ്ങുന്നു എന്ന് കണ്ടെത്തണം.'), ('A', 'wide', 'ഞാൻ ആ കാര്യം ശ്രദ്ധിക്കാം.')],
 'കസ്റ്റമർ എവിടെയുണ്ടെന്ന് നോക്കി\nവിൽപന തുടങ്ങുക', topics.CTAS['gtm'][1], theme='new',
 cap_ml='പ്രോഡക്റ്റ് റെഡിയായിട്ടും സെയിൽസ് നടക്കാത്തത് എന്തുകൊണ്ട്? കേരളത്തിൽ ബിസിനസ് നടത്തുന്നവർ ഈ കാര്യം ശ്രദ്ധിക്കൂ. പുതിയ ഉൽപ്പന്നങ്ങൾ വിപണിയിൽ എത്തിക്കാൻ എന്ത് ചെയ്യണം?',
 cap_en='Product ready but no sales in Kerala business? Go to market strategy tips for new founders.',
 cap_mg='Product ready anenkilum sales illatha presnam enthu? Kerala business tips for founders.')

duo('gmt043', 'distributor_route', 'A', 'shop', '3 കാര്യം: ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ\nനേരിട്ടോ?', [('A', 'wide', 'സുരേഷേ, 3 കാര്യം: ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ?'), ('V', 'V', 'ബിനൂ, കടകൾ വഴിയാണെങ്കിൽ മാർജിൻ കണക്കാക്കണം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'ഷെൽഫ് വിലയിൽ നിന്ന് കുറച്ചു കൊടുക്കേണ്ടി വരും.'), ('V', 'V', 'ആദ്യം ചെറിയ രീതിയിൽ വിപണിയിൽ ഇറക്കുക.'), ('A', 'wide', 'ഞാൻ ഈ കണക്കുകൾ നോക്കാം.')],
 'കടകൾ വഴി വിൽക്കുമ്പോൾ\nമാർജിൻ മുൻകൂട്ടി കാണുക', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ സാധനങ്ങൾ വിൽക്കേണ്ടത്? കേരളത്തിലെ കടകളിൽ ഉൽപ്പന്നങ്ങൾ നൽകാൻ ഈ വഴി നോക്കൂ. ഫസ്റ്റ് സെയിൽ എങ്ങനെ കൂട്ടാം?',
 cap_en='Should you sell through distributors or direct in Kerala business? Share this with a friend starting a shop.',
 cap_mg='Distributor vazhiyo neritto sales cheyyendathu? Share this reel with your friend starting a shop.')

