# pg: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd026', 'proprietor_pg', 'B', 'office', 'കമ്പനി പേരും ബാങ്ക് പേരും\nവ്യത്യാസമുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ ബിസിനസ് ഗേറ്റ്\u200cവേ അപേക്ഷ വീണ്ടും തള്ളിപ്പോയി.'), ('V', 'V', 'നേഹേ, പാൻ കാർഡിലെ പേരും ബാങ്ക് അക്കൗണ്ടിലെ പേരും ഒന്നുതന്നെയാണോ?'), ('A', 'A', 'അതിൽ ചെറിയൊരു വ്യത്യാസമുണ്ട്, അത് പ്രശ്നമാണോ?'), ('V', 'wide', 'ആർബിഐ നിയമപ്രകാരം പേര് കൃത്യമായി ഒത്തുപോയില്ലെങ്കിൽ റിജക്ട് ആകും.'), ('V', 'V', 'വ്യക്തിഗത പാനും ബാങ്ക് അക്കൗണ്ട് രേഖകളും ഒരുപോലെ ആയിരിക്കണം.'), ('A', 'wide', 'എന്നാൽ രേഖകളിലെ പേര് തിരുത്തി വീണ്ടും കൊടുക്കാം.')],
 'രേഖകൾ കൃത്യമാക്കൂ\nഅപേക്ഷ വിജയിപ്പിക്കൂ', topics.CTAS['pg'][0], theme='faq',
 cap_ml='കേരളത്തിലെ ഓൺലൈൻ ബിസിനസുകൾക്ക് GST ഇല്ലാതെ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കുമ്പോൾ പേരുകളിലെ വ്യത്യാസം വരാൻ സാധ്യതയുണ്ട്. KYC രേഖകളും ബാങ്ക് അക്കൗണ്ട് വിവരങ്ങളും കൃത്യമായി നൽകിയാൽ തടസ്സങ്ങൾ ഒഴിവാക്കാം. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Learn how matching names on PAN and bank accounts helps smooth payment gateway activation in India. Avoid common KYC rejections for your shop.',
 cap_mg='Online business shuru cheyyumbol payment gateway application reject aakathirikan ithu sredhikuka. Kurichu ariyan comment cheyyu.')

duo('pgd027', 'new_company_pg', 'B', 'hotellobby', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക്\nഗേറ്റ്\u200cവേ കിട്ടാൻ എന്ത് വേണം?', [('A', 'wide', 'ജെയ്സൺ, പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് ഗേറ്റ്\u200cവേ അപേക്ഷിക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'നീതൂ, കമ്പനി പാൻ, സിഐഎൻ, എംഒഎ, എഒഎ എന്നിവ നിർബന്ധമാണ്.'), ('A', 'A', 'ഡയറക്ടർമാരുടെ വിവരങ്ങൾ വേറെ നൽകണമോ?'), ('V', 'wide', 'പത്ത് ശതമാനത്തിന് മുകളിൽ ഓഹരിയുള്ളവരുടെ വിവരം നൽകണം.'), ('V', 'V', 'കമ്പനിയുടെ പേരിൽ തന്നെയുള്ള ബാങ്ക് അക്കൗണ്ടും വേണം.'), ('A', 'wide', 'എല്ലാ രേഖകളും ബോർഡ് റെസല്യൂഷനൊപ്പം തയ്യാറാക്കാം.')],
 'കമ്പനി നടത്തുന്ന സുഹൃത്തിന്\nഈ പോസ്റ്റ് അയച്ചു കൊടുക്കൂ', topics.CTAS['pg'][1], theme='new',
 cap_ml='കേരളത്തിൽ പുതിയ കമ്പനി തുടങ്ങി പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കാൻ നോക്കുന്നവർക്ക് GST സർട്ടിഫിക്കറ്റും MOA യുമെല്ലാം ആവശ്യമാണ്. നിങ്ങളുടെ ബിസിനസ് സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential documents for Private Limited company payment gateway onboarding under RBI rules. Send this to a friend starting a company.',
 cap_mg='New company thudangiya nigalude suhruthinithu ayachu koduku.')

duo('pgt028', 'online_seller_pg', 'B', 'home', '3 കാര്യം: ഗേറ്റ്\u200cവേ അപേക്ഷ\nനിരസിക്കാതിരിക്കാൻ', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ സെല്ലർമാർക്ക് ഗേറ്റ്\u200cവേ പെട്ടെന്ന് കിട്ടാൻ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, മൂന്ന് കാര്യങ്ങൾ കൃത്യമായി ശ്രദ്ധിക്കണം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('V', 'wide', 'ഒന്ന്, ബാങ്ക് അക്കൗണ്ടും പാൻ പേരും ഒന്നുതന്നെയാവണം.'), ('V', 'V', 'രണ്ട്, സിക്യൂആർ സി കെവൈസി ഉണ്ടെങ്കിൽ വെരിഫിക്കേഷൻ വേഗത്തിലാകും.'), ('A', 'wide', 'എന്നാൽ അപേക്ഷ നൽകുന്നതിന് മുൻപ് ഇവ പരിശോധിക്കാം.')],
 'കെവൈസി കൃത്യമാക്കൂ\nപേയ്മെന്റ് സ്വീകരിക്കൂ', topics.CTAS['pg'][0], theme='tip',
 cap_ml='ഓൺലൈനായി ഉൽപ്പന്നങ്ങൾ വിൽക്കുന്നവർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ നിരസിക്കപ്പെടാതിരിക്കാൻ GST നിയമങ്ങളും KYC ഉപാധികളും കൃത്യമായി പാലിക്കണം. സംശയങ്ങൾ ഉണ്ടെങ്കിൽ കമന്റ് ചെയ്യൂ.',
 cap_en='3 crucial points for online sellers to get fast payment gateway approval in Kerala. Comment for help.',
 cap_mg='Online seller anenkil payment gateway kyce vegam thakarakal illathe purathakukayanu vendath. Comment cheyyu.')

