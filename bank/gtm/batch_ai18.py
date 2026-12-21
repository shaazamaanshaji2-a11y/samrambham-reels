# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmd046', 'first_customers', 'B', 'office', 'ആദ്യത്തെ പത്ത് കസ്റ്റമർമാരെ എങ്ങനെ\nകിട്ടും?', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ പത്ത് കസ്റ്റമർമാരെ എങ്ങനെ കിട്ടും?'), ('V', 'V', 'നേഹേ, ആളുകൾ എവിടെയാണോ അവിടെ ആദ്യം ചെല്ലണം.'), ('A', 'A', 'അത് എവിടെയാണെന്ന് എങ്ങനെ മനസ്സിലാക്കും?'), ('V', 'wide', 'അവർ സമയം ചിലവഴിക്കുന്ന ഇടങ്ങൾ കണ്ടെത്തുക.'), ('V', 'V', 'ഫൗണ്ടർ നേരിട്ട് വിറ്റു ശീലിച്ച് പുതിയ രീതികൾ പഠിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ ഇത് പരീക്ഷിച്ചു നോക്കാം.')],
 'നേരിട്ട് വിറ്റ് തുടങ്ങൂ\nവളർച്ച നേടാം', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ ആദ്യത്തെ കസ്റ്റമർമാരെ കണ്ടെത്താൻ ചില ലളിതമായ വഴികൾ നോക്കാം.',
 cap_en='Simple ways to find your first business customers and start growing.',
 cap_mg='Business thudangumbol adhyathe customersine kandethanulla vazhikal.')

duo('gmd047', 'd2c_launch', 'A', 'cafe', 'പ്രോഡക്റ്റ് റെഡി, പക്ഷേ സെയിൽ ഇല്ല:\nഎന്താണ് തെറ്റ്?', [('A', 'wide', 'റോഷാ, പ്രോഡക്റ്റ് റെഡി, പക്ഷേ സെയിൽ ഇല്ല: എന്താണ് തെറ്റ്?'), ('V', 'V', 'ആൽവിനേ, ആരാണ് നിങ്ങളുടെ ആദ്യ കസ്റ്റമർ എന്ന് നോക്കണം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് ഉറപ്പിക്കുന്നത്?'), ('V', 'wide', 'ഒരു പ്രത്യേക വിഭാഗത്തെ മാത്രം ലക്ഷ്യമിടുക.'), ('V', 'V', 'ചെലവ് നോക്കി വില നിശ്ചയിച്ച് ചെറിയ അളവിൽ തുടങ്ങുക.'), ('A', 'wide', 'ഞാൻ ഈ പ്ലാൻ ഒന്ന് മാറ്റിയെഴുതാം.')],
 'ചെറിയതായി തുടങ്ങൂ\nവിജയം ഉറപ്പാക്കാം', topics.CTAS['gtm'][0], theme='new',
 cap_ml='പുതിയ പ്രോഡക്റ്റ് വിപണിയിൽ ഇറക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ അറിഞ്ഞിരിക്കുക.',
 cap_en='Things to know when launching a new product in the market.',
 cap_mg='Puthiya product marketil irakkumbol sredhikkenda karyangal.')

duo('gmt048', 'distributor_route', 'B', 'shop', '3 കാര്യം: ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ\nനേരിട്ടോ?', [('A', 'wide', 'സുരേഷേ, 3 കാര്യം: ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ?'), ('V', 'V', 'ബിനൂ, കടകൾ വഴി വിൽക്കുമ്പോൾ മാർജിൻ കണക്കാക്കണം.'), ('A', 'A', 'അത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'കടകളുടെയും ഡിസ്ട്രിബ്യൂട്ടറുടെയും ലാഭം കൂടി കൂട്ടണം.'), ('V', 'V', 'ഷെൽഫ് വിലയിൽ നിന്ന് പിന്നോട്ട് കണക്കാക്കുക.'), ('A', 'wide', 'ഈ വിവരം എന്റെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കാം.')],
 'ഡിസ്ട്രിബ്യൂട്ടർ വഴിയാണോ\nഈ കൂട്ടുകാരന് അയക്കൂ', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='സാധനങ്ങൾ വിൽക്കാൻ ഏത് വഴിയാണ് നല്ലതെന്ന് അറിയാൻ ഇത് ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this to a friend who needs to know the best way to sell products.',
 cap_mg='Sadhanam vilkan ethu vazhiya nallath ennariyand ithu oru koottukaranu ayachu kodukku.')

