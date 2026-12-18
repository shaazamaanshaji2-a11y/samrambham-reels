# gtm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmd036', 'b2b_service_gtm', 'B', 'cafe', 'സാധനം തയ്യാറാണ്, പക്ഷേ സെയിൽസ്\nനടക്കുന്നില്ലേ?', [('A', 'wide', 'റോഷാ, പ്രോഡക്റ്റ് റെഡി, പക്ഷേ സെയിൽ ഇല്ല: എന്താണ് തെറ്റ്?'), ('V', 'V', 'ആൽവിനേ, ഉൽപ്പന്നത്തിന്റെ വിലയും നിങ്ങളുടെ ലാഭവും മാത്രം നോക്കിയാണോ മാർക്കറ്റ് ചെയ്യുന്നത്?'), ('A', 'A', 'അതെ, അങ്ങനെയാണ് സാധാരണ ചെയ്യാറുള്ളത്.'), ('V', 'wide', 'കസ്റ്റമർക്ക് എന്താണ് ഇതിലൂടെ കിട്ടുന്ന ലാഭം എന്ന് വ്യക്തമാക്കണം.'), ('V', 'V', 'കൂടാതെ ഏത് ഒരൊറ്റ വഴിയിലൂടെയാണ് ആളുകളിലേക്ക് എത്തുന്നതെന്നും നിശ്ചയിക്കണം.'), ('A', 'wide', 'എന്നാൽ മാർക്കറ്റിംഗ് വഴി ഒന്നുകൂടി മാറ്റി പരിശോധിക്കാം.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='കേരളത്തിൽ പ്രോഡക്റ്റ് റെഡിയായിട്ടും സെയിൽസ് കിട്ടാത്ത പ്രശ്നം മാറ്റാൻ ശരിയായ തന്ത്രം വേണം. കസ്റ്റമറുടെ പ്രശ്നം പരിഹരിക്കുന്ന രീതിയിൽ വേണം ബിസിനസ് പ്രസന്റ് ചെയ്യാൻ. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en="Having a product ready but no sales? Fix your market entry strategy by focusing on the customer's problem. Share this reel with a friend starting a shop in Kerala.",
 cap_mg='Product ready aayittum sales illenkil market entry strategy maattaanam. Customerde problem solve cheyyunna reethiyil prasaanth cheyyuka. Ee reel puthiya business thudangunna koottukaaranu anuppu.')

duo('gmt037', 'distributor_route', 'B', 'teashop', '3 കാര്യം: വിൽക്കാൻ ഏതാണ് നല്ല വഴി?', [('A', 'wide', 'വിഷ്ണൂ, സാധനങ്ങൾ ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ വിൽക്കേണ്ടത്?'), ('V', 'V', 'അനൂ, മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ച് തീരുമാനമെടുക്കാം.'), ('V', 'V', 'ഒന്നാമതായി, കടകൾക്ക് കൊടുക്കേണ്ട ലാഭവിഹിതം മുൻകൂട്ടി കണക്കാക്കണം.'), ('V', 'wide', 'രണ്ടാമതായി, ബിസിനസ് തുടക്കത്തിൽ ഒരു പ്രദേശത്ത് മാത്രം വിറ്റ് ടെസ്റ്റ് ചെയ്യുക.'), ('V', 'V', 'മൂന്നാമതായി, ബാങ്ക് ലോണുകൾക്കും പ്രോജക്റ്റ് റിപ്പോർട്ടിനും ഈ പ്ലാൻ ആവശ്യമാണ്.'), ('A', 'wide', 'എന്നാൽ പ്രദേശികമായി വിറ്റ് നോക്കി ബാക്കി തീരുമാനിക്കാം.')],
 'ശരിയായ വിപണന വഴി\nലാഭം കൂട്ടാൻ സഹായിക്കും', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='കേരളത്തിൽ സാധനങ്ങൾ വിൽക്കുമ്പോൾ ഡിസ്ട്രിബ്യൂട്ടർ വേണമോ അതോ നേരിട്ട് വിൽക്കണമോ എന്ന് എങ്ങനെ തീരുമാനിക്കാം? മാർജിനും വിപണി പരിശോധനയും പ്രധാനം. കൂടുതൽ അറിയാൻ GTM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Deciding between distributors and direct sales for your product in Kerala? Test locally first and calculate shop margins correctly. Comment GTM to learn more.',
 cap_mg='Saadhanangal distributor vazhiyo neritto vilkkendathu? Shop marginu local testingum valare pradhanamaanu. Kooduthal ariyan GTM ennu comment cheyyu.')

