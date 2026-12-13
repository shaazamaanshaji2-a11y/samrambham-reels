# shop: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd008', 'home_baker', 'B', 'home', 'കടവിളക്ക് ഓൺലൈൻ ഷോപ്പ് വേണോ? ഉത്തരം', [('A', 'wide', 'അരുണേ, ഇൻസ്റ്റാഗ്രാം പോസ്റ്റ് ചെയ്താൽ മതിയോ എന്ന് ചോദിക്കുന്നവർ ധാരാളം ഉണ്ട്.'), ('V', 'V', 'സ്നേഹേ, എന്നാൽ അവിടെ നിങ്ങളുടെ ഇൻബോക്സ് തന്നെ കൗണ്ടർ പോലെ പ്രവർത്തിക്കുന്നു.'), ('A', 'A', 'ഓർഡർ വിശദാംശങ്ങൾ, ലോക്കേഷൻ, പേയ്മെന്റ് സ്റ്റാറ്റസ് എന്നിവ ഓർഗനൈസ് ചെയ്യാൻ വെബ്സൈറ്റ് ഉപയോഗിക്കാം.'), ('V', 'wide', 'ഇൻബോക്സ് മാത്രം കൗണ്ടർ ആക്കിയാൽ ഓർഡർ നഷ്ടപ്പെടാം.')],
 'ഓർഡർ മാനേജ് ചെയ്യാൻ\nവെബ്സൈറ്റ് നമുക്ക് വേണം', topics.CTAS['shop'][0], theme='faq',
 cap_ml='കടവിളക്കുകൾക്ക് ഓൺലൈൻ ഷോപ്പ് വേണോ? ഇൻസ്റ്റാഗ്രാം മാത്രം പോരാ. ഓർഡർ മാനേജ്മെന്റിന് വെബ്സൈറ്റിന്റെ പ്രാധാന്യം. നിങ്ങളുടെ കടവിളക്കിന് ഇപ്പോൾ ഓൺലൈൻ ഷോപ്പ് ഉണ്ടോ?',
 cap_en="Do home bakers need an online shop? Instagram alone isn't enough. Importance of a website for order management. Do you have an online shop for your bakery now?",
 cap_mg='Home bakersku online shop venamo? Instagram alone illa. Order management-ku website important. Ningu bakery-kku online shop undo?')

duo('spd009', 'boutique', 'A', 'shop', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേയിൽ കി.സീ.സി. വേണം', [('A', 'wide', 'സുരേഷേ, സൈറ്റിൽ പേയ്മെന്റ് ഫീച്ചർ വെക്കുമ്പോൾ കി.സീ.സി. പ്രക്രിയ ആവശ്യമാണ്.'), ('V', 'V', 'ബിനൂ, ബാങ്ക് അക്കൗണ്ട് വിശദാംശങ്ങൾ അപ്\u200cലോഡ് ചെയ്ത് ധാരാളം നൽകണം.'), ('A', 'A', 'ഇത് ക്ലിയർ ആകാൻ സമയം എടുക്കും, അത് വ്യക്തിഗതമായി വ്യത്യാസപ്പെടാം.'), ('V', 'wide', 'കി.സീ.സി. ക്ലിയർ ആകും വരെ ഡെമോ മോഡിൽ ടെസ്റ്റ് ചെയ്യാം.')],
 'പേയ്മെന്റ് ഓൺ ആകാൻ\nകി.സീ.സി. ക്ലിയർ ആകണം', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഓൺലൈൻ ഷോപ്പിൽ പേയ്മെന്റ് വെക്കുമ്പോൾ കി.സീ.സി. ആവശ്യമാണ്. ബാങ്ക് വിശദാംശങ്ങൾ നൽകണം. ഇത് ക്ലിയർ ആകാൻ സമയം എടുക്കും. നിങ്ങൾക്ക് ഇത് ക്ലിയർ ആയി否?',
 cap_en='KYC is needed for payment gateways in online shops. Bank details must be submitted. It takes time to clear. Has your KYC been cleared?',
 cap_mg='Online shop-il payment vechum polum KYC avashyam. Bank details nadukkanam. Clear aakan time edukkum. Ningu KYC clear ayilo?')

