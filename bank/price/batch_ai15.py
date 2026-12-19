# price: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd027', 'price_raise', 'B', 'shop', 'ഉൽപ്പന്നത്തിന് തുക കൂട്ടിയാൽ കസ്റ്റമർ\nപോകുമോ?', [('A', 'wide', 'സുരേഷേ, കടയിലെ ഉൽപ്പന്നങ്ങളുടെ തുക കൂട്ടിയാൽ കസ്റ്റമർ മാറുമോ?'), ('V', 'V', 'ബിനൂ, മുൻകൂട്ടി അറിയിപ്പ് നൽകിയാൽ കുഴപ്പമില്ല.'), ('A', 'A', 'കാരണം പറയാതെ കൂട്ടിയാൽ പ്രശ്നമാകില്ലേ?'), ('V', 'wide', 'അതെ, റോ മെറ്റീരിയൽ ചിലവ് കൂടിയത് വ്യക്തമാക്കണം.'), ('V', 'V', 'മാറ്റങ്ങൾ തുറന്ന് പറഞ്ഞാൽ വിശ്വാസം നിലനിൽക്കും.'), ('A', 'wide', 'ഇനി മാറ്റം കസ്റ്റമറെ അറിയിച്ച് ചെയ്യാം.')],
 'ബിസിനസ് നടത്തുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['price'][0], theme='crm',
 cap_ml='കേരളത്തിൽ ബിസിനസ് ചെയ്യുമ്പോൾ ഉപഭോക്താക്കളെ തുകയിലെ മാറ്റം അറിയിക്കണം. ഈ വിവരം പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു നൽകൂ.',
 cap_en='Raising your product prices without losing customers needs clear communication. Send this to a friend starting a shop in Kerala.',
 cap_mg='Kadayile urppannathinte thuka koottumbol customers pokathirikkaan ithu vazhi nokkoo. Ithu puthiya kada thudangunna suhruthinu ayachu nalkoo.')

duo('prt028', 'discount_trap', 'B', 'teashop', '3 കാര്യം: ഡിസ്കൗണ്ട് നൽകുമ്പോൾ\nശ്രദ്ധിക്കാൻ', [('A', 'wide', 'വിഷ്ണൂ, ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ലാഭം മൊത്തം പോകുമോ?'), ('V', 'V', 'അനൂ, അടക്കം മൂന്ന് കാര്യങ്ങൾ ഓർക്കണം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'ആദ്യം ആകെ നിർമ്മാണ ചിലവ് കണ്ടെത്തണം.'), ('V', 'V', 'തുക ഒരിക്കലും ചിലവിനേക്കാൾ താഴെ ആകരുത്.'), ('A', 'wide', 'ഇനി കണക്ക് നോക്കി ഡിസ്കൗണ്ട് തീരുമാനിക്കാം.')],
 'ചിലവിന് താഴെ\nഡിസ്കൗണ്ട് അരുത്', topics.CTAS['price'][0], theme='tip',
 cap_ml='കച്ചവടത്തിൽ ഡിസ്കൗണ്ട് നൽകും മുൻപ് നിർമ്മാണ ചിലവും ജിഎസ്ടി ഘടനയും ശ്രദ്ധിക്കണം. നിങ്ങളുടെ ബിസിനസിൽ ഇത് കൃത്യമാണോ?',
 cap_en='Three key things to keep in mind before offering discounts in your business. Are your discounts hurting your profit margin?',
 cap_mg='Businessil discount nalkumbol laabham nashtapedaathirikkaan 3 kaaryangal ariyo? Ningalude discount sariyano?')

