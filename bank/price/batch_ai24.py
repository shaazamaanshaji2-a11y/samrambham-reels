# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd052', 'service_pricing', 'B', 'office', 'നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ? കണക്ക്\nനോക്കാറുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഞാൻ ചെയ്യുന്ന സർവീസിന് വിലയിട്ടത് ശരിയാണോ എന്ന് സംശയമുണ്ട്.'), ('V', 'V', 'നേഹേ, മെറ്റീരിയൽ ചെലവും സ്വന്തം സമയവും വാടകയും കൂട്ടാൻ മറക്കരുത്.'), ('A', 'A', 'അതൊക്കെ നോക്കിയാൽ കസ്റ്റമർ കുറയുമോ?'), ('V', 'wide', 'കോസ്റ്റ് പ്ലസ് രീതിയിൽ ചെലവിനൊപ്പം മാർജിൻ കൂടി ചേർക്കണം.'), ('V', 'V', 'വാല്യൂ ബേസ്ഡ് രീതിയിൽ കസ്റ്റമർക്ക് കിട്ടുന്ന റിസൾട്ട് നോക്കണം.'), ('A', 'wide', 'ഇനി മുതൽ കണക്കുകൾ കൃത്യമായി കൂട്ടി നോക്കാം.')],
 'കൃത്യമായ കണക്കുകൾ\nനഷ്ടം ഒഴിവാക്കും.', topics.CTAS['price'][0], theme='crm',
 cap_ml='സർവീസ് ബിസിനസ്സിൽ വില നിശ്ചയിക്കുമ്പോൾ എല്ലാ ചെലവുകളും കണക്കിൽ പെടുത്തണം. കോസ്റ്റ് പ്ലസ് അല്ലെങ്കിൽ വാല്യൂ ബേസ്ഡ് രീതികൾ ഉപയോഗിക്കാം. നിങ്ങളുടെ ബിസിനസ്സിൽ വില എങ്ങനെയാണ് തീരുമാനിക്കുന്നത്?',
 cap_en='When setting service prices, count every cost including time and bills. Use cost plus or value based pricing methods. How do you decide your pricing?',
 cap_mg='സർവീസ് ബിസിനസ്സിൽ വില നിശ്ചയിക്കുമ്പോൾ എല്ലാ ചെലവുകളും കണക്കിൽ പെടുത്തണം. How do you decide your pricing?')

duo('prd053', 'discount_trap', 'A', 'shop', 'ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ ലാഭം എത്ര\nപോകും?', [('A', 'wide', 'സുരേഷേ, കടയിൽ സെയിൽ കൂട്ടാൻ കുറച്ചു ഡിസ്കൗണ്ട് കൊടുത്തു നോക്കിയാലോ?'), ('V', 'V', 'ബിനൂ, ഡിസ്കൗണ്ട് എപ്പോഴും ഉൽപ്പന്നത്തിന്റെ അടങ്കൽ തുകയ്ക്ക് മുകളിലായിരിക്കണം.'), ('A', 'A', 'വില കുറച്ചാൽ കസ്റ്റമർ കൂടുതൽ വരില്ലേ?'), ('V', 'wide', 'നൽകുന്ന ഇളവ് ഒരിക്കലും നിങ്ങളുടെ ചെലവിലേക്ക് താഴരുത്.'), ('V', 'V', 'ജിഎസ്ടി ഉൾപ്പെടെയുള്ള കണക്കുകൾ കൃത്യമായി നോക്കണം.'), ('A', 'wide', 'ലാഭം ഉറപ്പാക്കാൻ ഇനി ഡിസ്കൗണ്ടുകൾ ശ്രദ്ധയോടെ നൽകാം.')],
 'ഡിസ്കൗണ്ട് നൽകും മുൻപ്\nകണക്കുകൾ പരിശോധിക്കൂ.', topics.CTAS['price'][1], theme='faq',
 cap_ml='വില്പന കൂട്ടാൻ ഇളവുകൾ നൽകുമ്പോൾ അവ നിങ്ങളുടെ യഥാർത്ഥ ചെലവിനെ ബാധിക്കരുത്. ജിഎസ്ടി കണക്കുകളും പരിശോധിക്കുക. ഈ വിവരം പുതിയതായി കട തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='When giving discounts to boost sales, make sure they do not affect your actual cost. Check GST details too. Send this to a friend starting a shop.',
 cap_mg='വില്പന കൂട്ടാൻ ഇളവുകൾ നൽകുമ്പോൾ അവ ചെലവിനെ ബാധിക്കരുത്. Send this to a friend starting a shop.')

duo('prt054', 'price_raise', 'A', 'teashop', '3 കാര്യം: വില കൂട്ടിയാൽ കസ്റ്റമർ\nപോകുമോ?', [('A', 'wide', 'വിഷ്ണൂ, ഉൽപ്പന്നങ്ങളുടെ വില കൂട്ടിയാൽ കസ്റ്റമർമാർ പിൻമാറുമോ?'), ('V', 'V', 'അനൂ, വില കൂട്ടുന്നത് കൃത്യമായ മുൻകൂട്ടി അറിയിപ്പോടെയാകണം.'), ('A', 'A', 'എങ്ങനെയാണ് വില കൂട്ടേണ്ടത്?'), ('V', 'wide', 'വർദ്ധനവിനുള്ള കാരണം കസ്റ്റമർമാരെ ബോധ്യപ്പെടുത്തുക.'), ('V', 'V', 'എംആർപി നിബന്ധനകളും ജിഎസ്ടി നിയമങ്ങളും പാലിക്കണം.'), ('A', 'wide', 'ഇനി മുതൽ കൃത്യമായ അറിയിപ്പോടെ മാത്രം മാറ്റങ്ങൾ വരുത്താം.')],
 'കൃത്യമായ കാരണങ്ങളോടെ\nവിലകളിൽ മാറ്റം വരുത്തുക.', topics.CTAS['price'][0], theme='tip',
 cap_ml='ഉൽപ്പന്നങ്ങളുടെ വില വർദ്ധിപ്പിക്കുമ്പോൾ കസ്റ്റമർമാരെ മുൻകൂട്ടി അറിയിക്കുക. ന്യായമായ കാരണങ്ങൾ വ്യക്തമാക്കുക. എംആർപി നിയമങ്ങൾ പാലിക്കാൻ ശ്രദ്ധിക്കുക.',
 cap_en='When increasing product prices, notify customers in advance. State valid reasons clearly. Ensure compliance with MRP rules.',
 cap_mg='ഉൽപ്പന്നങ്ങളുടെ വില വർദ്ധിപ്പിക്കുമ്പോൾ കസ്റ്റമർമാരെ മുൻകൂട്ടി അറിയിക്കുക. Ensure compliance with MRP rules.')

