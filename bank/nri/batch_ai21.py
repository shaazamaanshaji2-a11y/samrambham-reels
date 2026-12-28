# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrd052', 'gulf_returnee', 'A', 'office', 'തിരിച്ചു വന്ന പ്രവാസിക്ക് ഏതൊക്കെ\nസ്കീമുകൾ ഉണ്ട്?', [('A', 'wide', 'രാഹുലേ, തിരിച്ചു വന്ന പ്രവാസിക്ക് ഏതൊക്കെ സ്കീമുകൾ ഉണ്ട്?'), ('V', 'V', 'നേഹേ, രണ്ട് വർഷം കഴിഞ്ഞു മടങ്ങിയവർക്ക് നോർക്ക സ്കീമുണ്ട്.'), ('A', 'A', 'ബാങ്ക് വഴി വായ്പ കിട്ടുമോ?'), ('V', 'wide', 'മുപ്പത് ലക്ഷം വരെ ബാങ്ക് വഴി വായ്പ ലഭിക്കും.'), ('V', 'V', 'കൃത്യമായി തിരിച്ചടച്ചാൽ സബ്സിഡിയും ലഭിക്കാറുണ്ട്.'), ('A', 'wide', 'ഞാൻ ഉടനെ ഈ വിവരം സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'മടങ്ങി എത്തിയവർക്കായി\nനോർക്ക സ്കീം അറിയുക', topics.CTAS['nri'][1], theme='faq',
 cap_ml='പ്രവാസി തിരിച്ചെത്തുമ്പോൾ കിട്ടുന്ന നോർക്ക വായ്പകളെക്കുറിച്ച് അറിയുക. ബാങ്ക് വായ്പകളും സബ്സിഡികളും പരിശോധിക്കൂ. നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ തയ്യാറെടുക്കുന്ന ആ പ്രവാസി സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn about the NORKA schemes for returnees. Check bank loans and subsidies. Send this video to that friend preparing to start a business back home.',
 cap_mg='Pravasi thirichethumbol kittunna NORKA vaaypakaalepparichu ariyu. Bank vaaypakaalum subsidykalum parisodhicchu. Naattil business thudangaan thayaaredukkunna aa pravasi suhruthinu ee video ayacchu kodukku.')

duo('nrd053', 'nri_investing', 'A', 'home', 'പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ\nഇൻവെസ്റ്റ് ചെയ്യാമോ?', [('A', 'wide', 'അരുണേ, പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ ഇൻവെസ്റ്റ് ചെയ്യാമോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും സാധിക്കും, എന്നാൽ ചട്ടങ്ങൾ പാലിക്കണം.'), ('A', 'A', 'എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'wide', 'ഷെയർ നൽകി മുപ്പത് ദിവസത്തിനകം എഫ് സി ജി പി ആർ ചെയ്യണം.'), ('V', 'V', 'മാറ്റങ്ങൾ വന്നാൽ അറുപത് ദിവസത്തിനകം എഫ് സി ടി ആർ വേണം.'), ('A', 'wide', 'ഞാൻ ഇത് എൻ്റെ ബിസിനസ് പങ്കാളിക്ക് അയച്ചു കൊടുക്കാം.')],
 'വിദേശത്തു നിക്ഷേപിക്കുമ്പോൾ\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['nri'][0], theme='crm',
 cap_ml='നാട്ടിലെ ബിസിനസിൽ വിദേശത്തു നിക്ഷേപിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട നിയമങ്ങൾ. എഫ് സി ജി പി ആർ റിട്ടേണുകൾ സമയത്ത് നൽകുക. വിദേശത്ത് നിന്ന് നാട്ടിലെ ബിസിനസിൽ പണം മുടക്കാൻ ആഗ്രഹിക്കുന്ന ആ കൂട്ടുകാന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Rules to know when investing in a home business from abroad. File FC-GPR returns on time. Send this to that friend who wants to invest in a business back home from abroad.',
 cap_mg='Naattil businessil videshatthu nishedhikkumbol arinjirikkenda niyamangal. FC-GPR returnukal samayatthu nalkuka. Videshatthu ninnu naattile businessil panam mudakkaan agrahikkunna aa koottukaanu ithu ayacchu kodukku.')

duo('nrt054', 'returnee_loan', 'A', 'teashop', '3 കാര്യം: നോർക്ക ലോൺ എടുക്കുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: നോർക്ക ലോൺ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ടത്.'), ('V', 'V', 'അനൂ, കുറഞ്ഞത് രണ്ട് വർഷം വിദേശത്ത് ജോലി ചെയ്തിരിക്കണം.'), ('A', 'A', 'വായ്പ തുക എത്ര വരെ കിട്ടും?'), ('V', 'wide', 'ഒരു ലക്ഷം മുതൽ മുപ്പത് ലക്ഷം വരെ ലഭിക്കാം.'), ('V', 'V', 'കൃത്യമായി തിരിച്ചടച്ചാൽ പലിശ സബ്സിഡിയും കിട്ടും.'), ('A', 'wide', 'ഈ വിവരം ഗൾഫിലുള്ള കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കാം.')],
 'നോർക്ക വായ്പക്ക്\nകൃത്യമായി അപേക്ഷിക്കുക', topics.CTAS['nri'][1], theme='tip',
 cap_ml='നോർക്ക വഴി ബിസിനസ് വായ്പ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. സബ്സിഡിയും കാലാവധിയും ബാങ്ക് പരിശോധനയും. നാട്ടിൽ വന്ന് ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന ആ പ്രവാസി സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Key things to know when taking a business loan through NORKA. Subsidy, tenure, and bank checks. Send this video to that NRI friend who wants to start a business back home.',
 cap_mg='NORKA vazhi business vaaypa edukkumbol arinjirikkenda pradhaana karyangal. Subsidy, kaalavadhi, bank parisodhana. Naattil vannu business thudangaan agrahikkunna aa pravasi suhruthinu ee video ayacchu kodukku.')

