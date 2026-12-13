# dash: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd037', 'owner_abroad', 'B', 'gulfoffice', 'ഗൾഫിൽ ഇരുന്ന് നാട്ടിലെ ഷോപ്പിന്റെ\nസെയിൽസ് കാണാൻ വഴിയുണ്ടോ?', [('A', 'wide', 'ആസിഫേ, സെയിൽസും സ്റ്റോക്കും കാണാൻ എപ്പോഴും കടയിലേക്ക് വിളിക്കേണ്ടി വരുന്നു.'), ('V', 'V', 'ഷഹാനേ, ഫോണിലെ ഒരു സ്ക്രീനിൽ ഈ വിവരങ്ങൾ തനിയെ വരാൻ സംവിധാനമുണ്ട്.'), ('A', 'A', 'കടയിലെ സോഫ്റ്റ്\u200cവെയറുമായി ഇത് കണക്ട് ചെയ്താൽ എവിടെ നിന്നും നോക്കാം.'), ('V', 'wide', 'വിദേശത്തിരുന്ന് ബിസിനസ് നിയന്ത്രിക്കാൻ ഇത് സഹായിക്കും.')],
 'ദൂരെയിരുന്നും ബിസിനസ്\nകൈപ്പിടിയിൽ ഒതുക്കാം', topics.CTAS['dash'][0], theme='crm',
 cap_ml='കേരളത്തിലെ നിങ്ങളുടെ ബിസിനസ് വിവരങ്ങൾ ഗൾഫിലിരുന്ന് തത്സമയം കാണാം. ഓരോ സെയിൽസും സ്റ്റോക്കും ഫോണിലൂടെ അറിയാൻ ഡാഷ്ബോർഡ് സഹായിക്കും. നിങ്ങൾ എങ്ങനെയാണ് ഇപ്പോൾ കണക്കുകൾ നോക്കുന്നത്?',
 cap_en='Monitor your Kerala business sales and stock from the Gulf using a dashboard. Real-time data helps you manage things remotely. How do you track your business data now?',
 cap_mg='Keralathile business sales Gulf-il irunnu live aayi kaanam. Dashboard vazhi ellam viral thumbil ethum. Ningal enganeya ippo kanakku nokkaru?')

