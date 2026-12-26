# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd044', 'service_pricing', 'B', 'office', 'നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ?', [('A', 'wide', 'രാഹുലേ, ഞാൻ പുതിയ സർവീസ് തുടങ്ങിയതേയുള്ളൂ, വില എങ്ങനെ ഇടണം എന്നറിയില്ല.'), ('V', 'V', 'നേഹേ, എല്ലാ ചിലവുകളും കൃത്യമായി കൂട്ടിയോ എന്ന് നോക്കൂ.'), ('A', 'A', 'സ്റ്റോക്കും സ്വന്തം സമയവും ഞാൻ നോക്കാറുണ്ട്.'), ('V', 'wide', 'വാടകയും ബില്ലുകളും ഡെലിവറിയും ജിഎസ്ടിയും കൂട്ടണം.'), ('V', 'V', 'കോസ്റ്റും മാർജിനും ചേർത്താണ് തുക നിശ്ചയിക്കേണ്ടത്.'), ('A', 'wide', 'ശരി, ഇനി എല്ലാ ചിലവുകളും കണക്കാക്കി ഇടാം.')],
 'എല്ലാ ചിലവുകളും കൂട്ടുക\nനഷ്ടം ഒഴിവാക്കുക', topics.CTAS['price'][0], theme='crm',
 cap_ml='ബിസിനസ്സിൽ സർവീസ് വില നിശ്ചയിക്കുമ്പോൾ എല്ലാ ചിലവുകളും കൃത്യമായി കൂട്ടണം. ജിഎസ്ടി അടക്കമുള്ള കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.',
 cap_en='When pricing your services, make sure to count all costs including rent, bills, and GST.',
 cap_mg='Bussinessil service vila nishchayikkumbol ella chilavukalum kootanam. GSTyum shradhikkuka.')

duo('prd045', 'discount_trap', 'A', 'shop', 'ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ ലാഭം എത്ര\nപോകും?', [('A', 'wide', 'സുരേഷേ, വിൽപന കൂട്ടാൻ ഡിസ്കൗണ്ട് കൊടുത്താൽ മതിയോ?'), ('V', 'V', 'ബിനൂ, ഡിസ്കൗണ്ട് എപ്പോഴും കോസ്റ്റിന് മുകളിലായിരിക്കണം.'), ('A', 'A', 'ലാഭം കുറഞ്ഞാലും കുഴപ്പമില്ലല്ലോ?'), ('V', 'wide', 'ചിലവുകൾ പോലും കിട്ടാതെ വന്നാൽ നഷ്ടമാകും.'), ('V', 'V', 'മാർജിൻ കണക്കാക്കാതെ ഓഫറുകൾ നൽകരുത്.'), ('A', 'wide', 'മനസ്സിലായി, ഇനി കണക്ക് നോക്കി മാത്രം ഡിസ്കൗണ്ട് നൽകാം.')],
 'ഡിസ്കൗണ്ടിലും വേണം\nകൃത്യമായ കണക്ക്', topics.CTAS['price'][1], theme='faq',
 cap_ml='കടകളിൽ ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ഉൽപ്പന്നത്തിന്റെ കോസ്റ്റ് നഷ്ടപ്പെടാതെ നോക്കണം. ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always ensure discounts stay above your cost. Send this to a friend starting a shop.',
 cap_mg='Kadakalil discount nalkumbol cost nashtappedathe nokkanam. Ee vivaram puthiya business thudangunna suhruthinu ayachu kodukkoo.')

duo('prt046', 'price_raise', 'B', 'teashop', '3 കാര്യം: വില കൂട്ടിയാൽ കസ്റ്റമർ\nപോകുമോ?', [('A', 'wide', 'വിഷ്ണൂ, സാധനങ്ങളുടെ വില കൂട്ടിയാൽ കസ്റ്റമേഴ്സ് കുറയുമോ?'), ('V', 'V', 'അനൂ, ചിലവുകൾ കൂടിയാൽ വില കൂട്ടേണ്ടി വരും.'), ('A', 'A', 'അത് കസ്റ്റമേഴ്സിനോട് എങ്ങനെ പറയും?'), ('V', 'wide', 'കാരണങ്ങൾ കൃത്യമായി മുൻകൂട്ടി അറിയിക്കുക.'), ('V', 'V', 'ഗുണനിലവാരം ഉയർത്തി നൽകുക.'), ('A', 'wide', 'ശരി, ഇനി കൃത്യമായ മുന്നറിയിപ്പോടെ മാറ്റങ്ങൾ വരുത്താം.')],
 'വില കൂട്ടും മുൻപ്\nകാരണങ്ങൾ വ്യക്തമാക്കുക', topics.CTAS['price'][0], theme='tip',
 cap_ml='ബിസിനസ്സിൽ വില കൂട്ടേണ്ടി വരുമ്പോൾ കസ്റ്റമേഴ്സിനെ മുൻകൂട്ടി കാര്യം അറിയിക്കുക. കേരളത്തിലെ സംരംഭകർക്കായി ഈ ടിപ്പ്.',
 cap_en='When raising prices, always give prior notice and reasons to your customers.',
 cap_mg='Businessil vila kootendi varumbol customersine munkootti karyam ariyikkuka. Keralathile samrambharkayi ee tip.')

