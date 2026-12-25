# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd038', 'new_product_price', 'B', 'shop', 'നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ?\nകണക്ക് നോക്കാറുണ്ടോ?', [('A', 'wide', 'സുരേഷേ, പുതിയ ഉൽപ്പന്നം ഇറക്കുമ്പോൾ വില എങ്ങനെ നിശ്ചയിക്കണം?'), ('V', 'V', 'ബിനൂ, എല്ലാ ചിലവുകളും കൂട്ടിയ ശേഷം വേണം വില ഇടാൻ.'), ('A', 'A', 'എന്തൊക്കെയാണ് പ്രധാനമായും കണക്കിൽ കൂട്ടേണ്ടത്?'), ('V', 'wide', 'സ്റ്റോക്ക്, സ്വന്തം സമയം, വാടക, കറന്റ് ബില്ല് എന്നിവ വേണം.'), ('V', 'V', 'കൂടാതെ പാക്കിങ്, ഡെലിവറി, ജിഎസ്ടി എന്നിവയും കൂട്ടണം.'), ('A', 'wide', 'ഇവയെല്ലാം നോക്കിയാൽ നഷ്ടം ഒഴിവാക്കാം അല്ലേ.')],
 'എല്ലാ ചിലവുകളും കണക്കാക്കുക\nനഷ്ടം ഒഴിവാക്കുക', topics.CTAS['price'][0], theme='faq',
 cap_ml='കേരളത്തിൽ പുതിയ ഉൽപ്പന്നത്തിന് വില ഇടുമ്പോൾ എല്ലാ ചിലവുകളും കണക്കാക്കണം. സ്റ്റോക്ക് മുതൽ ജിഎസ്ടി വരെ എങ്ങനെ നോക്കDണം?',
 cap_en='How to price new products in Kerala businesses. Did you calculate all costs including GST and delivery?',
 cap_mg='Kerala businessil puthiya utpannathinu vila idumbozhum ellaa chilavukalum kanakkanam. Ningal ithu sradhikkunundo?')

duo('prd039', 'service_pricing', 'A', 'office', 'മാർജിനും മാർക്കപ്പും തമ്മിൽ\nഎന്ത് വ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, മാർജിനും മാർക്കപ്പും ഒന്നുതന്നെയാണോ ബിസിനസ്സിൽ?'), ('V', 'V', 'നേഹേ, അല്ല, രണ്ടും തമ്മിൽ വലിയ വ്യത്യാസമുണ്ട്.'), ('A', 'A', 'എന്താണ് ആ വ്യത്യാസം എന്ന് വിശദീകരിക്കാമോ?'), ('V', 'wide', 'മാർജിൻ എന്നത് വിറ്റ വിലയുടെ ലാഭമാണ്.'), ('V', 'V', 'മാർക്കപ്പ് എന്നത് മുടക്ക് മുതലിന്റെ മേലുള്ള ലാഭമാണ്.'), ('A', 'wide', 'ഇത് മനസ്സിലാക്കിയത് കണക്ക് കൂട്ടാൻ സഹായിക്കും.')],
 'മാർജിനും മാർക്കപ്പും\nതിരിച്ചറിയുക കൃത്യമായി', topics.CTAS['price'][1], theme='crm',
 cap_ml='കേരളത്തിലെ സംരംഭകർ അറിയാൻ മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം. ബിസിനസ് കണക്കുകൾ കൃത്യമാക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='Difference between margin and markup for Kerala business owners. Understand the right calculation.',
 cap_mg='Kerala business owners ariyandi marginum markupum thammulla vyathyasam. Ningal ithuriyamo?')

duo('prt040', 'discount_trap', 'B', 'teashop', '3 കാര്യം:\nഡിസ്കൗണ്ട് നൽകുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, കടയിൽ ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'അനൂ, ഡിസ്കൗണ്ട് എപ്പോഴും മുടക്ക് മുതലിന് മുകളിൽ ആയിരിക്കണം.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് ഗുണം കിട്ടുക?'), ('V', 'wide', 'നഷ്ടം വരാതെ നോക്കാൻ ഇത് സഹായിക്കും.'), ('V', 'V', 'കസ്റ്റമേഴ്സിനെ കൂട്ടാൻ ഇത് ഉപകരിക്കും.'), ('A', 'wide', 'ഇനി മുതൽ കണക്ക് നോക്കി മാത്രം ഡിസ്കൗണ്ട് നൽകാം.')],
 'ഡിസ്കൗണ്ട് നൽകുമ്പോൾ\nകണക്ക് നോക്കുക', topics.CTAS['price'][0], theme='tip',
 cap_ml='കേരളത്തിലെ കടകളിൽ ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to check when offering discounts in your shop. Send this to a friend starting a business.',
 cap_mg='Kerala shopil discount nalkumbozhum sradhikkanulla karyangal. Puthiya business thudangunna koottukaranu ithu ayachu kodukku.')