duo('dbd039', 'restaurant', 'A', 'cafe', 'റസ്റ്റോറന്റിൽ ഏത് വിഭവമാണ്\nകൂടുതൽ വിൽക്കുന്നത്?', [('A', 'wide', 'റോഷാ, ഏത് ഐറ്റം ആണ് ആളുകൾക്ക് കൂടുതൽ ഇഷ്ടമെന്ന് എങ്ങനെ അറിയും?'), ('V', 'V', 'ആൽവിനേ, ബില്ലിംഗ് ഡാറ്റ ഉപയോഗിച്ച് ഒരു വിഷ്വൽ റിപ്പോർട്ട് തയ്യാറാക്കാം.'), ('A', 'A', 'ഏറ്റവും ലാഭകരമായ വിഭവങ്ങൾ ഏതൊക്കെയാണെന്ന് ഇതിലൂടെ മനസ്സിലാക്കാം.'), ('V', 'wide', 'കൃത്യമായ ഡാറ്റ നോക്കി മെനു പരിഷ്കരിക്കുന്നത് ഗുണകരമാകും.')],
 'കൂടുതൽ വിൽക്കുന്നവ\nതിരിച്ചറിഞ്ഞ് ലാഭം കൂട്ടാം', topics.CTAS['dash'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ റസ്റ്റോറന്റിലെ ഏറ്റവും ജനപ്രിയമായ വിഭവങ്ങൾ ഏതൊക്കെയാണെന്ന് ഡാറ്റയിലൂടെ കണ്ടെത്താം. സ്റ്റോക്കും വേസ്റ്റേജും നിയന്ത്രിക്കാൻ ഇത് സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Identify the best-selling items in your restaurant using data. Manage stock and reduce waste effectively. Comment below for more details.',
 cap_mg='Restaurant-il ethu food aanu kooduthal vilkunnathennu data vazhi ariyam. Stock manage cheyyan ithu nallatha. Kooduthal ariyan comment cheyyu.')

duo('dbd040', 'sales_team', 'B', 'office', 'സെയിൽസ് ടീം എവിടെയൊക്കെ\nപോകുന്നു എന്ന് എങ്ങനെ അറിയാം?', [('A', 'wide', 'രാഹുലേ, ഫീൽഡിലുള്ള സ്റ്റാഫ് എവിടെയാണെന്ന് അറിയാൻ പ്രയാസമാണ്.'), ('V', 'V', 'നേഹേ, അവർ നൽകുന്ന റിപ്പോർട്ടുകൾ ഒരു മാപ്പിൽ കാണാൻ സാധിക്കും.'), ('A', 'A', 'ഡാഷ്ബോർഡ് വഴി ഓരോരുത്തരുടെയും വർക്ക് പ്രോഗ്രസ്സ് നിരീക്ഷിക്കാം.'), ('V', 'wide', 'ടീമിന്റെ പ്രവർത്തനം മെച്ചപ്പെടുത്താൻ ഡിജിറ്റൽ ടൂളുകൾ സഹായിക്കും.')],
 'സെയിൽസ് ടീമിനെ\nസ്മാർട്ടായി നിയന്ത്രിക്കാം', topics.CTAS['dash'][0], theme='faq',
 cap_ml='ഫീൽഡിലുള്ള സെയിൽസ് ടീമിന്റെ പ്രവർത്തനങ്ങൾ കൃത്യമായി നിരീക്ഷിക്കാൻ ഒരു ഡാഷ്ബോർഡ് സഹായിക്കും. ഇത് നിങ്ങളുടെ ബിസിനസ് കാര്യക്ഷമത വർദ്ധിപ്പിക്കും. നിങ്ങളുടെ ടീമിനെ എങ്ങനെയാണ് ഇപ്പോൾ മാനേജ് ചെയ്യുന്നത്?',
 cap_en="Track your field sales team's progress using a digital dashboard. Improve efficiency and transparency in your operations. How do you manage your team currently?",
 cap_mg='Field-il ulla sales team-inte progress live aayi monitor cheyyam. Ithu business efficiency koottum. Ningal enganeya ippo teamine manage cheyyunne?')

duo('dbd041', 'trader', 'A', 'shop', 'നാട്ടിൽ പുതിയ ഷോപ്പ് തുടങ്ങുന്നവർ\nഇതൊന്ന് അറിഞ്ഞിരിക്കണം', [('A', 'wide', 'സുരേഷേ, ഷോപ്പ് തുടങ്ങിയാൽ കണക്കുകൾ നോക്കാൻ ബുദ്ധിമുട്ടാകുമോ?'), ('V', 'V', 'ബിനൂ, ആദ്യം തന്നെ ഒരു ഡാഷ്ബോർഡ് സിസ്റ്റം ആലോചിക്കുന്നത് നന്നായിരിക്കും.'), ('A', 'A', 'കൈകാര്യം ചെയ്യുന്ന രീതിക്ക് അനുസരിച്ചാണ് ഇതിന്റെ ഫീച്ചറുകൾ മാറുന്നത്.'), ('V', 'wide', 'തുടക്കത്തിലേ ഡിജിറ്റലായാൽ പിന്നീട് വലിയ ഗുണം ലഭിക്കും.')],
 'നാട്ടിൽ കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['dash'][0], theme='new',
 cap_ml='പുതിയതായി ബിസിനസ് തുടങ്ങുന്നവർക്ക് കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കാൻ ഡിജിറ്റൽ സംവിധാനങ്ങൾ സഹായിക്കും. ഇത് നിങ്ങളുടെ സുഹൃത്തിന് ഉപകാരപ്പെട്ടേക്കാം. നാട്ടിൽ പുതിയ കട തുടങ്ങുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Digital systems help new business owners track their data accurately from day one. This could be very useful for your friend. Send this to someone starting a shop in Kerala.',
 cap_mg='Puthuthayi business thudangunnavarkku digital systems valare nallatha. Ithu ningade friend-inu help aakum. Nattil puthiya kada thudangunna aa friend-inu ithu ayachu kodukku.')

