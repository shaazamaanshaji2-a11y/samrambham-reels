# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd034', 'online_seller_pg', 'B', 'office', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ റിജക്ട്\nആകുന്നത് എന്തുകൊണ്ട്?', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ ബിസിനസ്സ് തുടങ്ങുമ്പോൾ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ റിജക്ട് ആകുന്നത് എന്തുകൊണ്ട്?'), ('V', 'V', 'നേഹേ, പാൻ കാർഡിലെയും ബാങ്ക് അക്കൗണ്ടിലെയും പേരുകൾ തമ്മിൽ വ്യത്യാസമുണ്ടെങ്കിൽ അനുമതി വൈകും.'), ('A', 'A', 'പേരുകൾ ഒരേപോലെ തന്നെയാണോ നൽകേണ്ടത്?'), ('V', 'wide', 'അതെ, ആർബിഐ നിയമപ്രകാരം കെവൈസി പരിശോധന കർശനമാണ്.'), ('V', 'V', 'ബിസിനസ്സിന്റെ പേരും ബാങ്ക് രേഖകളിലെ പേരും കൃത്യമായി ഒത്തുപോകണം.'), ('A', 'wide', 'ഞാൻ ഈ രേഖകൾ ഉടൻ തന്നെ പരിശോധിച്ചു ശരിയാക്കാം.')],
 'പേരുകൾ ഒത്തുനോക്കൂ\nഅനുമതി വേഗത്തിലാക്കൂ', topics.CTAS['pg'][0], theme='faq',
 cap_ml='ഓൺലൈൻ ബിസിനസ്സിന് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ രേഖകളിലെ പേര് ഒരേപോലെ ആയിരിക്കണം.',
 cap_en='Keep matching names on PAN and bank accounts for smooth payment gateway KYC approval.',
 cap_mg='Online businessinu payment gateway kittan bank detailsum PANum same aayirikkanam.')

duo('pgd035', 'proprietor_pg', 'A', 'shop', 'പ്രൊപ്രൈറ്റർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ\nകിട്ടുമോ?', [('A', 'wide', 'സുരേഷേ, ഒരു ചെറിയ കട നടത്തുന്ന പ്രൊപ്രൈറ്റർക്ക് ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടുമോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും കിട്ടും, പ്രൊപ്രൈറ്റർഷിപ്പ് ബിസിനസുകൾക്കും ഗേറ്റ്\u200cവേ ലഭിക്കും.'), ('A', 'A', 'ഇതിന് എന്തൊക്കെ രേഖകളാണ് പ്രധാനമായും വേണ്ടത്?'), ('V', 'wide', 'തിരിച്ചറിയൽ രേഖ, മേൽവിലാസം തെളിയിക്കുന്ന രേഖ, ബാങ്ക് വിവരങ്ങൾ എന്നിവ വേണം.'), ('V', 'V', 'ബിസിനസ്സിന്റെ പേരിൽ തന്നെയായിരിക്കണം സെറ്റിൽമെന്റ് ബാങ്ക് അക്കൗണ്ട്.'), ('A', 'wide', 'ഞാൻ ഈ രേഖകളെല്ലാം തയ്യാറാക്കി അപേക്ഷ സമർപ്പിക്കാം.')],
 'കടകൾക്കും ലഭിക്കും\nഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ', topics.CTAS['pg'][1], theme='crm',
 cap_ml='പ്രൊപ്രൈറ്റർമാർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കാൻ ബിസിനസ്സ് പേരിലുള്ള ബാങ്ക് അക്കൗണ്ട് വേണം.',
 cap_en='Proprietors can get payment gateways easily with proper identity and bank account proofs.',
 cap_mg='Proprietorskum payment gateway kittan business nameilulla bank account venam.')

duo('pgt036', 'new_company_pg', 'A', 'cafe', '3 കാര്യം: ഗേറ്റ്\u200cവേ KYC എങ്ങനെ?', [('A', 'wide', 'റോഷാ, പുതിയ കമ്പനി തുടങ്ങുമ്പോൾ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കെവൈസി നടപടികൾ എങ്ങനെയാണ്?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം കമ്പനി പാൻ കാർഡും ഇൻകോർപ്പറേഷൻ രേഖകളും നൽകണം.'), ('A', 'A', 'മറ്റു പ്രധാന രേഖകൾ എന്തൊക്കെയാണ് നൽകേണ്ടത്?'), ('V', 'wide', 'എംഒഎ, എഒഎ രേഖകളും ഡയറക്ടർമാരുടെ വിവരങ്ങളും നിർബന്ധമാണ്.'), ('V', 'V', 'പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഓഹരി ഉള്ളവരുടെ വിവരങ്ങളും നൽകണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങളെല്ലാം ശ്രദ്ധിച്ച് ഉടൻ അപേക്ഷ നൽകാം.')],
 'കൃത്യമായ രേഖകൾ നൽകുക\nകെവൈസി എളുപ്പമാക്കുക', topics.CTAS['pg'][0], theme='tip',
 cap_ml='കമ്പനികൾ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കെവൈസി ചെയ്യുമ്പോൾ ഇൻകോർപ്പറേഷൻ രേഖകൾ നിർബന്ധമാണ്.',
 cap_en='Complete payment gateway KYC for your company using proper incorporation documents.',
 cap_mg='Company payment gateway KYC cheyyan incorporation documents mandatory aanu. ഈ റീൽ പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.')

