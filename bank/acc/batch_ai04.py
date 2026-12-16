# acc: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd009', 'freelancer_itr', 'A', 'home', 'ബെംഗളൂരു ഫ്രീലാൻസർ: ഐടിആർ ഫയൽ ചെയ്യാൻ\nഎന്തൊക്കെ ആവശ്യമാണ്?', [('A', 'wide', 'അരുണേ, ബെംഗളൂരു ഫ്രീലാൻസർ: ഐടിആർ ഫയൽ ചെയ്യാൻ എന്തൊക്കെ ആവശ്യമാണ്?'), ('V', 'V', 'സ്നേഹേ, ഫ്രീലാൻസ് വരുമാനം ഉള്ളാൽ ITR ഫയൽ ചെയ്യണം, പ്രൊഫഷണൽ ആയി.'), ('A', 'A', 'എന്ത് ഡോക്യുമെന്റുകൾ വേണം?'), ('V', 'wide', 'വരുമാന സർട്ടിഫിക്കറ്റ്, ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റ്, ഇൻവോയ്\u200cസ് എന്നിവ തയ്യാറാക്കുക.'), ('V', 'V', 'പുതിയ ഇൻകം‑ടാക്സ് ആക്റ്റ് പ്രകാരം, എല്ലാ വിവരങ്ങളും പോർട്ടലിൽ അപ്ലോഡ് ചെയ്യണം.'), ('A', 'wide', 'ഇപ്പോൾ തന്നെ ഡോക്യുമെന്റുകൾ ശേഖരിച്ച് അപ്ലോഡ് ചെയ്യും.')],
 'ഫ്രീലാൻസ് ITR നിർബന്ധം\nപത്രങ്ങൾ സമയത്ത് സമർപ്പിക്കുക', topics.CTAS['acc'][0], theme='faq',
 cap_ml='ഫ്രീലാൻസർമാർക്ക് ITR ഫയൽ ചെയ്യുന്നത് അനിവാര്യമാണ്. നിങ്ങളുടെ അറിവ് മറ്റുള്ളവരുമായി പങ്കിടൂ.',
 cap_en='Freelancers must file ITR. Share this knowledge with fellow freelancers.',
 cap_mg='Freelancers ITR file cheyyanam. Ee knowledge matesod share cheyyu.')
