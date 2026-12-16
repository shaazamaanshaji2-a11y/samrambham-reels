# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd011', 'service_pricing', 'B', 'shop', 'നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ?', [('A', 'wide', 'സുരേഷേ, നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ എന്ന് നോക്കാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ബിനൂ, എല്ലാ ചെലവുകളും കണക്കിൽ കൂട്ടണം.'), ('A', 'A', 'എന്തൊക്കെ ചെലവുകൾ വരും?'), ('V', 'wide', 'സാധനങ്ങൾ, സ്വന്തം സമയം, വാടക, ബില്ലുകൾ.'), ('V', 'V', 'പാക്കിംഗ്, ഡെലിവറി, ജിഎസ്ടി എന്നിവയും കൂട്ടണം.'), ('A', 'wide', 'ഇവയെല്ലാം നോക്കിയാൽ നഷ്ടം ഒഴിവാക്കാം.')],
 'എല്ലാ ചെലവും കൂട്ടുക\nലാഭം ഉറപ്പാക്കുക', topics.CTAS['price'][0], theme='faq',
 cap_ml='ബിസിനസ്സിൽ വില നിശ്ചയിക്കുമ്പോൾ എല്ലാ ചെലവുകളും കണക്കാക്കണം. നിങ്ങളുടെ കടയിലെ വില നഷ്ടത്തിലാണോ എന്ന് പരിശോധിക്കൂ.',
 cap_en='When setting prices in business, calculate all expenses. Check if your current pricing is causing a loss.',
 cap_mg='Bissinessil vila nischayikumbol ella chelavukalum kanakkanam. Ningalude kadayile vila nashtathilanonnu parishodhiku.')

duo('prt013', 'discount_trap', 'B', 'teashop', '3 കാര്യം: ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'വിഷ്ണൂ, ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ ലാഭം എത്ര പോകും?'), ('V', 'V', 'അനൂ, ഡിസ്കൗണ്ട് ഒരിക്കലും അടങ്കൽ ചെലവിലും താഴെ പോകരുത്.'), ('A', 'A', 'അത് എങ്ങനെ നോക്കും?'), ('V', 'wide', 'ഓരോ ഉൽപ്പന്നത്തിന്റെയും യഥാർത്ഥ ചെലവ് അറിയണം.'), ('V', 'V', 'വിൽപന നടത്തുമ്പോൾ ചെലവ് കഴിഞ്ഞുള്ള തുക ഉറപ്പാക്കണം.'), ('A', 'wide', 'ഇനി മുതൽ ഇത് ശ്രദ്ധിക്കാം.')],
 'ചെലവുകൾ പരിശോധിക്കുക\nഡിസ്കൗണ്ട് സൂക്ഷിച്ചു നൽകുക', topics.CTAS['price'][0], theme='tip',
 cap_ml='ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ബിസിനസിന് നഷ്ടം വരാതെ നോക്കണം. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തുക്കൾക്കായി ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ensure discounts do not cause a loss to the business. Send this to friends starting new shops.',
 cap_mg='Discount nalkumbol businessinu nashtam varathe nokkanam. Puthiya kada thudangunna suhruthukalkkayi ithu ayachu kodukku.')

