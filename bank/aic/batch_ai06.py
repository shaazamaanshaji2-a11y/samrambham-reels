# aic: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd027', 'creator_business', 'B', 'home', 'എഐ കൊണ്ട് ദിവസവും പോസ്റ്റ് എങ്ങനെ?', [('A', 'wide', 'അരുണേ, എല്ലാ ദിവസവും കണ്ടന്റ് പോസ്റ്റ് ചെയ്യാൻ സമയം കിട്ടുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, ഐഡിയ മുതൽ ഷെഡ്യൂൾ വരെ ചെയ്യാൻ എഐ പോസ്റ്റിംഗ് സിസ്റ്റം സഹായിക്കും.'), ('A', 'A', 'എന്നാൽ എന്തൊക്കെ പോസ്റ്റ് ചെയ്യണമെന്ന് നമ്മൾ റൂൾസ് നൽകണം.'), ('V', 'wide', 'ക്വാളിറ്റി ചെക്ക് ചെയ്താൽ പേജ് എന്നും ആക്ടീവ് ആയിരിക്കും.')],
 'സ്ഥിരമായി പോസ്റ്റ് ചെയ്യാൻ\nഎഐ ഓട്ടോമേഷൻ വഴി കണ്ടെത്തൂ.', topics.CTAS['aic'][0], theme='new',
 cap_ml='സ്ഥിരമായി പോസ്റ്റുകൾ ഇടാൻ എഐ സിസ്റ്റം ഉപയോഗിക്കാം. കണ്ടന്റ് ഐഡിയകളും പോസ്റ്റിംഗും എളുപ്പമാകും. ഈ വിവരങ്ങൾ കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Maintain consistency on your page with AI content scheduling tools. Set the right rules and review posts easily. Send us a message to know more.',
 cap_mg='Sthiramaayi posts idaan AI system upayogikkaam. Content ideas-um posting-um eluppamaakum. Ee vivarangal kooduthal ariyaan message cheyyu.')

duo('acd030', 'busy_owner', 'B', 'gulfoffice', 'നാട്ടിലെ ബിസിനസ് പേജ് തനിയെ നടക്കുമോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ഷോപ്പ് പേജ് കൃത്യമായി നോക്കാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'ഷഹാനേ, എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ ഉണ്ടെങ്കിൽ പോസ്റ്റുകൾ ഷെഡ്യൂൾ ചെയ്യാം.'), ('A', 'A', 'പോസ്റ്റിന്റെ ക്വാളിറ്റി ഇടയ്ക്ക് പരിശോധിച്ച് ഉറപ്പാക്കണം.'), ('V', 'wide', 'ബിസിനസ് അനുസരിച്ച് ഓട്ടോമേഷൻ ഫീച്ചറുകൾ മാറ്റാം.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഈ പോസ്റ്റ് അയച്ചു കൊടുക്കൂ.', topics.CTAS['aic'][0], theme='faq',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ കടയുടെ സോഷ്യൽ മീഡിയ പോസ്റ്റുകൾ നിയന്ത്രിക്കാൻ എഐ സഹായിക്കും. കൃത്യമായ നിർദ്ദേശങ്ങൾ കൊടുക്കാൻ മറക്കരുത്. നാട്ടിൽ ബിസിനസ് നടത്തുന്ന ഗൾഫിലുള്ള സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Manage your store social media page easily from the Gulf using AI content tools. Quality control is key to keeping the brand clean. Send this to a friend in the Gulf.',
 cap_mg='Gulf-ilirunnu naattile kadayude social media posts niyanthrikkaan AI sahaayikkum. Krithyamaya nirdhesangal kodukkaan marakkaruthu. Naattil business nadathunna Gulf-ilulla suhruthinu ithu ayachu kodukkoo.')
