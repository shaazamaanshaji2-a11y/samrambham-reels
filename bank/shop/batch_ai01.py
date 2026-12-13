# shop: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd005', 'nri_seller', 'B', 'gulfoffice', 'ഡെലിവറി എങ്ങനെ മാനേജ് ചെയ്തോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിൽ നിന്ന് കേരളത്തിലേക്ക് ഡെലിവറി മാനേജ് ചെയ്യാൻ എങ്ങനെ?'), ('V', 'V', 'ഷഹാനേ, പേഴ്സണൽ ഡെലിവറി സർവീസ് ഉപയോഗിക്കാമോ?'), ('A', 'A', 'ലോജിസ്റ്റിക്സ് പാർട്ട്ണർ തിരഞ്ഞെടുക്കുമ്പോൾ ട്രാക്കിംഗ്, തിരികെ നൽകൽ നയം പരിശോധിക്കണം.'), ('V', 'wide', 'ഡെലിവറി സമയം, പ്രദേശം അനുസരിച്ച് രീതി മാറ്റണം.')],
 'ലോജിസ്റ്റിക്സ് പ്ലാൻ\nക്ലിയർ ആക്കൂ.', topics.CTAS['shop'][0], theme='faq',
 cap_ml='എൻ.ആർ.ഐ സെല്ലർമാരെ, കേരളത്തിലേക്കുള്ള ഡെലിവറി മാനേജ്മെന്റിലെ പ്രധാന കാര്യങ്ങൾ ഇവയാണ്. ലോജിസ്റ്റിക്സ് പാർട്ട്ണർ തിരഞ്ഞെടുക്കുമ്പോൾ ട്രാക്കിംഗ്, റിട്ടേൺ നയം പരിശോധിക്കുക. നിങ്ങളുടെ ഡെലിവറി പ്ലാൻ എങ്ങനെയാണ്?',
 cap_en='NRI sellers, here are the key points in delivery management to Kerala. Check tracking and return policy when choosing a logistics partner. How is your delivery plan?',
 cap_mg='NRI sellermare, Keraaliukulla delivery management-ilde pradhan kaaryangal ivan. Logistics partner thirnedukkumbol tracking, return policy parishodikkuka. Ningalude delivery plan engane aane?')

duo('spt007', 'boutique', 'B', 'cafe', '3 കാര്യം: ഓൺലൈൻ ഷോപ്പ് മുമ്പ് ചോദിക്കൂ', [('A', 'wide', 'റോഷാ, ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുമ്പോൾ ഈ 3 കാര്യങ്ങൾ ചോദിക്കണം.'), ('V', 'V', 'ആൽവിനേ, ഏതൊക്കെ?'), ('A', 'A', 'ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ്, ഡേറ്റാ ബാക്കപ്പ് ഏത് കമ്പനിയാണ് മാനേജ് ചെയ്യുന്നത്?'), ('V', 'wide', 'ഇത് മനസ്സിലാക്കിയില്ലെങ്കിൽ പിന്നീട് പ്രശ്നങ്ങൾ ഉണ്ടാകും.')],
 'ചോദ്യം ചോദിക്കൂ\nപിന്നെ തുടങ്ങൂ.', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുന്നവർക്ക് ഈ 3 ചോദ്യങ്ങൾ അത്യാവശ്യമാണ്. ഹോസ്റ്റിംഗ്, മെയിന്റനൻസ്, ബാക്കപ്പ് ഏത് കമ്പനിയാണ് മാനേജ് ചെയ്യുന്നത് എന്ന് മനസ്സിലാക്കുക. നിങ്ങൾ ഇത് ചോദിച്ചിട്ടുണ്ടോ?',
 cap_en='These 3 questions are essential for those starting an online shop. Understand which company manages hosting, maintenance, and backup. Have you asked this?',
 cap_mg='Online shopp thudangunnarkku ee 3 chodangal athaavashyam. Hosting, maintenance, backup eth kompani aane manage cheyyunnu enna manssillaakuka. Ningal ith chodichittu unda?')

