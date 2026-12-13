# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd054', 'nri_seller', 'A', 'gulfoffice', 'ആമസോൺ വേണോ അതോ\nസ്വന്തം വെബ്സൈറ്റോ?', [('A', 'wide', 'ആസിഫേ, ആമസോണിൽ അവർ കൊണ്ടുവരുന്ന കസ്റ്റമേഴ്സ് ആണ് കൂടുതൽ.'), ('V', 'V', 'ഷഹാനേ, അപ്പോൾ സ്വന്തം വെബ്സൈറ്റ് തുടങ്ങിയാൽ ഗുണമുണ്ടോ?'), ('A', 'A', 'സ്വന്തം ബ്രാൻഡും സ്ഥിരം കസ്റ്റമേഴ്സിനെയും വളർത്താൻ സൈറ്റ് വേണം.'), ('V', 'wide', 'രണ്ടിനും അതിന്റേതായ നിയമങ്ങളും രീതികളും ഉണ്ടെന്ന് ഓർത്താൽ മതി.')],
 'നിങ്ങളുടെ ബ്രാൻഡ് വളർത്താൻ\nസ്വന്തം വെബ്സൈറ്റ് വേണം.', topics.CTAS['shop'][0], theme='crm',
 cap_ml='കേരളത്തിൽ ബിസിനസ് തുടങ്ങുന്ന പ്രവാസികൾക്ക് ഏതാണ് നല്ലത്? ആമസോൺ പോലുള്ള പ്ലാറ്റ്ഫോമുകളും സ്വന്തം വെബ്സൈറ്റും തമ്മിലുള്ള വ്യത്യാസം അറിയൂ. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Which is better for NRIs starting a business in Kerala? Know the difference between marketplaces and your own website. Share your thoughts.',
 cap_mg='Keralathil business thudangunna pravasikalkku ethannu nallath? Marketplace-um swantham website-um thammilulla vyathyasam ariyo. Ningalude abhiprayam parayoo.')

duo('spd055', 'handmade_seller', 'A', 'cafe', 'ഡെലിവറി എങ്ങനെയാണ്\nമാനേജ് ചെയ്യുന്നത്?', [('A', 'wide', 'റോഷാ, ഓൺലൈൻ ഷോപ്പ് തുടങ്ങിയാൽ അയച്ചു കൊടുക്കാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ആൽവിനേ, ഷിപ്പിംഗ് കമ്പനികളുമായി വെബ്സൈറ്റ് ബന്ധിപ്പിച്ചാൽ ഇത് എളുപ്പമാകും.'), ('A', 'A', 'അവർ വീട്ടിൽ വന്ന് സാധനങ്ങൾ എടുത്തു കൊണ്ടുപോകുമോ?'), ('V', 'wide', 'അതെ, ലേബൽ ഒട്ടിച്ച് വെച്ചാൽ കൊറിയർ സർവീസ് വഴി അയക്കാം.')],
 'ഡെലിവറി എളുപ്പമാക്കാൻ\nഡിജിറ്റൽ വഴികൾ നോക്കൂ.', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഹാൻഡ്\u200cമെയ്ഡ് ഉൽപ്പന്നങ്ങൾ വിൽക്കുന്നവർ ഡെലിവറി എങ്ങനെ എളുപ്പമാക്കും? വെബ്സൈറ്റും ഷിപ്പിംഗ് സർവീസുകളും തമ്മിലുള്ള ബന്ധം മനസ്സിലാക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് ചോദിക്കൂ.',
 cap_en='How can handmade sellers simplify delivery? Understand how websites integrate with shipping services. Ask for more details.',
 cap_mg='Handmade ulppannangal vilkkunnavar delivery engane eluppamaakkum? Website-um shipping services-um thammilulla bandham manassilaakkoo. Kooduthal vivarangalkku chodikkoo.')

duo('spd056', 'nri_seller', 'A', 'teashop', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ ഷോപ്പ്\nഎങ്ങനെ നോക്കും?', [('A', 'wide', 'വിഷ്ണൂ, നാട്ടിൽ സ്റ്റോക്ക് ഉണ്ടെങ്കിൽ ഓൺലൈൻ സൈറ്റ് വഴി ഇത് നോക്കാം.'), ('V', 'V', 'അനൂ, ഓർഡർ വന്നാൽ എനിക്ക് ഉടനെ അറിയാൻ പറ്റുമോ?'), ('A', 'A', 'അതെ, നോട്ടിഫിക്കേഷൻ വഴി വിവരങ്ങൾ അറിയാനും സ്റ്റോക്ക് മാറ്റാനും പറ്റും.'), ('V', 'wide', 'നാട്ടിലുള്ള ആർക്കെങ്കിലും ഡെലിവറി ചെയ്യാൻ ലോഗിൻ കൊടുക്കാം.')],
 'ഗൾഫിലിരുന്ന് ബിസിനസ് തുടങ്ങുന്ന\nനിങ്ങളുടെ സുഹൃത്തിന് അയക്കൂ.', topics.CTAS['shop'][0], theme='crm',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്ക് ഈ അറിവ് ഉപകരിക്കും. വെബ്സൈറ്റ് വഴി നിങ്ങൾക്ക് എവിടെയിരുന്നും നിയന്ത്രിക്കാം. ഈ വീഡിയോ അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='This information is useful for those planning to start a business in Kerala while in the Gulf. Manage everything via a website. Send this to that person.',
 cap_mg='Gulf-ilirunnu naattil business thudangaan aagrahippunnavarkku ee arivu upakarikkum. Website vazhi ningalkku evide-irunnum niyanthrikkaam. Ee video avarkku ayachu kodukkoo.')
