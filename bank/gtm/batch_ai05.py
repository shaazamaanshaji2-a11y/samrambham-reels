# gtm: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmt011', 'first_customers', 'A', 'office', '3 ഉപദേശം: ലോക്കൽ കടയുടെ GTM', [('A', 'wide', 'രാഹുലേ, GTM പ്ലാൻ: ലോക്കൽ കട തുടങ്ങുന്നു'), ('V', 'V', 'നേഹേ, 1. നിങ്ങളുടെ ആദ്യ ഉപഭോക്താവ് ഒരു പ്രദേശം അല്ലെങ്കിൽ ഒരു വിഭാഗം.'), ('A', 'A', 'അവർക്കു എന്താണ് ആവശ്യം?'), ('V', 'wide', '2. അവരെ എവിടെ കാണുന്നു? ഇൻസ്റ്റാഗ്രാം, വാട്സ്ആപ്പ്, ലൊക്കൽ മാർക്കറ്റ്.'), ('V', 'V', '3. ഒരു ചാനൽ മാത്രം പരീക്ഷിച്ച്, ഫലങ്ങൾ ട്രാക്ക് ചെയ്യൂ.'), ('A', 'wide', 'ഇപ്പോൾ നടപ്പിലാക്കി, ആദ്യ വിൽപ്പന ലക്ഷ്യമാക്കാം.')],
 'ഒറ്റ ചാനൽ, വേഗം ഫലങ്ങൾ\nട്രാക്ക് ചെയ്യൂ, മെച്ചപ്പെടുത്തൂ', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='ലൈസൻസ്, GST, കേരളത്തിൽ ലോക്കൽ കടയ്ക്ക് GTM പ്ലാൻ ആവശ്യമാണ്. മൂന്ന് പ്രധാന ഉപദേശങ്ങളോടെ തുടങ്ങൂ. നിങ്ങളുടെ കടയ്ക്ക് ഇത് സഹായകരമോ?',
 cap_en='License, GST and a GTM plan are essential for a local shop in Kerala. Start with these three key tips. Is this helpful for your shop?',
 cap_mg='License, GST, Kerala local shop GTM plan venam. Moonu key tips start cheyyuka. Ningalude shopinu helpful ano?')

