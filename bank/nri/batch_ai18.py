# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrd045', 'nri_investing', 'A', 'home', 'പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ\nഇൻവെസ്റ്റ് ചെയ്യാമോ?', [('A', 'wide', 'അരുണേ, പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ ഇൻവെസ്റ്റ് ചെയ്യാമോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും ചെയ്യാം, എന്നാൽ ചില നിയമങ്ങളുണ്ട്.'), ('A', 'A', 'എന്തൊക്കെ കാര്യങ്ങളാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ഓഹരികൾ നൽകിയാൽ മുപ്പത് ദിവസത്തിനകം ഫെമ പ്രകാരം റിപ്പോർട്ട് ചെയ്യണം.'), ('V', 'V', 'രേഖകൾ കൃത്യമായി സൂക്ഷിച്ചില്ലെങ്കിൽ പിന്നീട് പ്രശ്നമാകും.'), ('A', 'wide', 'ഇക്കാര്യം ഗൾഫിലുള്ള കൂട്ടുകാരന് ഷെയർ ചെയ്യാം.')],
 'വിദേശത്തുനിന്നുള്ള നിക്ഷേപങ്ങളിൽ\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['nri'][0], theme='new',
 cap_ml='പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ ഇൻവെസ്റ്റ് ചെയ്യാമോ? ഫെമ നിയമങ്ങളും ഓഹരി കൈമാറ്റവും എങ്ങനെ ബാധിക്കുന്നു എന്ന് അറിയൂ.',
 cap_en='Can NRIs invest in local businesses? Learn the FEMA compliance rules for share allocation and reporting.',
 cap_mg='Pravasiyaayi naattile businessil invest cheyamo? Know the FEMA rules for NRI investments. Send this to your friend abroad.')

duo('nrt046', 'returnee_loan', 'A', 'teashop', '3 കാര്യം: പ്രവാസി വായ്പ എടുക്കുമ്പോൾ\nഅറിയാൻ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: പ്രവാസി വായ്പ എടുക്കുമ്പോൾ അറിയാൻ എന്തൊക്കെയാണ്?'), ('V', 'V', 'അനൂ, ആദ്യത്തേത് തിരിച്ചുവന്ന് രണ്ട് വർഷം കഴിഞ്ഞിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ് പറയാനുള്ളത്?'), ('V', 'wide', 'ബാങ്ക് വഴിയാണ് ലോൺ അനുവദിക്കുന്നത്.'), ('V', 'V', 'കൃത്യമായി തിരിച്ചടച്ചാൽ പലിശയിളവ് ലഭിക്കും.'), ('A', 'wide', 'ഇത് ഗൾഫിൽ നിന്നെത്തുന്ന കൂട്ടുകാരന് അയച്ചുകൊടുക്കാം.')],
 'പ്രവാസി വായ്പകൾക്ക്\nബാങ്ക് വ്യവസ്ഥകൾ ബാധകം', topics.CTAS['nri'][1], theme='tip',
 cap_ml='പ്രവാസി വായ്പ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? നോർക്ക സ്കീമുകളെക്കുറിച്ച് അറിയൂ.',
 cap_en='3 things to know when taking a returnee loan. Important tips for Keralites starting fresh after Gulf return.',
 cap_mg='3 karyam: Pravasi loan edukkuppoal ariyaan. Important tips for Gulf returnees taking loans. Send this to your brother in the Gulf.')

