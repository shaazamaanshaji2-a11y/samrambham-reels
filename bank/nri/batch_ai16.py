# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrd039', 'gulf_returnee', 'B', 'office', 'ഗൾഫിൽ നിന്ന് വന്ന് ബിസിനസ് തുടങ്ങാൻ\nലോൺ ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഗൾഫിൽ നിന്ന് വന്ന് ബിസിനസ് തുടങ്ങാൻ ലോൺ ഉണ്ടോ?'), ('V', 'V', 'നേഹേ, ഉണ്ട്, നോർക്കയുടെ എൻഡിപിആർഇഎം വഴി ബാങ്ക് ലോൺ കിട്ടും.'), ('A', 'A', 'ആർക്കൊക്കെയാണ് ഈ ലോൺ ലഭിക്കുന്നത്?'), ('V', 'wide', 'രണ്ടു വർഷത്തിലധികം വിദേശത്ത് ജോലി ചെയ്ത് തിരിച്ചെത്തിയവർക്ക്.'), ('V', 'V', 'ഇതിൽ ക്യാപിറ്റൽ സബ്സിഡിയും പലിശയിളവും ലഭ്യമാണ്.'), ('A', 'A', 'ബാങ്കുകൾ വഴിയാണോ ഈ തുക ലഭിക്കുന്നത്?'), ('V', 'wide', 'അതെ, ബാങ്ക് വഴി പരിശോധിച്ചാണ് ലോൺ അനുവദിക്കുന്നത്.'), ('A', 'wide', 'ഞാൻ നോർക്ക വെബ്സൈറ്റ് നോക്കാം.')],
 'തിരിച്ചെത്തിയ പ്രവാസിക്ക്\nലോൺ സഹായം ഉണ്ട്ട്ടോ', topics.CTAS['nri'][1], theme='faq',
 cap_ml='ഗൾഫിൽ നിന്ന് തിരിച്ചെത്തിയവർക്ക് ബിസിനസ് തുടങ്ങാൻ നോർക്ക ലോൺ സഹായം ലഭ്യമാണ്. ബാങ്ക് വഴിയാണ് ഇത് ലഭിക്കുന്നത്. ഈ വിവരങ്ങൾ പ്രവാസിയായ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Norka loan assistance is available for Gulf returnees starting a business. Bank processes the loan. Send this to your NRI friend.',
 cap_mg='Gulf-il ninnu thirichu ethiyavarkku business thudangan Norka loan sahayam labhyamanu. Send this to your NRI friend.')

duo('nrd040', 'nri_investing', 'A', 'home', 'പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ\nഇൻവെസ്റ്റ് ചെയ്യാമോ?', [('A', 'wide', 'അരുണേ, പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ ഇൻവെസ്റ്റ് ചെയ്യാമോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും സാധിക്കും, പക്ഷെ നിയമങ്ങൾ പാലിക്കണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ഫെമ നിയമപ്രകാരം ഷെയർ നൽകിയാൽ നിശ്ചിത ദിവസത്തിനകം അറിപ്പ് നൽകണം.'), ('V', 'V', 'എഫ്സിജിപിആർ കൃത്യസമയത്ത് സമർപ്പിക്കേണ്ടതുണ്ട്.'), ('A', 'A', 'വൈകിയാൽ എന്തെങ്കിലും പ്രശ്നം വരുമോ?'), ('V', 'wide', 'പിഴ വരാൻ സാധ്യതയുള്ളതിനാൽ കൃത്യത വളരെ പ്രധാനം.'), ('A', 'wide', 'ഞാൻ രേഖകൾ എല്ലാം ശരിയായി നോക്കാം.')],
 'വിദേശത്തു നിന്ന് പണം\nമുടക്കുമ്പോൾ\nനിയമങ്ങൾ പാലിക്കണം', topics.CTAS['nri'][0], theme='new',
 cap_ml='പ്രവാസികൾക്ക് നാട്ടിലെ കമ്പനികളിൽ പണം മുടക്കാം, എന്നാൽ ഫെമ നിയമങ്ങൾ കർശനമായി പാലിക്കണം. ഈ വിവരം പ്രവാസിയായ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='NRIs can invest in local companies, but FEMA rules must be followed strictly. Send this to your NRI friend.',
 cap_mg='Pravasikalukku nattile kampanikalil panam mudakkam, ennal FEMA niyamangal palikkanam. Send this to your NRI friend.')

duo('nrt041', 'returnee_loan', 'B', 'teashop', '3 കാര്യം: പ്രവാസി ലോൺ എടുക്കുമ്പോൾ\nഅറിയാൻ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: പ്രവാസി ലോൺ എടുക്കുമ്പോൾ അറിയാൻ'), ('V', 'V', 'അനൂ, ആദ്യമായി, കുറഞ്ഞത് രണ്ടു വർഷം വിദേശത്ത് ജോലി ചെയ്തിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ് പറയാനുള്ളത്?'), ('V', 'wide', 'പങ്കാളി ബാങ്കുകൾ വഴിയാണ് നോർക്ക ലോൺ നൽകുന്നത്.'), ('V', 'V', 'മൂന്നാമതായി, കൃത്യമായി തിരിച്ചടച്ചാൽ പലിശയിളവ് ലഭിക്കും.'), ('A', 'A', 'സബ്സിഡി തുക എപ്പോഴാണ് ലഭിക്കുക?'), ('V', 'wide', 'അത് ബാങ്ക് പരിശോധനയ്ക്ക് ശേഷമാണ് തീരുമാനിക്കുന്നത്.'), ('A', 'wide', 'ഞാൻ ഈ വിവരങ്ങൾ കൃത്യമായി മനസ്സിലാക്കാം.')],
 'പ്രവാസി ലോൺ എടുക്കുമ്പോൾ\nഈ മൂന്ന് കാര്യം ഓർക്കുക', topics.CTAS['nri'][1], theme='tip',
 cap_ml='പ്രവാസികൾ ലോൺ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ. ഈ വിവരം പ്രവാസിയായ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three important things NRIs should know while taking a loan. Send this to your NRI friend.',
 cap_mg='Pravasikal loan edukkumbol arinjirikkanulla moovru karyangal. Send this to your NRI friend.')

