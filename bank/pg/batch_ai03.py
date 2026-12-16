# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd005', 'proprietor_pg', 'B', 'shop', 'യുപിഐ ലിങ്കും പേയ്മെന്റ് ഗേറ്റ്\u200cവേയും\nതമ്മിൽ എന്ത് വ്യത്യാസം?', [('A', 'wide', 'സുരേഷേ, യുപിഐ ലിങ്കും പേയ്മെന്റ് ഗേറ്റ്\u200cവേയും തമ്മിൽ എന്ത് വ്യത്യാസം?'), ('V', 'V', 'ബിനൂ, യുപിഐ ലിങ്ക് തുക അയക്കാൻ മാത്രമാണ്, ഗേറ്റ്\u200cവേയിൽ കാർഡ് ഓപ്ഷൻ ഉണ്ട്.'), ('A', 'A', 'അത് നമ്മുടെ ബിസിനസിന് എവിടെയാണ് ആവശ്യം വരുന്നത്?'), ('V', 'wide', 'വെബ്സൈറ്റിൽ നേരിട്ട് പണം സ്വീകരിക്കാൻ ഗേറ്റ്\u200cവേ വേണം.'), ('V', 'V', 'രണ്ടിനും റിസർവ് ബാങ്ക് ചട്ടം അനുസരിച്ചുള്ള കെവൈസി വേണം.'), ('A', 'wide', 'ശരി, ഞാൻ ഇത് മനസിലാക്കി വെക്കാം.')],
 'വ്യത്യാസം അറിയുക\nബിസിനസ് വളർത്തുക', topics.CTAS['pg'][0], theme='faq',
 cap_ml='യുപിഐ ലിങ്കും പേയ്മെന്റ് ഗേറ്റ്\u200cവേയും തമ്മിലുള്ള വ്യത്യാസം എന്താണെന്ന് നോക്കാം. ഇത് കേരളത്തിലെ ബിസിനസ് ഉടമകൾ അറിഞ്ഞിരിക്കേണ്ട കാര്യമാണ്. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn the difference between UPI links and payment gateways for your Kerala business. Send this to a business friend who needs to know.',
 cap_mg='UPI linkum payment gatewayum thammilulla vyathyasam enthanu. Ee vivaram ningalude business kuttukaranayach kodukku.')

duo('pgd006', 'online_seller_pg', 'A', 'office', 'വെബ്സൈറ്റ് ഇല്ലാതെ പേയ്മെന്റ്\nഗേറ്റ്\u200cവേ കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, വെബ്സൈറ്റ് ഇല്ലാതെ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടുമോ?'), ('V', 'V', 'നേഹേ, ലഭിക്കും, എന്നാൽ ആപ്പ് അല്ലെങ്കിൽ വെബ്സൈറ്റ് വിവരങ്ങൾ ചോദിക്കാറുണ്ട്.'), ('A', 'A', 'രേഖകൾ എന്തൊക്കെയാണ് നൽകേണ്ടത്?'), ('V', 'wide', 'ഉടമയുടെ തിരിച്ചറിയൽ രേഖയും ബാങ്ക് അക്കൗണ്ട് വിവരങ്ങളും വേണം.'), ('V', 'V', 'പാൻ കാർഡിലെയും ബാങ്ക് അക്കൗണ്ടിലെയും പേര് ഒരേ പോലെ ആയിരിക്കണം.'), ('A', 'wide', 'ഞാൻ ഈ രേഖകൾ എല്ലാം ശരിയാക്കി വെക്കാം.')],
 'കൃത്യമായ രേഖകൾ\nവേഗത്തിൽ അനുമതി', topics.CTAS['pg'][1], theme='new',
 cap_ml='വെബ്സൈറ്റ് ഇല്ലാതെ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടുമോ എന്ന സംശയം പലർക്കുമുണ്ട്. കേരളത്തിലെ സംരംഭകർ അറിയാൻ ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Do you need a website to get a payment gateway? Share this with a Kerala entrepreneur who is starting out.',
 cap_mg='Website illathe payment gateway kittumo? Kerala sambhambhakalkayi ee vivaram share cheyyoo.')

duo('pgt007', 'new_company_pg', 'A', 'teashop', '3 കാര്യം: പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ\nറിജക്ട് ആകാതിരിക്കാൻ', [('A', 'wide', 'വിഷ്ണൂ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ റിജക്ട് ആകാതിരിക്കാൻ 3 കാര്യം എന്താണ്?'), ('V', 'V', 'അനൂ, ഒന്ന്, പാൻ കാർഡും ബാങ്ക് അക്കൗണ്ടും ഒരേ പേരിൽ ആയിരിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ് പറയാനുള്ളത്?'), ('V', 'wide', 'രണ്ട്, ബിസിനസ് പ്രൂഫ് കൃത്യമായി നൽകണം.'), ('V', 'V', 'മൂന്ന്, റിസർവ് ബാങ്ക് ചട്ടം അനുസരിച്ചുള്ള കെവൈസി പൂർത്തിയാക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഞാൻ തീർച്ചയായും ശ്രദ്ധിക്കാം.')],
 'വിവരങ്ങൾ ശരിയായി നൽകുക\nതടസ്സങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['pg'][0], theme='tip',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ റിജക്ട് ആകാതിരിക്കാൻ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ. ഗൾഫിലുള്ള നിങ്ങളുടെ സംരംഭകനായ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three things to keep in mind to avoid payment gateway rejection. Send this to your entrepreneur friend in the Gulf.',
 cap_mg='Payment gateway abpeksha reject akathirikkan sradhikkenda karyangal. Gulf-ilulla ningalude koottukaranayach kodukku.')

