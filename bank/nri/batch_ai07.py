# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrt019', 'nri_investing', 'A', 'home', '3 കാര്യം: പ്രവാസി നാട്ടിൽ ഇൻവെസ്റ്റ്\nചെയ്യുമ്പോൾ', [('A', 'wide', 'അരുണേ, പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ ഇൻവെസ്റ്റ് ചെയ്യാമോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും ചെയ്യാം, എന്നാൽ ഫെമ ചട്ടങ്ങൾ കൃത്യമായി പാലിക്കണം.'), ('A', 'A', 'എന്തൊക്കെ കാര്യങ്ങളാണ് പ്രധാനമായും ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ഓഹരികൾ നൽകി മുപ്പത് ദിവസത്തിനകം എഫ് സി ജി പി ആർ സമർപ്പിക്കണം.'), ('V', 'V', 'ഓഹരികൾ കൈമാറ്റം ചെയ്താൽ അറുപത് ദിവസത്തിനകം എഫ് സി ടി ആർ എസ് നൽകണം.'), ('A', 'A', 'മറ്റേതെങ്കിലും റിട്ടേൺ സമർപ്പിക്കേണ്ടതുണ്ടോ?'), ('V', 'wide', 'എഫ് എൽ എ റിട്ടേൺ ജൂലൈ പതിനഞ്ചിനകം സമർപ്പിക്കേണ്ടതാണ്.'), ('A', 'wide', 'ഈ വിവരം വിദേശത്ത് ബിസിനസ് ചെയ്യുന്ന പ്രവാസി സഹോദരന് അയച്ചു കൊടുക്കാം.')],
 'ഫെമ ചട്ടങ്ങൾ അറിഞ്ഞ്\nനാട്ടിൽ ഇൻവെസ്റ്റ് ചെയ്യുക', topics.CTAS['nri'][0], theme='tip',
 cap_ml='പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ ഇൻവെസ്റ്റ് ചെയ്യുമ്പോൾ ഫെമ ചട്ടങ്ങളും റിട്ടേണുകളും നിർബന്ധമായും പാലിക്കണം. ഈ വിവരം വിദേശത്ത് ബിസിനസ് ചെയ്യുന്ന സഹോദരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important FEMA rules and return timelines for NRIs investing in businesses back home. Send this to your brother abroad.',
 cap_mg='Pravasiyayi nattil business-il invest cheyyumbol FEMA chattangalum return-ukalum nirbandhamayum palikkanam. Indu ivaram videshath business cheyyuna sahodaranu ayachu kodukkoo.')

