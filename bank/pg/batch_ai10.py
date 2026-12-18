# pg: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd023', 'online_seller_pg', 'A', 'office', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ\nനിരസിക്കപ്പെടാൻ കാരണമെന്താണ്?', [('A', 'wide', 'രാഹുലേ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ നിരസിക്കപ്പെടാൻ കാരണമെന്താണ്?'), ('V', 'V', 'നേഹേ, ഗേറ്റ്\u200cവേ KYCയിൽ പേര്, PAN, ബാങ്ക് അക്കൗണ്ട് ഒത്തുചേരണം.'), ('A', 'A', 'എന്റെ ബിസിനസിന്റെ പേര്, PAN, ബാങ്ക് ഒന്നുമില്ലേ?'), ('V', 'wide', 'മിസ്മാച്ച് ആണെങ്കിൽ രജിസ്ട്രേഷൻ രേഖകളോ CIN ഇല്ലെങ്കിൽ നിരസിക്കും.'), ('V', 'V', 'വെബ്സൈറ്റ് ഇല്ലെങ്കിലും, വീഡിയോക്യു\u200cക്യു വഴി അപേക്ഷ പൂർത്തിയാക്കാം.'), ('A', 'wide', 'ഇപ്പോൾ എല്ലാ രേഖകളും ചൂണ്ടി വീണ്ടും അപേക്ഷിക്കും.')],
 'KYC പാലിക്കുക, നിരസനം ഒഴിവാക്കുക\nപേര്, PAN, ബാങ്ക് ഒത്തുചേരണം', topics.CTAS['pg'][0], theme='faq',
 cap_ml='ലൈസന്\u200dസ്, GST, FSSAI, ട്രേഡ്\u200cമാർക്ക്, ലോൺ, കേരള\nപേയ്മെന്റ് ഗേറ്റ്\u200cവേ KYC എളുപ്പമാക്കാൻ അറിയാമോ?',
 cap_en='License, GST, FSSAI, trademark, loan, Kerala\nDo you know how to simplify payment gateway KYC?',
 cap_mg='License, GST, FSSAI, trademark, loan, Kerala\nPayment gateway KYC easy aayi ariyamo?')

duo('pgt025', 'service_pro_pg', 'A', 'home', '3 കാര്യങ്ങൾ: പേയ്മെന്റ് ഗേറ്റ്\u200cവേ KYC\nഎങ്ങനെ?', [('A', 'wide', 'അരുണേ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ KYC സംബന്ധിച്ച് ചോദ്യം'), ('V', 'V', 'സ്നേഹേ, ആവശ്യമായ രേഖ: ഐഡി, വിലാസം, ബിസിനസ് ലൈസന്\u200dസ്, ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റ്.'), ('A', 'A', 'എന്റെ ബിസിനസ് പ്രൈവറ്റ് ലിമിറ്റഡ്, എന്തു കൂടേയ്ക്കണം?'), ('V', 'wide', 'CIN, കമ്പനി PAN, MOA, AOA, ബോർഡ് റെസല്യൂഷൻ എന്നിവ ചേർക്കണം.'), ('V', 'V', 'വീഡിയോ KYC ഉപയോഗിച്ച് സമയം ലാഭിക്കാം, പക്ഷേ പേര്, PAN, ബാങ്ക് ഒത്തുചേരണം.'), ('A', 'wide', 'ഇപ്പൊൾ എല്ലാം തയ്യാറാക്കി, അപേക്ഷ ചെയ്യും.')],
 'KYC രേഖകൾ പൂർത്തിയാക്കൂ\nപേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ സജ്ജം', topics.CTAS['pg'][0], theme='tip',
 cap_ml='ലൈസന്\u200dസ്, GST, FSSAI, ട്രേഡ്\u200cമാർക്ക്, ലോൺ, കേരള\nഈ ടിപ്പുകൾ നിങ്ങളുടെ ബിസിനസിന് ഉപകാരപ്പെടുമോ?',
 cap_en='License, GST, FSSAI, trademark, loan, Kerala\nWill these tips help your business?',
 cap_mg='License, GST, FSSAI, trademark, loan, Kerala\nIthu tipukal ningalude businessinu upakaramo?')

