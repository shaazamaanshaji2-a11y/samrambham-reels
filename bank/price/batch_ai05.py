# price: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd008', 'service_pricing', 'A', 'office', 'നിങ്ങളുടെ ഉൽപ്പന്ന വില ഇപ്പോൾ\nനഷ്ടത്തിലാണോ?', [('A', 'wide', 'രാഹുലേ, സർവീസ് ചെയ്യുമ്പോൾ നഷ്ടം വരുന്നുണ്ട്. തുക എങ്ങനെ നിശ്ചയിക്കണം?'), ('V', 'V', 'നേഹേ, ചെലവുകൾ മാത്രം നോക്കി നിശ്ചയിച്ചാൽ പലപ്പോഴും നഷ്ടം വരും.'), ('A', 'A', 'അതെന്താണ് അങ്ങനെ സംഭവിക്കുന്നത്?'), ('V', 'wide', 'സാധനങ്ങളുടെ ചെലവിനൊപ്പം സ്വന്തം സമയം, വാടക, പാക്കിംഗ്, റിട്ടേൺസ് എന്നിവയും കൂട്ടണം.'), ('V', 'V', 'എല്ലാ ചെലവും കൂട്ടിയ ശേഷമേ ലാഭം കണക്കാക്കാൻ പാടുള്ളൂ.'), ('A', 'wide', 'മനസ്സിലായി, ഇനി എല്ലാ ചെലവും കൃത്യമായി കൂട്ടാം.')],
 'കൃത്യമായ കണക്കില്ലെങ്കിൽ\nലാഭം ഉണ്ടാകില്ല.', topics.CTAS['price'][0], theme='faq',
 cap_ml='കേരളത്തിൽ ബിസിനസ് ചെയ്യുമ്പോൾ ഉൽപ്പന്നങ്ങളുടെയും സർവീസുകളുടെയും തുക കൃത്യമായി കണക്കാക്കാൻ വിട്ടുപോകരുത്. എല്ലാ ചെലവുകളും ചേർത്താണ് ലാഭം കാണേണ്ടത്. ഇത് നിങ്ങളുടെ സംരംഭക സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how to price your services correctly by including all hidden costs. Share this reel with a friend who is starting a shop.',
 cap_mg='Ningalude businessil service pricing sariyayi cheyyunnundao? Ellam cherthu maathrame laabham nokkavu. Ee reel ningalude suhruthukalkku ayachu kodukku.')

duo('prt010', 'price_raise', 'A', 'cafe', '3 കാര്യം: തുക കൂട്ടുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'റോഷാ, സാധനങ്ങൾക്ക് തുക കൂട്ടിയാൽ കസ്റ്റമർ പോകുമോ എന്ന് പേടിയാണ്.'), ('V', 'V', 'ആൽവിനേ, കാരണം പറയാതെ പെട്ടെന്ന് കൂട്ടിയാൽ കസ്റ്റമർ തീർച്ചയായും പോകും.'), ('A', 'A', 'അപ്പോൾ എങ്ങനെയാണ് മാറ്റേണ്ടത്?'), ('V', 'wide', 'ഒന്നാമതായി, മാറ്റം വരുത്തുന്നതിന് മുൻപ് മുന്നറിയിപ്പ് നൽകുക.'), ('V', 'V', 'രണ്ടാമതായി, കാരണം വ്യക്തമാക്കുക. മൂന്നാമതായി, മൂല്യം കൂട്ടുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ കസ്റ്റമർ ഒപ്പം നിൽക്കും.')],
 'കൃത്യമായ കാരണം നൽകിയാൽ\nകസ്റ്റമർ ഒപ്പം നിൽക്കും.', topics.CTAS['price'][0], theme='tip',
 cap_ml='കേരളത്തിൽ ബിസിനസ്സ് ചെയ്യുന്നവർ തുക വർദ്ധിപ്പിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ ഇവയാണ്. കസ്റ്റമറോട് മുൻകൂട്ടി പറയുകയും കൃത്യമായ കാരണം വ്യക്തമാക്കുകയും ചെയ്യുക. മാറ്റങ്ങൾ വരുത്തുമ്പോൾ ഇത് ഓർക്കുക?',
 cap_en='Three key steps to follow before raising rates in your Kerala business. Are you informing your customers properly?',
 cap_mg='Businessil rate koottumbol dhyanikkenda 3 karyangal. Ningal ithu palikkaarundo?')

