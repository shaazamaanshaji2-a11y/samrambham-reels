# shop: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd021', 'boutique', 'B', 'shop', 'സ്റ്റോക്ക് എഴുത്ത് നിർത്താൻ എങ്ങനെ?', [('A', 'wide', 'സുരേഷേ, ഓൺലൈൻ ഷോപ്പിൽ വെബ്സൈറ്റിൽ നിരക്കും സ്റ്റോക്കും മാറ്റാൻ വേല വിളിക്കേണ്ട.'), ('V', 'V', 'ബിനൂ, എന്നാൽ അത് എങ്ങനെ ചെയ്യും?'), ('A', 'A', 'വെബ്സൈറ്റിന്റെ ബാക്ക്എൻഡിൽ സ്റ്റോക്ക് അപ്ഡേറ്റ് ചെയ്താൽ തന്നെ എല്ലാ സ്ക്രീനിലും മാറും.'), ('V', 'wide', 'ഒരു ക്ലിക്കിൽ സ്റ്റോക്ക് മാനേജ് ചെയ്യൂ.')],
 'സ്റ്റോക്ക് കൺട്രോൾ ചെയ്യാൻ\nവെബ്സൈറ്റ് പഠിക്കൂ.', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുമ്പോൾ സ്റ്റോക്ക് മാനേജ്മെന്റ് വളരെ പ്രധാനമാണ്. വെബ്സൈറ്റിന്റെ ബാക്ക്എൻഡിൽ നിന്ന് സ്റ്റോക്ക് അപ്ഡേറ്റ് ചെയ്താൽ ഉപഭോക്താക്കൾക്ക് കൃത്യമായ വിവരം ലഭിക്കും. നിങ്ങളുടെ ബിസിനസിൽ ഇത് എങ്ങനെ പ്രയോജനപ്പെടുത്താം?',
 cap_en='Stock management is crucial when starting an online shop. Updating stock in the backend ensures customers see accurate info. How can you use this in your business?',
 cap_mg='Online shop thudangunnil stock management vazhi pradhana. Backend-il stock update cheyyunnil customer-ku correct info thariyum. Ninge business-il enthen use cheyyunne?')

duo('spd023', 'spices_export', 'B', 'office', 'മാർക്കറ്റ്\u200cപ്ലേസ് വേണോ സ്വന്തം സൈറ്റ്?', [('A', 'wide', 'രാഹുലേ, മാർക്കറ്റ്\u200cപ്ലേസിൽ ട്രാഫിക് ഉണ്ടെങ്കിലും നിയമങ്ങളും കമ്മീഷനും അവരുടേതാണ്.'), ('V', 'V', 'നേഹേ, സ്വന്തം സൈറ്റിൽ എന്ത് ഗുണം?'), ('A', 'A', 'സ്വന്തം സൈറ്റിൽ കസ്റ്റമർ ഡാറ്റയും ബ്രാൻഡും നിങ്ങളുടേതാണ്.'), ('V', 'wide', 'ദീർഘകാല ബ്രാൻഡിംഗിന് സ്വന്തം സൈറ്റ് നല്ലത്.')],
 'ബ്രാൻഡ് നിങ്ങളുടേതാകണം\nസ്വന്തം സൈറ്റ് വേണം.', topics.CTAS['shop'][0], theme='new',
 cap_ml='മാർക്കറ്റ്\u200cപ്ലേസ് ഒരു കയറാൻ ആരംഭിക്കാൻ നല്ലതാണ്, പക്ഷേ ദീർഘകാല നിലനിൽപ്പിന് സ്വന്തം വെബ്സൈറ്റ് പ്രധാനമാണ്. സ്വന്തം സൈറ്റിൽ നിങ്ങൾക്ക് കസ്റ്റമർ ഡാറ്റ നിയന്ത്രിക്കാം. നിങ്ങൾ ഏത് മാർഗ്ഗമാണ് തിരഞ്ഞെടുത്തത്?',
 cap_en='Marketplaces are good for starting, but own websites are key for long-term. You control customer data on your own site. Which path did you choose?',
 cap_mg='Marketplace start cheyuman nalla, long-term-ku own website vazhi pradhana. Own site-il customer data control cheyyam. Ninge which path?')

