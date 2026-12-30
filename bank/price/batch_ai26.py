# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd058', 'new_product_price', 'A', 'shop', 'നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ?', [('A', 'wide', 'സുരേഷേ, ഹലോ, പുതിയ ഉൽപ്പന്നത്തിന് വില ഇടുമ്പോൾ\nഎങ്ങനെയാണ് കണക്കാക്കേണ്ടത്?'), ('V', 'V', 'ബിനൂ, സ്റ്റോക്ക് ചെലവ്, സ്വന്തം സമയം, വാടക,\nഡെലിവറി എന്നിവയെല്ലാം കൂട്ടണം.'), ('A', 'A', 'അതുകൂടാതെ മറ്റു കാര്യങ്ങൾ ഉണ്ടോ?'), ('V', 'wide', 'പിന്നെ ജിഎസ്ടി, റിട്ടേൺസ് എന്നിവയും\nകണക്കിൽ എടുക്കേണ്ടതുണ്ട്.'), ('V', 'V', 'മാർക്കറ്റ് വില വെറുമൊരു പരിശോധന\nമാത്രമാണ്, അറിഞ്ഞിരിക്കുക.'), ('A', 'wide', 'ശരി, ഇനിമുതൽ ഈ കണക്കുകൾ\nകൃത്യമായി നോക്കാം.')],
 'കൃത്യമായ കണക്കുകൾ\nവില നിശ്ചയിക്കാം', topics.CTAS['price'][0], theme='faq',
 cap_ml='ബിസിനസ് ഉൽപ്പന്നങ്ങളുടെ വില നിശ്ചയിക്കുമ്പോൾ എല്ലാ ചെലവുകളും കണക്കിൽ എടുക്കണം. ജിഎസ്ടി, വാടക, ഡെലിവറി എന്നിവ മറക്കരുത്. ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='When pricing business products, all expenses must be considered. Do not forget GST, rent, and delivery. Send this information to a friend starting a new business.',
 cap_mg='ബിസിനസ് ഉൽപ്പന്നങ്ങളുടെ വില നിശ്ചയിക്കുമ്പോൾ എല്ലാ ചെലവുകളും കണക്കിൽ എടുക്കണം. Send this to your friend starting a new shop.')

duo('prd059', 'discount_trap', 'A', 'office', 'മാർജിനും മാർക്കപ്പും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, മാർജിനും മാർക്കപ്പും തമ്മിൽ\nവലിയ വ്യത്യാസം ഉണ്ടോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും ഉണ്ട്, രണ്ടും രണ്ട്\nകണക്കുകളാണ്.'), ('A', 'A', 'അതൊന്ന് വിശദീകരിക്കാമോ?'), ('V', 'wide', 'മാർജിൻ എന്നത് വിറ്റ വിലയിലെ\nലാഭമാണ്.'), ('V', 'V', 'മാർക്കപ്പ് എന്നത് അടച്ച തുകയുടെ\nമേലുള്ള ലാഭമാണ്.'), ('A', 'wide', 'ഇത് മനസ്സിലാക്കിയത്\nവളരെ ഉപകാരപ്പെട്ടു.')],
 'വ്യത്യാസം അറിഞ്ഞു\nവില നൽകുക', topics.CTAS['price'][1], theme='crm',
 cap_ml='മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം ബിസിനസ് ഉടമകൾ അറിഞ്ഞിരിക്കണം. ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ഇത് വളരെ പ്രധാനമാണ്. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Business owners should know the difference between margin and markup. This is very important when giving discounts. Send this information to your business friend.',
 cap_mg='മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം ബിസിനസ് ഉടമകൾ അറിഞ്ഞിരിക്കണം. Send this to your business friend.')

duo('prt060', 'price_raise', 'B', 'teashop', '3 കാര്യം: ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'അനൂ, ഒന്നാമത്, ഡിസ്കൗണ്ട് ഒരിക്കലും\nചെലവിലും താഴെ പോകരുത്.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ടാമത്, ജിഎസ്ടി ഉൾപ്പെടുത്തിയിട്ടുണ്ടോ\nഎന്ന് നോക്കണം.'), ('V', 'V', 'മൂന്നാമത്, വില കൂട്ടുകയാണെങ്കിൽ\nകാരണത്തോടൊപ്പം മുൻകൂട്ടി അറിയിക്കുക.'), ('A', 'wide', 'തീർച്ചയായും ഇനി ഇത്\nശ്രദ്ധിക്കാം.')],
 'ഡിസ്കൗണ്ട് നൽകുമ്പോൾ\nകണക്ക് നോക്കുക', topics.CTAS['price'][0], theme='tip',
 cap_ml='ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ചെലവുകൾ പരിശോധിക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ സഹായിക്കും. ജിഎസ്ടി വിവരങ്ങളും ശ്രദ്ധിക്കുക. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='These three things will help check expenses when giving discounts. Also pay attention to GST details. Send this information to your business friend.',
 cap_mg='ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ചെലവുകൾ പരിശോധിക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ സഹായിക്കും. Send this to your business friend.')

