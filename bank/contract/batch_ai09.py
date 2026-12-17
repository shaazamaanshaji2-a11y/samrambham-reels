# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctt020', 'staff_contract', 'B', 'teashop', '3 കാര്യം: വെണ്ടർ കരാറിൽ\nനിർബന്ധമായുള്ളത്', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: വെണ്ടർ കരാറിൽ നിർബന്ധമായുള്ളത്'), ('V', 'V', 'അനൂ, വിലയും സമയവും വ്യക്തമായി പറയണം.'), ('A', 'A', 'മറ്റെന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ഗുണനിലവാരവും തർക്കപരിഹാരവും ചേർക്കണം.'), ('V', 'V', 'ഇൻവെസ്റ്റർമാർ ഇത് പരിശോധിക്കാറുണ്ട്.'), ('A', 'wide', 'ഇതൊക്കെ ഇനി കരാറിൽ ഉൾപ്പെടുത്താം.')],
 'വെണ്ടർ കരാർ\nശ്രദ്ധയോടെ തയ്യാറാക്കൂ', topics.CTAS['contract'][0], theme='tip',
 cap_ml='3 കാര്യം: വെണ്ടർ കരാറിൽ നിർബന്ധമായുള്ളത്. കേരളത്തിലെ ബിസിനസ് ഉടമകൾ അറിയേണ്ടത്. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാരിലേക്ക് എത്തിക്കൂ.',
 cap_en='3 things: Must have in vendor contract. What Kerala business owners should know. Share this with your friends.',
 cap_mg='3 karyam: Vendor contract-il nirbandhamayullathu. Kerala business owners ariyanullathu. Ee vivaram koottukarilekk ethikko.')

