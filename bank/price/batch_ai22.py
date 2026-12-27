# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd047', 'home_seller_price', 'B', 'shop', 'നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ?', [('A', 'wide', 'സുരേഷേ, ഞാൻ വിൽക്കുന്ന സാധനത്തിന് വിലയിടുമ്പോൾ എനിക്ക് പലപ്പോഴും നഷ്ടം വരുന്നു.'), ('V', 'V', 'ബിനൂ, എല്ലാ ചെലവുകളും കൂട്ടിയാണോ നിങ്ങൾ തുക നിശ്ചയിക്കുന്നത്?'), ('A', 'A', 'അതെയോ, സാധനത്തിന്റെ തുക മാത്രമാണ് ഞാൻ കൂട്ടാറുള്ളത്.'), ('V', 'wide', 'സാധനം വാങ്ങിയ വില മാത്രം പോരാ, സ്വന്തം സമയവും വാടകയും വൈദ്യുതിയും കൂട്ടി നോക്കണം.'), ('V', 'V', 'കൂടാതെ പാക്കിംഗ് ചെലവും ജിഎസ്ടി തുകയും കൂടി കണക്കിൽ പെടുത്തേണ്ടതുണ്ട്.'), ('A', 'wide', 'ശരിയാണ്, ഇനി മുതൽ എല്ലാ ചെലവുകളും കൃത്യമായി കൂട്ടിമാത്രമേ വിലയിടൂ.')],
 'എല്ലാ ചെലവുകളും കൂട്ടി,\nകൃത്യമായി വിലയിടൂ.', topics.CTAS['price'][0], theme='crm',
 cap_ml='വില നിശ്ചയിക്കുമ്പോൾ എല്ലാ ചെലവുകളും കൃത്യമായി കണക്കാക്കുക.',
 cap_en='Calculate all expenses correctly while setting your product price.',
 cap_mg='vila nishchayikkumbol ella chelavukalum krithyamayi kanakkakkuka.')

duo('prd048', 'service_pricing', 'B', 'office', 'മാർജിനും മാർക്കപ്പും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ്സിൽ മാർജിനും മാർക്കപ്പും ഒന്നുതന്നെയാണോ എന്ന് എനിക്ക് സംശയമുണ്ട്.'), ('V', 'V', 'നേഹേ, രണ്ടും തികച്ചും വ്യത്യസ്തമായ കണക്കുകളാണ് കച്ചവടത്തിൽ.'), ('A', 'A', 'അവ തമ്മിലുള്ള പ്രധാന വ്യത്യാസം എന്താണെന്ന് വ്യക്തമാക്കാമോ?'), ('V', 'wide', 'വിൽക്കുന്ന വിലയുടെ ലാഭമാണ് മാർജിൻ, എന്നാൽ മുടക്ക് മുതലിന്റെ ലാഭമാണ് മാർക്കപ്പ്.'), ('V', 'V', 'അതായത് അമ്പത് ശതമാനം മാർക്കപ്പ് ഉള്ളപ്പോൾ മാർജിൻ മുപ്പത്തിമൂന്ന് ശതമാനം വരാം.'), ('A', 'wide', 'മനസ്സിലായി, ഇനി മുതൽ ഈ വ്യത്യാസം അറിഞ്ഞുമാത്രമേ കണക്കുകൾ നോക്കൂ.')],
 'മാർജിനും മാർക്കപ്പും,\nവ്യത്യസ്ത കണക്കുകൾ.', topics.CTAS['price'][1], theme='faq',
 cap_ml='മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം ബിസിനസ്സിൽ അറിഞ്ഞിരിക്കണം.',
 cap_en='Know the difference between margin and markup in your business.',
 cap_mg='marginum markappum thammilulla vyathyasam businessil arinjirikkanam.')

duo('prt049', 'discount_trap', 'B', 'teashop', '3 കാര്യം: ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, കസ്റ്റമേഴ്സിനെ കൂട്ടാൻ ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ചിലപ്പോൾ കയ്യിൽ നിന്നും നഷ്ടം വരുന്നു.'), ('V', 'V', 'അനൂ, ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ പറയാം.'), ('A', 'A', 'അത് എന്തൊക്കെയാണെന്ന് ഒന്ന് പറഞ്ഞു തരാമോ?'), ('V', 'wide', 'ഒന്ന്, ഡിസ്കൗണ്ട് എപ്പോഴും നിങ്ങളുടെ മുടക്ക് മുതലിന് മുകളിൽ ആയിരിക്കണം.'), ('V', 'V', 'രണ്ട്, ജിഎസ്ടി കണക്കുകൾ തെറ്റാതെ നോക്കുക. മൂന്ന്, കടയുടെ ലാഭം കുറയാതിരിക്കുക.'), ('A', 'wide', 'തീർച്ചയായും, ഇനി ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ഈ കാര്യങ്ങൾ ഞാൻ ശ്രദ്ധിക്കാം.')],
 'ഡിസ്കൗണ്ട് നൽകുമ്പോൾ,\nമുതൽ നഷ്ടപ്പെടാതെ നോക്കൂ.', topics.CTAS['price'][0], theme='tip',
 cap_ml='ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ബിസിനസ്സിൽ ലാഭം നഷ്ടപ്പെടാതെ നോക്കേണ്ടത് എങ്ങനെ.',
 cap_en='How to give discounts without losing profit in your business.',
 cap_mg='discount nalkumbol businessil labham nashtappedathe nokkedathu eppadi.')

