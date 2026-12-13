# dash: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd013', 'multi_branch', 'A', 'hotellobby', 'ഒരു സ്ക്രീനിൽ എല്ലാ ബ്രാഞ്ചുകളും', [('A', 'wide', 'ജെയ്സൺ, തിരുവനന്തപുരം, കൊച്ചി, കോഴ്\u200cക്കോട്... ഓരോ ബ്രാഞ്ചിന്റെ കണക്കും വേർതിരിഞ്ഞിരിക്കുന്നു.'), ('V', 'V', 'നീതൂ, എങ്ങനെ ഒന്നിപ്പിക്കാൻ? ഡാഷ്ബോർഡ് വച്ച്.'), ('A', 'A', 'ഓരോ ബ്രാഞ്ചിന്റെയും ഡാറ്റ ഒരു സ്ക്രീനിൽ കാണാം.'), ('V', 'wide', 'ആയതിനായ് ഡാറ്റ സിങ്ക് ചെയ്യാൻ സിസ്റ്റം വേണം.')],
 'ഒരു സ്ക്രീൻ\nഎല്ലാ ബ്രാഞ്ചുകളും', topics.CTAS['dash'][0], theme='crm',
 cap_ml='ബ്രാഞ്ച് ബിസിനസുകളിൽ ഡാഷ്ബോർഡ് അത്യാവശ്യം. ഒരു സ്ക്രീനിൽ എല്ലാ ബ്രാഞ്ചുകളുടെയും കണക്ക് കാണാം. നിങ്ങളുടെ ബ്രാഞ്ചുകൾ എങ്ങനെ കണക്കിക്കൊണ്ടിരിക്കുന്നു?',
 cap_en='Dashboards are essential for branch businesses. See all branches on one screen. How do you track your branches?',
 cap_mg='Branch business-ukku dashboard athyavashyam. Oru screen-il ella branch-ude kaanakkum kanum. Ninge branches engane kanakkikkondirikku?')

duo('dbd014', 'restaurant', 'A', 'canteen', 'മെനു വിറ്റഴ്ച ഡാഷ്ബോർഡിൽ കാണാം?', [('A', 'wide', 'അമലേ, ഏത് മെനു ആണ് ഏറ്റവും വിറ്റത്? കണക്കിൽ നിന്ന് നോക്കണം.'), ('V', 'V', 'ആതിരേ, ഡാഷ്ബോർഡിൽ അത് കാണാം. എങ്ങനെ? POS സിസ്റ്റത്തിൽ നിന്ന് ഡാറ്റ എടുക്കുന്നു.'), ('A', 'A', 'ഓരോ വേഴ്സിലെയും വിൽപ്പന, നഷ്ടം, ലാഭം ഒന്നിപ്പിച്ചിരിക്കുന്നു.'), ('V', 'wide', 'നിങ്ങൾക്ക് നോക്കേണ്ടത് സ്ക്രീൻ മാത്രം തന്നെ.')],
 'എന്താണ് വിറ്റത്?\nസ്ക്രീനിൽ കാണാം', topics.CTAS['dash'][0], theme='faq',
 cap_ml='റസ്റ്റോറന്റിൽ ഡാഷ്ബോർഡ് വെച്ചാൽ മെനു വിറ്റഴ്ച എളുപ്പത്തിൽ കാണാം. ഇത് online shop-നും website-നും സഹായകരമാണ്. നിങ്ങളുടെ റസ്റ്റോറന്റിൽ ഡാഷ്ബോർഡ് ഉണ്ടോ?',
 cap_en='Dashboards help restaurants track menu sales easily. It helps online shops and websites too. Do you have a dashboard in your restaurant?',
 cap_mg='Restaurant-il dashboard vechaal menu sales elappathil kanum. Innu online shop, website-ukku sahaya karama. Ninge restaurant-il dashboard undo?')

duo('dbd016', 'trader', 'B', 'teashop', 'ബ്രോക്കർമാർക്ക് ഡാഷ്ബോർഡ് അത്യാവശ്യം', [('A', 'wide', 'വിഷ്ണൂ, ഇൻവോയ്സ്, വേതനം, പകർപ്പ്... എല്ലാം കൈകളിൽ.'), ('V', 'V', 'അനൂ, ഡാഷ്ബോർഡ് വെച്ചാൽ എല്ലാം ഒന്നിപ്പിക്കാം.'), ('A', 'A', 'ഓരോ ദിവസവും അപ്\u200cഡേറ്റഡ് ഡാറ്റ കാണാം.'), ('V', 'wide', 'നിങ്ങൾക്ക് തീരുമാനം എടുക്കാൻ സഹായകരം.')],
 'ഡാറ്റ ഒന്നിപ്പിക്കുക\nതീരുമാനം എടുക്കുക', topics.CTAS['dash'][0], theme='new',
 cap_ml='ബ്രോക്കർമാർക്ക് ഡാഷ്ബോർഡ് അത്യാവശ്യം. ഇത് ഇൻവോയ്സ്, വേതനം, പകർപ്പ് എന്നിവ സംയോജിപ്പിക്കുന്നു. നിങ്ങളുടെ ബിസിനസിൽ ഡാഷ്ബോർഡ് ഉണ്ടോ?',
 cap_en='Dashboards are essential for brokers. It combines invoices, salaries, and transfers. Do you have a dashboard in your business?',
 cap_mg='Broker-ukku dashboard athyavashyam. Innu invoice, salary, transfer join cheyyunnu. Ninge business-il dashboard undo?')

duo('dbt017', 'sales_team', 'A', 'classroom', '3 കാര്യം: ഡാഷ്ബോർഡ് തയ്യാറാക്കുമ്പോൾ', [('A', 'wide', 'ആദർശേ, 1. ഡാറ്റ എവിടെയാണ്? 2. എന്ത് കാണണം? 3. ആരാ കാണേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ഇത് എല്ലാം വ്യക്തമാക്കണം.'), ('A', 'A', 'ഡാറ്റ സിസ്റ്റത്തിൽ നിന്ന് ഡാഷ്ബോർഡിലേക്ക് വേണം.'), ('V', 'wide', 'നിങ്ങൾക്ക് നോക്കേണ്ടത് സ്ക്രീൻ മാത്രം തന്നെ.')],
 'ഡാറ്റ വ്യക്തം\nസ്ക്രീൻ വ്യക്തം', topics.CTAS['dash'][0], theme='tip',
 cap_ml='ഡാഷ്ബോർഡ് തയ്യാറാക്കുമ്പോൾ 3 കാര്യങ്ങൾ ആവശ്യം. ഇത് online shop-നും website-നും സഹായകരമാണ്. നിങ്ങൾക്ക് ഡാഷ്ബോർഡ് വേണോ?',
 cap_en='3 things needed to build a dashboard. It helps online shops and websites. Do you need a dashboard?',
 cap_mg='Dashboard tayyarakkum 3 karyam avashyam. Innu online shop, website-ukku sahaya karama. Ninge dashboard venumo?')

