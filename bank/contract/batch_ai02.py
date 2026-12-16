# contract: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd002', 'client_deal', 'B', 'office', 'വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി\nകണക്കാക്കുമോ?', [('A', 'wide', 'രാഹുലേ, വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി കണക്കാക്കുമോ?'), ('V', 'V', 'നേഹേ, ചാറ്റ് തെളിവാണ്, പക്ഷേ ഒപ്പിട്ട കരാർ ശക്തമാണ്.'), ('A', 'A', 'ഒപ്പ് ഇല്ലാതെ പേയ്\u200cമെന്റ് പ്രശ്നമുണ്ടെങ്കിൽ?'), ('V', 'wide', 'പേയ്\u200cമെന്റ് വൈകിയാൽ, തെളിവ് കുറവായിരിക്കും.'), ('V', 'V', 'സ്റ്റാമ്പ് ഇല്ലാത്ത കരാർ സാധുവാണെങ്കിലും, തെളിവ് കുറവായേക്കാം.'), ('A', 'wide', 'ഇനി കരാർ ഒപ്പിടാൻ തുടങ്ങാം.')],
 'കരാർ ഒപ്പിടാതെ ബിസിനസ് അപകടം\nചാറ്റ് മാത്രം മതി', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ബിസിനസ് കരാർ ഒപ്പിടൽ എങ്ങനെ? വാട്സ്ആപ്പ് ചാറ്റ് മതിയാണോ? നോക്കൂ. ഇതു സുഹൃത്തിനായി ഷെയർ ചെയ്യൂ',
 cap_en='Is a WhatsApp chat enough for a contract? Find out here. Share with a friend.',
 cap_mg='VaatSapp chat kararayi kanakka? Shariyaya info ithu. Share with friend.')

