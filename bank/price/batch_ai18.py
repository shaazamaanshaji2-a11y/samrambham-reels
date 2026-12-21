# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd035', 'new_product_price', 'B', 'shop', 'മാർജിനും മാർക്കപ്പും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'സുരേഷേ, മാർജിനും മാർക്കപ്പും തമ്മിൽ എന്ത് വ്യത്യാസം?'), ('V', 'V', 'ബിനൂ, രണ്ടും ലാഭം കാണാനാണ്, പക്ഷേ കണക്ക് വ്യത്യാസമാണ്.'), ('A', 'A', 'അതായത് എങ്ങനെയെന്ന് പറയാമോ?'), ('V', 'wide', 'മാർജിൻ വിൽപ്പന വില വെച്ചും, മാർക്കപ്പ് ചിലവ് വെച്ചുമാണ് കണക്കാക്കുന്നത്.'), ('V', 'V', 'അമ്പത് ശതമാനം മാർക്കപ്പ് എന്നാൽ മുപ്പത്തിമൂന്ന് ശതമാനം മാർജിൻ വരും.'), ('A', 'wide', 'ഇനി മുതൽ കൃത്യമായി കണക്ക് നോക്കാം.')],
 'വ്യത്യാസം അറിയുക\nലാഭം ഉറപ്പാക്കുക', topics.CTAS['price'][0], theme='faq',
 cap_ml='ബിസിനസ്സിൽ മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം അറിയേണ്ടത് വളരെ അത്യാവശ്യമാണ്. കൃത്യമായ കണക്കുകൾ ഇല്ലെങ്കിൽ ലാഭം കിട്ടാതെ വരാം. ഇത് നിങ്ങളുടെ ബിസിനസ്സ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Understand the difference between margin and markup for your business. Share this with your entrepreneur friend.',
 cap_mg='Bussinessil marginum markupum thammilulla vyathyasam ariyanathu valare athyavasyamanu. Share this with your business friend.')

duo('prd036', 'discount_trap', 'B', 'teashop', 'ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ ലാഭം എത്ര\nപോകും?', [('A', 'wide', 'വിഷ്ണൂ, ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ ലാഭം എത്ര പോകും?'), ('V', 'V', 'അനൂ, കൊടുക്കുന്ന ഡിസ്കൗണ്ട് ഒരിക്കലും നിങ്ങളുടെ ചിലവിനെക്കാൾ താഴെ പോകരുത്.'), ('A', 'A', 'പക്ഷേ കസ്റ്റമേഴ്സ് കൂടുതൽ ഓഫർ ചോദിക്കാറുണ്ട്.'), ('V', 'wide', 'ചിലവ്, പാക്കിംഗ്, ജിഎസ്ടി എല്ലാം കഴിഞ്ഞ് മാത്രമേ കിഴിവ് നൽകാവൂ.'), ('V', 'V', 'അല്ലെങ്കിൽ വിൽക്കുന്തോറും നഷ്ടമായിരിക്കും ഫലം.'), ('A', 'wide', 'ഇനി മുതൽ കൃത്യമായ കണക്ക് നോക്കി മാത്രം ഡിസ്കൗണ്ട് നൽകാം.')],
 'കിഴിവുകൾ നൽകുമ്പോൾ\nകണക്കുകൾ നോക്കുക', topics.CTAS['price'][1], theme='crm',
 cap_ml='ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ബിസിനസ്സിൽ ഉണ്ടാകുന്ന നഷ്ടങ്ങളെ കുറിച്ച് അറിയാം. എല്ലാ ചിലവുകളും കണക്കാക്കി മാത്രം കിഴിവുകൾ നൽകുക. ഇത് കട നടത്തുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know how discounts affect your business profits. Always check costs before offering price cuts. Share this with your business friend.',
 cap_mg='Discount nalkumbol businessil undakunna nashtangal kurichu ariyam. Share this with your shop owner friend.')

duo('prt037', 'price_raise', 'B', 'office', '3 കാര്യം: വില കൂട്ടിയാൽ കസ്റ്റമർ\nപോകുമോ?', [('A', 'wide', 'രാഹുലേ, വില കൂട്ടിയാൽ കസ്റ്റമർ പോകുമോ എന്ന് പേടിയുണ്ട്.'), ('V', 'V', 'നേഹേ, മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ വലിയ പ്രശ്നമില്ലാതെ വില കൂട്ടാം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'ഒന്ന്, മുൻകൂട്ടി നോട്ടീസ് നൽകുക. രണ്ട്, കാരണം വ്യക്തമാക്കുക. മൂന്ന്, നിലവാരം കൂട്ടുക.'), ('V', 'V', 'ചിലവ് കൂടുമ്പോൾ ന്യായമായ വർദ്ധനവ് വരുത്തുന്നത് സ്വാഭാവികമാണ്.'), ('A', 'wide', 'ഇതുപോലെ കൃത്യമായി കാര്യങ്ങൾ പ്ലാൻ ചെയ്യാം.')],
 'വില കൂട്ടാം\nകാരണങ്ങൾ വ്യക്തമാക്കാം', topics.CTAS['price'][0], theme='tip',
 cap_ml='ബിസിനസ്സിൽ ഉൽപ്പന്നങ്ങളുടെ വില വർദ്ധിപ്പിക്കുമ്പോൾ കസ്റ്റമേഴ്സിനെ നഷ്ടപ്പെടാതെ എങ്ങനെ നോക്കാം എന്ന് നോക്കാം. ഈ വിവരങ്ങൾ നിങ്ങളുടെ ബിസിനസ്സ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how to raise prices without losing customers. Share this useful business tip with your friend.',
 cap_mg='Businessil vilakkuttumbol customersine nashtappadathe engane nokkam. Share this with your business friend.')

