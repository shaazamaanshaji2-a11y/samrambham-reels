# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd041', 'service_pricing', 'B', 'office', 'നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ?\nകണക്ക് നോക്കാറുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ്സിൽ സർവീസ് പ്രൈസ് ചെയ്യുമ്പോൾ എവിടെയാണ് തെറ്റുന്നത്?'), ('V', 'V', 'നേഹേ, ചെലവ് മാത്രം നോക്കി തുക ഇട്ടാൽ നഷ്ടം വരാം.'), ('A', 'A', 'എന്തൊക്കെ ചെലവുകളാണ് ഇതിൽ കണക്കാക്കേണ്ടത്?'), ('V', 'wide', 'മറ്റുള്ളവരുടെ കൂലി, വാടക, ബില്ലുകൾ എല്ലാം കൂട്ടണം.'), ('V', 'V', 'ജിഎസ്ടിയും മറ്റ് ഡെലിവറി ചെലവുകളും മറക്കരുത്.'), ('A', 'wide', 'ഇനി മുതൽ കണക്കുകൾ കൃത്യമായി നോക്കാം.')],
 'എല്ലാ ചെലവുകളും കൂട്ടുക,\nകൃത്യമായി കണക്കാക്കുക.', topics.CTAS['price'][0], theme='faq',
 cap_ml='കേരളത്തിലെ ബിസിനസ്സിൽ വില നിശ്ചയിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='How to price your services correctly by counting all business costs.',
 cap_mg='Kerala business owner smart pricing tips and cost calculation.')

duo('prd042', 'new_product_price', 'B', 'shop', 'മാർജിനും മാർക്കപ്പും തമ്മിൽ\nഎന്ത് വ്യത്യാസം?', [('A', 'wide', 'സുരേഷേ, പുതിയ ഉൽപ്പന്നത്തിന്റെ വിലയിടുമ്പോൾ മാർജിനും മാർക്കപ്പും ഒന്നാണോ?'), ('V', 'V', 'ബിനൂ, രണ്ടും രണ്ടാണ്, പലർക്കും ഇത് മാറിപ്പോകാറുണ്ട്.'), ('A', 'A', 'രണ്ടും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'മാർജിൻ എന്നത് വിൽക്കുന്ന വിലയുടെ ലാഭമാണ്.'), ('V', 'V', 'മാർക്കപ്പ് എന്നത് ഉൽപ്പന്നത്തിന്റെ മുടക്കുമുതലിന്റെ ലാഭമാണ്.'), ('A', 'wide', 'ഇത് മനസ്സിലാക്കിയത് പ്രൈസിംഗിന് ഏറെ സഹായിക്കും.')],
 'വ്യത്യാസം മനസ്സിലാക്കുക,\nവില കൃത്യമാക്കുക.', topics.CTAS['price'][1], theme='new',
 cap_ml='മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം അറിയാൻ ഈ വീഡിയോ സഹായിക്കും.',
 cap_en='Understand the difference between margin and markup for your products.',
 cap_mg='Margin and markup difference explained simply for business owners.')

duo('prt043', 'discount_trap', 'B', 'teashop', '3 കാര്യം:\nഡിസ്കൗണ്ട് നൽകുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, കടയിൽ ഡിസ്കൗണ്ട് നൽകുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'അനൂ, ഡിസ്കൗണ്ട് എപ്പോഴും ഉൽപ്പന്നത്തിന്റെ മുടക്കുമുതലിന് മുകളിലായിരിക്കണം.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് ഗുണം?'), ('V', 'wide', 'നഷ്ടം വരാതെ നോക്കാൻ ഇത് സഹായിക്കും.'), ('V', 'V', 'ഓഫർ നൽകിയാലും ലാഭം കിട്ടുന്നുണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('A', 'wide', 'ഇനി ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ ഈ കണക്ക് നോക്കാം.')],
 'ഡിസ്കൗണ്ട് നൽകും മുൻപ്\nമുടക്കുമുതൽ കണക്കാക്കുക.', topics.CTAS['price'][0], theme='tip',
 cap_ml='ബിസിനസ്സിൽ ഡിസ്കൗണ്ട് നൽകുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട കാര്യങ്ങൾ.',
 cap_en='Important points to check before offering discounts on products.',
 cap_mg='Discount tips for Kerala shop owners to avoid losses.')

