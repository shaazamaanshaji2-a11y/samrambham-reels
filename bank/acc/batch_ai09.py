# acc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd018', 'notice_holder', 'B', 'office', 'വർഷങ്ങളായി മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ\nനൽകാൻ പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ ബിസിനസിന്റെ പഴയ കുറച്ചു ജിഎസ്ടി റിട്ടേണുകൾ മുടങ്ങിപ്പോയി.'), ('V', 'V', 'നേഹേ, മൂന്ന് വർഷത്തിൽ കൂടുതൽ പഴക്കമുള്ളവ ഇനി നൽകാൻ കഴിയില്ല.'), ('A', 'A', 'അയ്യോ, അപ്പോൾ പഴയ പോർട്ടലിൽ അത് ബ്ലോക്ക് ആയോ?'), ('V', 'wide', 'അതെ, കാലാവധി കഴിഞ്ഞ് മൂന്ന് വർഷം പൂർത്തിയായാൽ സിസ്റ്റം തടയും.'), ('V', 'V', 'അതുകൊണ്ട് ബാക്കിയുള്ളവ എത്രയും വേഗം ഫയൽ ചെയ്യുന്നതാണ് നല്ലത്.'), ('A', 'wide', 'ശരി, ഞാൻ അക്കൗണ്ട് പരിശോധിച്ച് ബാക്കിയുള്ളവ ശരിയാക്കാം.')],
 'ജിഎസ്ടി ബാക്കിലോഗ് മൂന്ന് വർഷം\nകഴിഞ്ഞാൽ സമർപ്പിക്കാനാകില്ല', topics.CTAS['acc'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ ജിഎസ്ടി റിട്ടേണുകൾ മുടങ്ങിയിട്ടുണ്ടോ? കാലാവധി കഴിഞ്ഞ് മൂന്ന് വർഷം പൂർത്തിയായാൽ പോർട്ടൽ അത് സമർപ്പിക്കാൻ അനുവദിക്കില്ല. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Pending GST returns cannot be filed after 3 years from their due date on the GST portal. Clear your pending returns promptly to avoid blocking. Comment below if you need help.',
 cap_mg='Ningalude GST returns mudangiyittundo? 3 varsham kazhinal portal athu block aakkum. Samshayangalkku comment cheyyoo.')

duo('act019', 'small_trader_acc', 'B', 'shop', '3 കാര്യം: സ്വന്തമായി ബിസിനസ് കണക്കുകൾ\nസൂക്ഷിക്കാൻ', [('A', 'wide', 'സുരേഷേ, ചെറിയ ബിസിനസിന് അക്കൗണ്ടന്റ് ഇല്ലാതെ കണക്ക് സൂക്ഷിക്കാൻ വഴിയുണ്ടോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും ഉണ്ട്, മൂന്ന് പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ മതി.'), ('V', 'V', 'ഒന്നാമതായി, എല്ലാ വരവ് ചെലവ് ബില്ലുകളും തീയതി അനുസരിച്ച് സൂക്ഷിക്കുക.'), ('V', 'wide', 'രണ്ടാമതായി, ബിസിനസ് ബാങ്ക് അക്കൗണ്ടും വ്യക്തിഗത അക്കൗണ്ടും വേർതിരിക്കുക.'), ('V', 'V', 'മൂന്നാമതായി, മാസം തോറും സ്റ്റോക്കും കണക്കുകളും ഒത്തുനോക്കുക.'), ('A', 'wide', 'ഈ രീതികൾ ഇന്ന് മുതൽ തന്നെ ഞാൻ ചെയ്തു തുടങ്ങാം.')],
 'കൃത്യമായ വരവുചെലവ് കണക്ക്\nബിസിനസ് വളർച്ചയ്ക്ക് പ്രധാനം', topics.CTAS['acc'][1], theme='tip',
 cap_ml='ചെറുകിട ബിസിനസ് ഉടമകൾക്ക് അക്കൗണ്ടന്റ് ഇല്ലാതെ തന്നെ ബാങ്ക് അക്കൗണ്ടും ബില്ലുകളും കൃത്യമായി കൈകാര്യം ചെയ്യാം. അക്കൗണ്ടിംഗ് രീതികളെക്കുറിച്ച് അറിയാൻ കമന്റ് ചെയ്യുക. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ?',
 cap_en='Small business owners can manage accounts effectively by separating business banking and keeping organized bill records. Proper tracking helps in seamless audit and tax filing. Do you track your accounts daily?',
 cap_mg='Cherukida business udamakalkku accountant illathe thanne kanakkukal sookshikkam. Billukalum bank accountum krithyamayi maintain cheyyaam. Ningalude doubts chodikkoo?')

