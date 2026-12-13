# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd024', 'restaurant', 'A', 'cafe', 'എല്ലാ ദിവസവും റീൽ ഇടാൻ സമയം ഇല്ലേ?', [('A', 'wide', 'റോഷാ, തിരക്കിനിടയിൽ സോഷ്യൽ മീഡിയ നോക്കാൻ പറ്റാറില്ല.'), ('V', 'V', 'ആൽവിനേ, എങ്കിലും പേജ് ആക്ടീവ് ആയി നിർത്തേണ്ടതുണ്ട്.'), ('A', 'A', 'പഴയ പോസ്റ്റുകൾ കൃത്യമായി പ്ലാൻ ചെയ്തു വെക്കാം.'), ('V', 'wide', 'ഓട്ടോമേഷൻ ടൂളുകൾ വഴി പോസ്റ്റുകൾ ഷെഡ്യൂൾ ചെയ്യാം.')],
 'സമയം ലാഭിക്കാൻ\nപ്ലാനിങ് അത്യാവശ്യം.', topics.CTAS['insta'][0], theme='faq',
 cap_ml='എല്ലാ ദിവസവും റീൽസ് ഇടാൻ സമയം കിട്ടാത്തവർക്കായി. കൃത്യമായ പ്ലാനിങ് എങ്ങനെ സഹായിക്കും. നിങ്ങളുടെ രീതി എന്താണ്?',
 cap_en='No time to post reels every day? How planning and scheduling helps. How do you manage your content?',
 cap_mg='Ella divasavum reel idaan samayam illaenkil enthu cheyyum? Scheduling upayogichu time save cheyyu. Ningal engane plan cheyyാറുണ്ട്?')
