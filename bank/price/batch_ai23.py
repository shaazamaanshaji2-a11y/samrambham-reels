# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd050', 'service_pricing', 'A', 'office', 'മാർജിനും മാർക്കപ്പും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, ഞാൻ എന്റെ സർവീസ് ബിസിനസിനായി വില നിശ്ചയിക്കുകയാണ്.'), ('V', 'V', 'നേഹേ, മാർജിനും മാർക്കപ്പും തമ്മിൽ എന്ത് വ്യത്യാസം എന്ന് അറിയാം.'), ('A', 'A', 'രണ്ടും ഒന്നാണെന്നാണ് ഞാൻ കരുതിയത്.'), ('V', 'wide', 'മാർജിൻ എന്നത് വിൽക്കുന്ന വിലയുടെ ലാഭമാണ് സുഹൃത്തേ.'), ('V', 'V', 'മാർക്കപ്പ് എന്നത് മുടക്ക് മുതലിന്റെ മേലുള്ള ലാഭമാണ്.'), ('A', 'wide', 'ഇനി ഇത് മനസ്സിലാക്കി വില നിശ്ചയിക്കാം.')],
 'മാർജിനും മാർക്കപ്പും അറിയുക\nകൃത്യമായി വില ഇടുക', topics.CTAS['price'][1], theme='new',
 cap_ml='മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? കേരളത്തിലെ ബിസിനസ് ഉടമകൾ ഇത് അറിഞ്ഞിരിക്കണം. ഈ വിവരം മറ്റുള്ളവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='What is the difference between margin and markup for Kerala businesses? Send this to someone who needs it.',
 cap_mg='Marginum markuppum thammulla vyathyasam enthanu? Keralathile business udamakal ithu arinjirikkanam. Send this to your friend.')

duo('prt051', 'price_raise', 'B', 'shop', '3 കാര്യം: വില കൂട്ടിയാൽ കസ്റ്റമർ\nപോകുമോ?', [('A', 'wide', 'സുരേഷേ, കടയിലെ ഉൽപ്പന്നങ്ങളുടെ വില കൂട്ടിയാൽ കസ്റ്റമർ പോകുമോ?'), ('V', 'V', 'ബിനൂ, വില കൂട്ടിയാൽ കസ്റ്റമർ പോകുമോ എന്ന് നോക്കാം.'), ('A', 'A', 'പെട്ടെന്ന് വില കൂട്ടിയാൽ ആളുകൾ മാറില്ലേ?'), ('V', 'wide', 'മുന്നറിയിപ്പ് നൽകി കൃത്യമായ കാരണം പറയണം.'), ('V', 'V', 'മത്സര വിലയും കസ്റ്റമർക്ക് കിട്ടുന്ന മൂല്യവും നോക്കുക.'), ('A', 'wide', 'ശരി, ഇനി മുതൽ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കാം.')],
 'മുന്നറിയിപ്പ് നൽകി വില കൂട്ടുക\nകാര്യങ്ങൾ വ്യക്തമാക്കുക', topics.CTAS['price'][0], theme='tip',
 cap_ml='ബിസിനസിൽ ഉൽപ്പന്നങ്ങളുടെ വില കൂട്ടേണ്ടി വരുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന 3 കാര്യങ്ങൾ. ഈ അറിവ് ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 important things to keep in mind when raising prices in your business. Send this to a business owner friend.',
 cap_mg='Businessil ulppannangalude vila koottendi varumbol sraddhikkenda pradhana 3 karyangal. Send this to your business friend.')