duo('spd011', 'handmade_seller', 'A', 'cafe', 'ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാനുള്ള ആദ്യ ഘട്ടം', [('A', 'wide', 'റോഷാ, പ്രോഡക്റ്റ് ഫോട്ടോകളും വിലാസങ്ങളും വേണം.'), ('V', 'V', 'ആൽവിനേ, ഇൻവെന്ററി ട്രാക്കിംഗും ഡെലിവറി പ്ലാനും തയ്യാറാക്കണം.'), ('A', 'A', 'റീട്ടർൺ പോളിസി ക്ലിയർ ആയിരിക്കണം.'), ('V', 'wide', 'ഇതെല്ലാം ക്ലിയർ ആകുമ്പോഴാണ് സൈറ്റ് ഡിസൈൻ തുടങ്ങുന്നത്.')],
 'ഫോട്ടോയും പ്ലാനും ക്ലിയർ\nആകണം ഡിസൈൻ മുൻപ്', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ ഫോട്ടോകളും ഇൻവെന്ററിയും വേണം. ഡെലിവറി പ്ലാനും റീട്ടർൺ പോളിസിയും ക്ലിയർ ആക്കണം. നിങ്ങൾക്ക് ഇതെല്ലാം തയ്യാറോ?',
 cap_en='To start an online shop, you need photos and inventory. Clear delivery plan and return policy. Are these ready for you?',
 cap_mg='Online shop thudangaan photos-um inventory-um venam. Delivery plan-um return policy-um clear aakanam. Ningu ithellam thayaro?')

duo('spd012', 'nri_seller', 'B', 'gulfoffice', 'ഇത് ഒരു സി.ആർ.എം. കഥയല്ല', [('A', 'wide', 'ആസിഫേ, കണ്ണൂരിലെ ഒരു കടവിളക്ക് ഓൺലൈൻ ഷോപ്പ് തുടങ്ങി.'), ('V', 'V', 'ഷഹാനേ, ഇൻബോക്സിൽ ഓർഡറുകൾ കോൺഫ്യൂസ് ആയി.'), ('A', 'A', 'ഒരു ലോജിൻ ഡാഷ്ബോർഡ് വെച്ചപ്പോൾ എല്ലാം ക്ലിയർ ആയി.'), ('V', 'wide', 'ഓർഡർ സ്റ്റാറ്റസ് ഓരോ ഉപയോക്താവിനും അറിയാം.')],
 'ഓർഡർ സ്റ്റാറ്റസ് ഓരോ\nഉപയോക്താവിനും അറിയാം', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഒരു കടവിളക്കിന്റെ ഓൺലൈൻ ഷോപ്പ് കഥ. ഇൻബോക്സ് കോൺഫ്യൂഷൻ പരിഹരിക്കാൻ ഡാഷ്ബോർഡ്. നിങ്ങളുടെ ബിസിനസിനും ഇത് വേണോ?',
 cap_en="Story of a bakery's online shop. Dashboard to fix inbox confusion. Do you need this for your business?",
 cap_mg='Oru bakery-ku online shop kathu. Inbox confusion pariharikkkan dashboard. Ningu business-kkum ithu venamo?')

duo('spd013', 'handmade_seller', 'A', 'teashop', 'ഓൺലൈൻ ഷോപ്പ് കൂട്ടി നോക്കൂ', [('A', 'wide', 'വിഷ്ണൂ, നിങ്ങളുടെ സൈറ്റിൽ ഓർഡർ വന്നാൽ എന്തുചെയ്യും?'), ('V', 'V', 'അനൂ, ഡെലിവറി ബോയ്ഡ് കോൺടാക്റ്റ് എങ്ങനെ നൽകും?'), ('A', 'A', 'സ്റ്റോക്ക് നൽകുമ്പോൾ അത് ഓട്ടോമാറ്റിക് ഡിക്ലെയർ ആകണം.'), ('V', 'wide', 'ഇത് ക്ലിയർ ആക്കിയാൽ കസ്റ്റമർ സെർവീസ് മികച്ചതാകും.')],
 'ഓർഡർ സ്റ്റാറ്റസ് ക്ലിയർ\nആക്കിയാൽ സെർവീസ് മികച്ചത്', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ഷോപ്പിൽ ഓർഡർ വന്നാൽ എന്തുചെയ്യും? ഡെലിവറി കോൺടാക്റ്റ് നൽകാൻ വേണം. സ്റ്റോക്ക് ഓട്ടോമാറ്റിക് ഡിക്ലെയർ ആകണം. നിങ്ങൾക്ക് ഇത് ക്ലിയറോ?',
 cap_en='What to do when an order comes on online shop? Need to give delivery contact. Stock should auto-declare. Is this clear for you?',
 cap_mg='Online shop-il order vannal enthu cheyyum? Delivery contact nadukkanam. Stock auto-declare aakanam. Ningu ithu clear-o?')
