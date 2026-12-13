# dash: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd002', 'multi_branch', 'B', 'office', 'ഏത് ബ്രാഞ്ചിന്റെ കണക്കാണ്\nഇന്ന് അധികം വന്നത്?', [('A', 'wide', 'രാഹുലേ, നാല് ബ്രാഞ്ചുകളിലെ കണക്ക് മൂന്നു ഫോണിൽ വേർതിരിഞ്ഞ് കിടക്കുന്നു.'), ('V', 'V', 'നേഹേ, ഒരു സ്ക്രീനിൽ എല്ലാ ബ്രാഞ്ചുകളും ഒന്നിച്ചു കാണണം.'), ('A', 'A', 'ഓരോ ബ്രാഞ്ചിലെ ഡാറ്റയും ഓട്ടോമാറ്റിക്കായി ഒന്നു ചേർത്ത് കാണിക്കും.'), ('V', 'wide', 'കാര്യം ഒന്ന്: കണക്ക് കൂട്ടാതെ താരതമ്യം ചെയ്യാം.')],
 'കേഴ്\u200cവ് കൂട്ടരുത്\nട്രൂത്ത് കാണിക്കട്ടെ', topics.CTAS['dash'][0], theme='crm',
 cap_ml='ബ്രാഞ്ച് കൂടുതലായാൽ കണക്ക് മuddled ആകും. ഡാഷ്ബോർഡ് എല്ലാ ബ്രാഞ്ചുകളുടെയും ഡാറ്റ ഒരു സ്ക്രീനിൽ ചേർക്കും. നിങ്ങളുടെ ബ്രാഞ്ചുകൾക്ക് ഇത് വേണോ?',
 cap_en='Multiple branches mean messy manual tracking. A dashboard consolidates data from all branches into one view. Do you have multiple locations?',
 cap_mg='Branch-akkuuthu aalin kaanakkum muddle aakum. Dashboard ellaa branch-akkeyum data oru screen-il cherakkanum. Neenga varuse irunna branch-akku entha?')

duo('dbd003', 'restaurant', 'B', 'cafe', 'ഏത് മെനൂ ആണ്\nഈ മാസം ഏറ്റവും വിറ്റത്?', [('A', 'wide', 'റോഷാ, ഓരോ ദിവസവും ഏത് മെനൂ കൂടുതൽ വിറ്റു എന്ന് ഓർമ്മയ്ക്കെന്ന് മാത്രം.'), ('V', 'V', 'ആൽവിനേ, അത് കൃത്യമായി എങ്ങനെ അറിയും?'), ('A', 'A', 'അർഡർ ഡാറ്റ അത്യാവശ്യം ഡാഷ്ബോർഡിൽ ഓട്ടോമാറ്റിക്കായി കാണിക്കും.'), ('V', 'wide', 'ഓർമ്മകളല്ല, ഡാറ്റയാണ് തീരുമാനങ്ങളെ നയിക്കേണ്ടത്.')],
 'ഓർമ്മ ഒഴികെ\nഡാറ്റ വിശ്വസിക്കൂ', topics.CTAS['dash'][0], theme='faq',
 cap_ml='റസ്റ്റ്റോണ്ടിൽ ഏത് മെനൂ കൂടുതൽ വിറ്റു എന്ന് അറിയുന്നത് വെറും ഓർമ്മയിലല്ല. ഡാഷ്ബോർഡ് അർഡർ ഡാറ്റ വിശകലനം ചെയ്ത് കാണിക്കും. നിങ്ങളുടെ റസ്റ്റ്റോണ്ടിൽ ഇത് ഉണ്ടോ?',
 cap_en="Knowing your best-selling dish shouldn't rely on memory. A dashboard analyzes order data to show trends. Do you track your menu sales?",
 cap_mg='Kaade-il entha menu kooduthu vitta entha ormya-il athu appam. Dashboard order data analyse cheyyunnu. Neenga varuse menu sales track cheyyunna?')

