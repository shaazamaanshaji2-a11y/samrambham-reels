# bill: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld003', 'freelancer', 'A', 'home', 'ഓട്ടോമാറ്റിക് റീസിപ്റ്റ് വേണോ?', [('A', 'wide', 'അരുണേ, പണം വന്ന ശേഷം റീസിപ്റ്റ് അയയ്\u200cയുന്നത് മറക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, അത് ക്ലയന്റിന്റെ വിശ്വാസം കുറയ്ക്കും.'), ('A', 'A', 'ഓട്ടോമാറ്റിക് റീസിപ്റ്റ് സിസ്റ്റത്തിൽ പേയ്മെന്റ് കഴിയാകുമ്പോൾ തന്നെ അയയ്\u200cക്കും.'), ('V', 'wide', 'റീസിപ്റ്റ് ഓട്ടോമാറ്റിക് ആക്കി വിശ്വാസം കൂട്ടൂ.')],
 'ഓട്ടോമാറ്റിക് റീസിപ്റ്റ്\nവിശ്വാസം കൂട്ടും', topics.CTAS['bill'][0], theme='new',
 cap_ml='പേയ്മെന്റ് കഴിയുമ്പോൾ തന്നെ ഓട്ടോമാറ്റിക് റീസിപ്റ്റ് അയയ്ക്കുന്നത് ക്ലയന്റിന്റെ വിശ്വാസം കൂട്ടുന്നു. ഇത് എങ്ങനെ ചെയ്യാം? നിങ്ങളുടെ ക്ലയന്റുകൾക്ക് റീസിപ്റ്റ് കിട്ടുന്നുണ്ടോ?',
 cap_en='Sending automatic receipts instantly boosts client trust. How to set this up? Do your clients get receipts?',
 cap_mg='Payment kazhikkum polum automatic receipt ayikkunna client trustoothu kootuno. Ingane engane cheyyam? Ninge clients-ukalkku receipt kittunu-undo?')

duo('blt007', 'service_business', 'B', 'classroom', '3 കാര്യം: ഇൻവോയ്സ് ഫോർമാറ്റ്', [('A', 'wide', 'ആദർശേ, ഇൻവോയ്സിൽ ഏതെല്ലാം വിവരങ്ങൾ വേണം?'), ('V', 'V', 'നിമ്മീ, എന്താണ് പ്രധാനം?'), ('A', 'A', 'ജിഎസ്റ്റി ഐഡി, കസ്റ്റമർ ഡിറ്റേഴ്സ്, ഇനം വിവരങ്ങൾ എന്നിവ നൽകണം.'), ('V', 'wide', 'പൂർണ്ണമായ ഇൻവോയ്സ് ബിൽ ഓഫീസ് മതി.')],
 'പൂർണ്ണമായ ഇൻവോയ്സ്\nബിൽ ഓഫീസ് മതി', topics.CTAS['bill'][0], theme='tip',
 cap_ml='ഇൻവോയ്സിൽ ജിഎസ്റ്റി ഐഡി, കസ്റ്റമർ ഡിറ്റേഴ്സ്, ഇനം വിവരങ്ങൾ എന്നിവ ഉണ്ടായിരിക്കണം. ഇത് ബില്ലിംഗ് സോഫ്റ്റ്\u200cവേരിൽ എളുപ്പമാണ്. നിങ്ങളുടെ ഇൻവോയ്സിൽ ഇവ ഉണ്ടോ?',
 cap_en='Invoices should have GST ID, customer details, and item info. Billing software makes it easy. Do your invoices have these?',
 cap_mg='Invoice-il GST ID, customer details, item info undayirikkunna. Billing software-il ellappaano. Ninge invoice-il ivundo?')

