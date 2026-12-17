# pg: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd018', 'new_company_pg', 'A', 'office', 'കമ്പനിക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ\nതള്ളിയോ?', [('A', 'wide', 'രാഹുലേ, പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷിച്ചിട്ട് റിജക്ട് ആയി.'), ('V', 'V', 'നേഹേ, കമ്പനി പാന്നും ബാങ്ക് അക്കൗണ്ട് പേരും തമ്മിൽ മാറ്റം ഉണ്ടോ എന്ന് നോക്കിയോ?'), ('A', 'A', 'പേര് ചെറിയൊരു സ്പെല്ലിംഗ് മാറ്റമേ ഉള്ളൂ.'), ('V', 'wide', 'പാന്, ബാങ്ക്, രജിസ്ട്രേഷൻ എന്നിവയിൽ പേര് ഒന്നുപോലെ ആയിരിക്കണം.'), ('V', 'V', 'കൂടെ എംഒഎ, എഒഎ, ബോർഡ് റെസല്യൂഷൻ എന്നിവയും കൃത്യമായി കൊടുക്കണം.'), ('A', 'wide', 'എന്നാൽ രേഖകളിലെ പേര് തിരുത്തി വീണ്ടും അപേക്ഷിക്കാം.')],
 'കമ്പനി പേര് എല്ലാ രേഖയിലും\nഒന്നുപോലെ സൂക്ഷിക്കുക', topics.CTAS['pg'][0], theme='faq',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ലഭിക്കാൻ കൃത്യമായ കെവൈസി രേഖകൾ വേണം. പാൻ, ബാങ്ക് അക്കൗണ്ട്, രജിസ്ട്രേഷൻ എന്നിവയിലെ പേര് ഒരുപോലെ ആയിരിക്കണം. ഓൺലൈൻ ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn why payment gateway applications get rejected for private limited companies. KYC documents like PAN, bank details, MOA and AOA must match properly. Send this to friends running an online business.',
 cap_mg='Private limited company payment gateway application reject aayaal enthu cheyyam? PAN, Bank account, MOA and AOA records match aakanam. Online business thudangunna koottukaarkku ithu ayachu kodukkoo.')

duo('pgd019', 'online_seller_pg', 'A', 'shop', 'യുപിഐ ലിങ്കും ഗേറ്റ്\u200cവേയും തമ്മിൽ\nവ്യത്യാസമുണ്ടോ?', [('A', 'wide', 'സുരേഷേ, കസ്റ്റമർക്ക് യുപിഐ ലിങ്ക് അയക്കുന്നതും പേയ്മെന്റ് ഗേറ്റ്\u200cവേയും ഒന്നാണോ?'), ('V', 'V', 'ബിനൂ, അല്ല, യുപിഐ ലിങ്ക് വഴി നേരിട്ട് ബാങ്ക് ട്രാൻസ്ഫർ ആണ് നടക്കുന്നത്.'), ('A', 'A', 'അപ്പോൾ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ഉപയോഗിച്ചാൽ എന്ത് മാറ്റമുണ്ട്?'), ('V', 'wide', 'ഗേറ്റ്\u200cവേ വഴി കാർഡ്, നെറ്റ് ബാങ്കിംഗ്, വാലറ്റ് എന്നിവയും സ്വീകരിക്കാം.'), ('V', 'V', 'ഓരോ ഇടപാടിന്റെയും സെറ്റിൽമെന്റ് സിസ്റ്റം വഴി കൃത്യമായി ട്രാക്ക് ചെയ്യാം.'), ('A', 'wide', 'മനസ്സിലായി, ബിസിനസിന് ഗേറ്റ്\u200cവേ ആണ് കൂടുതൽ സൗകര്യം.')],
 'ഓൺലൈൻ വിൽപന ഉള്ളവർക്ക്\nഈ വിവരങ്ങൾ അയച്ചു കൊടുക്കൂ', topics.CTAS['pg'][1], theme='crm',
 cap_ml='ഓൺലൈൻ ബിസിനസ് ചെയ്യുന്നവർക്ക് യുപിഐ ലിങ്കും പേയ്മെന്റ് ഗേറ്റ്\u200cവേയും തമ്മിലുള്ള വ്യത്യാസം അറിയാം. കാർഡുകളും നെറ്റ് ബാങ്കിംഗും വഴി പണം സ്വീകരിക്കാൻ ഗേറ്റ്\u200cവേ സഹായിക്കും. ഓൺലൈൻ ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Understand the difference between a direct UPI link and an online payment gateway for your business. Gateways accept cards, net banking, and wallets with structured settlements. Send this to a friend running an online shop.',
 cap_mg='UPI linkum payment gateway-yum thammil ulla vyathyasam enthaanu? Cards, net banking, wallets vazhi panam sweekarippan gateway sahayaikkum. Online shop ulla koottukaarkku ithu ayachu kodukkoo.')