duo('dbd004', 'trader', 'A', 'shop', 'സ്റ്റോക്ക് തീർന്നാൽ\nഅറിയാൻ താമസിക്കരുത്', [('A', 'wide', 'സുരേഷേ, സ്റ്റോക്ക് തീർന്നിട്ട് അറിയുമ്പോഴേക്കും ഉപഭോക്താവിന് മറ്റുള്ളവരിൽ നിന്ന് വാങ്ങും.'), ('V', 'V', 'ബിനൂ, എങ്ങനെ മുൻകൂട്ടി അറിയാം?'), ('A', 'A', 'ഇൻവെന്ററി ഡാറ്റ ലോ ആക്ടിവേറ്റഡ് ആകുമ്പോൾ ഡാഷ്ബോർഡ് അലേർട്ട് ചെയ്യും.'), ('V', 'wide', 'താമസം കുറയ്ക്കാനാണ് ഡാറ്റ ഉപയോഗിക്കേണ്ടത്.')],
 'താമസം വിൽക്കരുത്\nഡാറ്റ വിൽക്കൂ', topics.CTAS['dash'][0], theme='new',
 cap_ml='സ്റ്റോക്ക് മാനേജ്മെന്റ് കൂടുതൽ കൃത്യമാക്കാൻ ഡാഷ്ബോർഡ് സഹായിക്കും. ലോ ഇൻവെന്ററി അലേർട്ട് ഫോണിൽ ലഭിക്കും. നിങ്ങളുടെ സ്റ്റോക്ക് മാനേജ്മെന്റ് എങ്ങനെയാണ്?',
 cap_en='Improve inventory management with real-time alerts. A dashboard notifies you when stock is low. How do you currently manage stock?',
 cap_mg='Stock management-a madaikkunna dashboard sahahiyakkum. Low inventory alert phone-il kittaam. Neenga varuse stock manage cheyyunna?')

duo('dbd005', 'sales_team', 'A', 'office', 'ഏത് സെയിൽസ് ഏജന്റ്\nഇന്ന് ഏറ്റവും നല്ലത്?', [('A', 'wide', 'രാഹുലേ, ഏതാണ് ഏറ്റവും കൂടുതൽ വിറ്റത് എന്ന് കണ്ടാൽ സീറ്റ് ഫോണിൽ ചോദിക്കണം.'), ('V', 'V', 'നേഹേ, അത് എങ്ങനെ ഓട്ടോമാറ്റിക്കായി ചെയ്യാം?'), ('A', 'A', 'സെയിൽസ് ഡാറ്റ ഓട്ടോമാറ്റിക്കായി ഡാഷ്ബോർഡിൽ ലൈവായി കാണിക്കും.'), ('V', 'wide', 'ട്രാൻസ്പാറൻസി ഡാറ്റയിലൂടെയാണ് വരുന്നത്.')],
 'ചോദ്യം ചോദിക്കരുത്\nഡാറ്റ കാണിക്കൂ', topics.CTAS['dash'][0], theme='crm',
 cap_ml='സെയിൽസ് ടീമിന്റെ പ്രകടനം ട്രാക്ക് ചെയ്യാൻ ഡാഷ്ബോർഡ് ഉപയോഗിക്കാം. ലൈവ് നമ്പറുകൾ ഒരു സ്ക്രീനിൽ. നിങ്ങളുടെ ടീം ട്രാക്കിംഗ് എങ്ങനെ?',
 cap_en="Track sales team performance easily. A dashboard displays live numbers on one screen. How do you track your team's sales?",
 cap_mg='Sales team performance-a track cheyya dashboard use cheyyam. Live numbers oru screen-il. Neenga varuse team-a entha?')

duo('dbt007', 'restaurant', 'B', 'cafe', '3 കാര്യം:\nഓരോ ദിവസവും നോക്കേണ്ടത്', [('A', 'wide', 'റോഷാ, ഓരോ ദിവസവും ഏത് 3 നമ്പറുകളാണ് നോക്കേണ്ടത്?'), ('V', 'V', 'ആൽവിനേ, അത് എന്താണ്?'), ('A', 'A', 'സെയിൽസ്, ഇൻവെന്ററി, കസ്റ്റമർ അക്ടിവിറ്റി - ഇവ മൂന്നും ഡാഷ്ബോർഡിൽ വേണം.'), ('V', 'wide', 'ഇവ മൂന്നും നോക്കിയാൽ ബിസിനസ്സിൽ നിയന്ത്രണം ഉണ്ടാകും.')],
 'നോക്കേണ്ടത്\nമൂന്ന് നമ്പർ മാത്രം', topics.CTAS['dash'][0], theme='tip',
 cap_ml='ഓരോ ദിവസവും നോക്കേണ്ട 3 പ്രധാന നമ്പറുകൾ: സെയിൽസ്, ഇൻവെന്ററി, കസ്റ്റമർ അക്ടിവിറ്റി. ഇവ ഡാഷ്ബോർഡിൽ ലഭിക്കും. നിങ്ങൾ നോക്കുന്നത് ഏതൊക്കെ?',
 cap_en='Check these 3 numbers daily: Sales, Inventory, Customer Activity. A dashboard makes this easy. Which ones do you check?',
 cap_mg='Oru avasam nokkanda 3 numbers: Sales, Inventory, Customer Activity. Dashboard-il entha kittaam. Neenga nokkanda entha?')

