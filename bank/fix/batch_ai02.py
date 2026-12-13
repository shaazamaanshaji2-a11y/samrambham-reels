# fix: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fxd008', 'slow_website', 'B', 'cafe', 'വെബ്സൈറ്റ് 1 മിനിറ്റ് കൊണ്ട് തുറക്കണോ?', [('A', 'wide', 'റോഷാ, വെബ്സൈറ്റ് തുറക്കാൻ എടുക്കുന്ന സമയം ഉപഭോക്താവിന് വലിയ പ്രശ്നമാണ്.'), ('V', 'V', 'ആൽവിനേ, അത് എങ്ങനെ പരിശോധിക്കാം?'), ('A', 'A', 'ഗൂഗിൾ പേജ്സ്പീഡ് ഇൻസൈറ്റ്സ് ഉപയോഗിച്ച് മൊബൈൽ ഡാറ്റയിൽ പരിശോധിക്കാം.'), ('V', 'wide', 'വേഗത കുറഞ്ഞാൽ ഉപഭോക്താക്കൾ മറ്റുടേതിലേക്ക് പോകും.')],
 'വേഗത നോക്കുക\nഉപഭോക്താവിനെ നിലനിർത്തുക', topics.CTAS['fix'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റിന്റെ വേഗത പരിശോധിക്കുക. മൊബൈൽ ഡാറ്റയിൽ എടുക്കുന്ന സമയം ശ്രദ്ധിക്കുക. നിങ്ങളുടെ വെബ്സൈറ്റിന്റെ വേഗത എത്ര?',
 cap_en='Check your website speed. Focus on mobile data load times. How fast is your site?',
 cap_mg='Websaitye speed check cheyyunnu. Mobile data load time parichha. Ninge websaitye speed entha?')

duo('fxt014', 'nobody_updates', 'A', 'classroom', '3 കാര്യം: സോഫ്റ്റ്\u200cവെയർ അപ്\u200cഡേറ്റ്', [('A', 'wide', 'ആദർശേ, സോഫ്റ്റ്\u200cവെയർ അപ്\u200cഡേറ്റ് ചെയ്യാത്തത് ബിസിനസിന് അപകടമാണ്.'), ('V', 'V', 'നിമ്മീ, ഏതെല്ലാം വിവരങ്ങൾ പരിശോധിക്കണം?'), ('A', 'A', 'പ്ലഗിനുകളുടെയും തീംസിന്റെയും ജാതകാലം നോക്കുക.'), ('V', 'wide', 'അപ്\u200cഡേറ്റ് ഇല്ലാതെ സുരക്ഷ ഇല്ല.')],
 'അപ്\u200cഡേറ്റ് ചെയ്യുക\nസുരക്ഷ പാലിക്കുക', topics.CTAS['fix'][0], theme='tip',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ അപ്\u200cഡേറ്റുകൾ പരിശോധിക്കുക. പ്ലഗിനുകളുടെ ജാതകാലം നോക്കുക. നിങ്ങളുടെ സോഫ്റ്റ്\u200cവെയർ അപ്\u200cഡേറ്റഡാണോ?',
 cap_en='Check software updates. Look at plugin versions. Is your software updated?',
 cap_mg='Software updates check cheyyu. Plugin versions nookuk. Ninge software updated aano?')

