# bill: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld026', 'freelancer', 'B', 'cafe', 'ആര് പണം തന്നു എന്ന്\nഎങ്ങനെ മനസിലാക്കാം?', [('A', 'wide', 'റോഷാ, വർക്ക് കഴിഞ്ഞിട്ടും പണം കിട്ടിയോ എന്ന് അറിയാൻ വഴിയില്ല.'), ('V', 'V', 'ആൽവിനേ, ഓൺലൈൻ ഇൻവോയ്സ് സിസ്റ്റം ഉപയോഗിക്കുന്നില്ലേ?'), ('A', 'A', 'ആരൊക്കെ പണം തന്നു എന്ന് ഡാഷ്ബോർഡിൽ കാണാം.'), ('V', 'wide', 'ക്ലയന്റിന് ഓട്ടോമാറ്റിക് റസീപ്റ്റും സിസ്റ്റം അയക്കും.')],
 'ബിസിനസ് തുടങ്ങുന്ന ഫ്രീലാൻസർ\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['bill'][0], theme='crm',
 cap_ml='ഫ്രീലാൻസ് ജോലി ചെയ്യുന്നവർക്ക് കൃത്യമായി ബില്ലിംഗ് ചെയ്യാൻ അനുയോജ്യമായ രീതിയാണിത്. പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Track payments and online invoices easily for your freelance services in Kerala. Send this reel to a friend who is starting a new business.',
 cap_mg='Freelance joli cheyyunnavarkku krithyamayi billing cheyyaan anuyojyamaya reethiyaanidhu. Pudhiya business thudangunna ningalude koottukaaranu idhu ayachu kodukkoo.')

duo('bld027', 'service_business', 'B', 'office', 'ജിഎസ്ടി ഇൻവോയ്സ് ഓൺലൈനായി\nഉണ്ടാക്കുന്നത് എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, സർവീസ് കഴിഞ്ഞാൽ ജിഎസ്ടി ഇൻവോയ്സ് ഓൺലൈനായി നൽകണം.'), ('V', 'V', 'നേഹേ, ഇത് സിസ്റ്റം വഴി എളുപ്പത്തിൽ ഉണ്ടാക്കാമല്ലോ.'), ('A', 'A', 'കസ്റ്റമർ വിവരങ്ങൾ കൊടുത്താൽ ഇൻവോയ്സ് റെഡിയാകും.'), ('V', 'wide', 'ഇമെയിലിലോ വാട്സാപ്പിലോ ഇത് ഉടൻ അയക്കാം.')],
 'ഡിജിറ്റൽ ഇൻവോയ്സ് വഴി\nകൃത്യത ഉറപ്പാക്കൂ', topics.CTAS['bill'][0], theme='new',
 cap_ml='സർവീസ് ബിസിനസുകൾക്ക് ആവശ്യമായ ജിഎസ്ടി ബില്ലുകൾ ഡിജിറ്റലായി ഉണ്ടാക്കുന്നത് വളരെ ലളിതമാണ്. നിങ്ങളുടെ ബിസിനസിൽ ഏത് രീതിയാണ് ഉപയോഗിക്കുന്നത്?',
 cap_en='Generate GST invoices online for your service business in Kerala effortlessly. What billing method do you currently use for your clients?',
 cap_mg='Service business-ukalkku aavashyamaya GST billukal digital-aayi undakkunnathu valare lalithamaanui. Ningalude business-il ethu reethiyaanu ubhayogikkunnadhu?')

duo('bld028', 'shop_owner', 'B', 'teashop', 'കടയിൽ യുപിഐ ലിങ്ക്\nഉപയോ\u200bഗിക്കുന്നത് എങ്ങനെ?', [('A', 'wide', 'വിഷ്ണൂ, ദൂരെയുള്ള കസ്റ്റമർമാർക്ക് ബിൽ അയക്കാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'അനൂ, മെസ്സേജ് വഴി പേയ്മെന്റ് ലിങ്ക് നൽകിയാൽ പോരേ?'), ('A', 'A', 'ലിങ്ക് തുറന്ന് കസ്റ്റമർക്ക് യുപിഐ വഴി അടക്കാം.'), ('V', 'wide', 'പണം വന്നാൽ ഉടൻ അറിയാനും സാധിക്കും.')],
 'ഓൺലൈൻ പേയ്മെന്റ്\nലളിതമായി സ്വീകരിക്കാം', topics.CTAS['bill'][0], theme='crm',
 cap_ml='കസ്റ്റമർമാർക്ക് യുപിഐ ലിങ്ക് നൽകി പേയ്മെന്റ് സ്വീകരിക്കുന്നത് ബിസിനസ് കൂടുതൽ എളുപ്പമാക്കും. നിങ്ങൾ ഇത് കടയിൽ പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='Accepting payments via UPI links simplifies customer billing for your retail business in Kerala. Have you tried this feature for your store?',
 cap_mg='Customermarkku UPI link nalki payment sveekarikkunnathu business kooduthal eluppamaakkum. Ningal idhu kadayil pareekshichittundoo?')

duo('bld029', 'service_business', 'A', 'canteen', 'ഡിജിറ്റൽ റസീപ്റ്റ് ഓട്ടോമാറ്റിക്കായി\nനൽകാൻ കഴിയുമോ?', [('A', 'wide', 'അമലേ, പേയ്മെന്റ് വന്നാൽ ഉടൻ റസീപ്റ്റ് അയക്കാൻ സാധിക്കുമോ?'), ('V', 'V', 'ആതിരേ, പണം ലഭിച്ചാൽ സിസ്റ്റം താനേ റസീപ്റ്റ് അയക്കും.'), ('A', 'A', 'വാട്സാപ്പിലോ ഇമെയിലിലോ അയക്കാൻ സൗകര്യമുണ്ട്.'), ('V', 'wide', 'മാനുവൽ ജോലി ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.')],
 'ഓട്ടോമാറ്റിക് റസീപ്റ്റ് വഴി\nസമയം ലാഭിക്കൂ', topics.CTAS['bill'][0], theme='new',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് ലഭിച്ച ഉടൻ താനേ റസീപ്റ്റ് അയക്കുന്ന സംവിധാനം ബിസിനസ്സ് സമയം ലാഭിക്കും. നിങ്ങളുടെ സിസ്റ്റത്തിൽ ഈ സൗകര്യമുണ്ടോ?',
 cap_en='Send automatic digital receipts instantly when clients pay online for your Kerala business. Does your setup support receipt automation?',
 cap_mg='Online payment labhicha udan thaane receipt ayakkunna samvidhanam business samayam laabhikkum. Ningalude system-il ee saukaryamundoo?')

