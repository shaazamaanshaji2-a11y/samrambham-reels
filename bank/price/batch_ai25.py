# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd055', 'home_seller_price', 'A', 'home', 'നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ?\nകണക്ക് നോക്കാറുണ്ടോ?', [('A', 'wide', 'അരുണേ, ഞാൻ പുതിയ ഉൽപ്പന്നം വിപണിയിൽ ഇറക്കി,\nപക്ഷേ കണക്ക് കൂട്ടിയപ്പോൾ നഷ്ടം പോലെ.'), ('V', 'V', 'സ്നേഹേ, എല്ലാ ചിലവുകളും കൃത്യമായി നോക്കിയോ?\nസ്റ്റോക്ക്, വാടക, സ്വന്തം സമയം എല്ലാം.'), ('A', 'A', 'സ്റ്റോക്കും മെറ്റീരിയലും നോക്കി,\nബാക്കി വല്ലപ്പോഴും ഉള്ളത് മാത്രം നോക്കി.'), ('V', 'wide', 'അതാണ് തെറ്റ്. ഡെലിവറി, ജിഎസ്ടി,\nറിട്ടേൺസ് വരെ കണക്കിൽ കൂട്ടണം.'), ('V', 'V', 'മാർജിൻ കിട്ടുന്നുണ്ടോ എന്ന് ഉറപ്പാക്കാൻ\nഓരോ ചെലവും എഴുതി വെക്കണം.'), ('A', 'wide', 'ഇനി മുതൽ എല്ലാ ചെലവും\nകൃത്യമായി നോക്കി വില നിശ്ചയിക്കാം.')],
 'എല്ലാ ചെലവുകളും എഴുതി വെക്കുക,\nകൃത്യമായ മാർജിൻ കണ്ടെത്തുക.', topics.CTAS['price'][0], theme='faq',
 cap_ml='ബിസിനസ്സിൽ ഓരോ ചെലവും കൃത്യമായി കണക്കാക്കുക. ജിഎസ്ടി മുതൽ ഡെലിവറി വരെയുള്ള കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.',
 cap_en='Track every cost properly in business from stock to delivery and taxes.',
 cap_mg='Bussinessil oro chelavum kootuka, GSTyum deliveryum sradhikkuka.')

duo('prd056', 'service_pricing', 'B', 'office', 'മാർജിനും മാർക്കപ്പും തമ്മിൽ\nഎന്ത് വ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, മാർജിനും മാർക്കപ്പും ഒന്നാണെന്നാണ്\nഞാൻ ഇതുവരെ കരുതിയത്.'), ('V', 'V', 'നേഹേ, അല്ല, രണ്ടും രണ്ട് കണക്കാണ്.\nബിസിനസ്സിൽ ഇത് മാറിപ്പോകരുത്.'), ('A', 'A', 'പിന്നെ എന്താണ് ഇവ തമ്മിലുള്ള വ്യത്യാസം?\nഒന്ന് വ്യക്തമാക്കി തരുമോ?'), ('V', 'wide', 'മാർജിൻ എന്നത് വിറ്റ വിലയുടെ ലാഭമാണ്,\nമാർക്കപ്പ് എന്നത് അടക്കിവെച്ച ചെലവിന്റെ ലാഭമാണ്.'), ('V', 'V', 'ഉദാഹരണത്തിന് അമ്പത് ശതമാനം മാർക്കപ്പ്\nഎന്നാൽ മുപ്പത് ശതമാനം മാർജിൻ വരാം.'), ('A', 'wide', 'ഇത് മനസ്സിലാക്കിയത് വളരെ നന്നായി,\nഇനി മുതൽ കണക്കുകൾ തെറ്റില്ല.')],
 'മാർജിനും മാർക്കപ്പും\nതിരിച്ചറിയുക,\nലാഭം കൃത്യമായി മനസ്സിലാക്കുക.', topics.CTAS['price'][1], theme='new',
 cap_ml='മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം അറിയുക. ബിസിനസ് കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കുക.',
 cap_en='Know the difference between margin and markup for better business accounts.',
 cap_mg='Marginum markuppum thammilulla vyathyasam ariyuka.')

duo('prt057', 'discount_trap', 'B', 'shop', '3 കാര്യം:\nഡിസ്കൗണ്ട് നൽകുമ്പോൾ', [('A', 'wide', 'സുരേഷേ, കടയിൽ സെയിൽ കൂട്ടാൻ വേണ്ടി\nഞാൻ പലപ്പോഴും ഡിസ്കൗണ്ട് നൽകാറുണ്ട്.'), ('V', 'V', 'ബിനൂ, ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട\nചില പ്രധാന കാര്യങ്ങളുണ്ട്.'), ('A', 'A', 'അത് എന്തൊക്കെയാണെന്ന് ഒന്ന്\nപറഞ്ഞു തരാമോ സുഹൃത്തേ?'), ('V', 'wide', 'ഒന്ന്, ഡിസ്കൗണ്ടിനു ശേഷവും\nവില അടക്കിവെച്ച ചെലവുകൾക്ക് മുകളിൽ വേണം.'), ('V', 'V', 'രണ്ട്, ജിഎസ്ടിയും മറ്റ് ടാക്സുകളും\nകൃത്യമായി കണക്കിൽ ഉൾപ്പെടുത്തണം.'), ('A', 'wide', 'മനസ്സിലായി, ഇനി ഡിസ്കൗണ്ട് നൽകുമ്പോൾ\nഈ കാര്യങ്ങൾ ഞാൻ നോക്കാം.')],
 'ഡിസ്കൗണ്ട് നൽകിയാലും വില\nചെലവുകൾക്ക് മുകളിൽ നിൽക്കട്ടെ.', topics.CTAS['price'][0], theme='tip',
 cap_ml='ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ചെലവുകളും ടാക്സും കണക്കിലെടുക്കുക. ഈ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep costs and taxes in mind while offering discounts. Send this to a friend starting a shop.',
 cap_mg='Discount nalkumbol chelavukalum taxum sradhikkuka. Shop thudangunna kootukaran ithu aychu kodukku.')