duo('spd024', 'handmade_seller', 'A', 'cafe', 'ഓർഡർ നോട്ടിഫിക്കേഷൻ എങ്ങനെ കിട്ടും?', [('A', 'wide', 'റോഷാ, ഓർഡർ വന്നാൽ ഉടൻ അറിയാൻ നോട്ടിഫിക്കേഷൻ സിസ്റ്റം വേണം.'), ('V', 'V', 'ആൽവിനേ, ഇത് എങ്ങനെ സെറ്റ് ചെയ്യും?'), ('A', 'A', 'വെബ്സൈറ്റിലെ അഡ്മിൻ പാനലിൽ ഇമെയിൽ അല്ലെങ്കിൽ എസ്.എം.എസ് അലർട്ട് ഓൺ ചെയ്യുക.'), ('V', 'wide', 'ഓർഡർ മിസ് സാധ്യത ഇല്ലാതാകും.')],
 'ഓർഡർ മിസ്സാകരുത്\nഅലർട്ട് ഓൺ ചെയ്യൂ.', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ഷോപ്പിൽ ഓർഡർ നോട്ടിഫിക്കേഷൻ വളരെ പ്രധാനമാണ്. അഡ്മിൻ പാനലിൽ ഇമെയിൽ അല്ലെങ്കിൽ എസ്.എം.എസ് അലർട്ട് ഓൺ ചെയ്താൽ ഓർഡർ മിസ്സാകില്ല. നിങ്ങളുടെ ഷോപ്പിൽ ഇത് സെറ്റ് ആയിട്ടുണ്ട്?',
 cap_en='Order notifications are vital for online shops. Enable email or SMS alerts in the admin panel to avoid missing orders. Is this set in your shop?',
 cap_mg='Online shop-il order notification vazhi pradhana. Admin panel-il email/SMS alert on cheyyunnil order miss avarkkilla. Ninge shop-il set aayirundoo?')

duo('spd026', 'boutique', 'A', 'shop', 'ഇത് കൂട്ടുകാരി പേടിസെൻ്റ് ചെയ്യൂ', [('A', 'wide', 'സുരേഷേ, ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ പേടിക്കുന്നവർക്ക് ഈ റീൽ വേണം.'), ('V', 'V', 'ബിനൂ, എന്താണ് പേടി?'), ('A', 'A', 'ആവശ്യമായ ഡോക്യുമെന്റുകളും സിസ്റ്റങ്ങളും സെറ്റ് ആക്കിയാൽ എളുപ്പമാണ്.'), ('V', 'wide', 'അറിവാണ് പേടിസെൻ്റ് ബ്രേക്ക് ചെയ്യാൻ.')],
 'ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ\nവേണ്ട ആളിനോട് അയയ്ക്കൂ.', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ സമ്മതം ഇല്ലാത്തവർക്ക് ഈ റീൽ സഹായകരമാണ്. ആവശ്യമായ സിസ്റ്റം സെറ്റ് ആക്കിയാൽ വെല്ലുവിളി കുറയുന്നു. നിങ്ങളുടെ കൂട്ടുകാരി ഓൺലൈൻ ബിസിനസ് തുടങ്ങാൻ ഉണ്ടോ?',
 cap_en='This reel helps those hesitant to start an online shop. Setting up the right system reduces challenges. Does your friend want to start an online business? Send it to them.',
 cap_mg='Online shop thudangunil petikunna varkku ee reel sahaya karanam. Right system set cheyyunnil challenge kurayunnu. Ninge friend online business thudangunil unno? Send it to them.')
