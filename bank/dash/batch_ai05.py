# dash: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd025', 'owner_abroad', 'B', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ സെയിൽസ്\nഎങ്ങനെ കൃത്യമായി കാണാം?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലിരുന്ന് നാട്ടിലെ ഷാപ്പിലെ സെയിൽസ് കാണാൻ വഴിയുണ്ടോ?'), ('V', 'V', 'ഷഹാനേ, പലതരം സോഫ്റ്റ്\u200cവെയറുകൾ ഇതിനായി ഉപയോഗിക്കാറുണ്ടല്ലോ.'), ('A', 'A', 'എല്ലാ ഡാറ്റയും ഒരൊറ്റ ഫോൺ സ്ക്രീനിൽ ഡാഷ്ബോർഡ് വഴി കാണാം.'), ('V', 'wide', 'ബിസിനസ് എവിടെയുമാകാട്ടെ, കണക്കുകൾ കൈപ്പിടിയിലുണ്ടാകും.')],
 'ഗൾഫിലുള്ള ബിസിനസുകാർക്ക്\nഇതൊരു വലിയ ആശ്വാസമാണ്.', topics.CTAS['dash'][0], theme='crm',
 cap_ml='ഗൾഫിലിരുന്ന് നാട്ടിലെ ബിസിനസ് കണക്കുകൾ കൃത്യമായി അറിയാൻ ഡാഷ്ബോർഡ് സഹായിക്കും. ഫോണിൽ തന്നെ വിവരങ്ങൾ ലഭ്യമാകും. ഗൾഫിലുള്ള നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Track your shop sales in Kerala directly from the Gulf using a custom dashboard. Access all data on your smartphone. Send this to a friend in the Gulf.',
 cap_mg='Gulf-il irunnu naattile shop-inte sales kaanaan dashboard sahayeekkum. Phone-il data labhyamaakum. Gulf-il ulla koottukaaranu ithu ayachu kodukkoo.')

duo('dbd027', 'sales_team', 'A', 'office', 'സെയിൽസ് ടീം ഡാറ്റ\nപെട്ടെന്ന് എങ്ങനെ പരിശോധിക്കാം?', [('A', 'wide', 'രാഹുലേ, സെയിൽസ് ടീം അയക്കുന്ന വിവരങ്ങൾ നോക്കാൻ സമയം പോകുന്നല്ലോ.'), ('V', 'V', 'നേഹേ, എല്ലാ ദിവസവും ഫോണിൽ പല മെസ്സേജുകൾ വരാറുണ്ടോ?'), ('A', 'A', 'ഡാഷ്ബോർഡ് ഉണ്ടെങ്കിൽ എല്ലാ ഡാറ്റയും തത്സമയം അപ്\u200cഡേറ്റ് ആകും.'), ('V', 'wide', 'ടീമിന്റെ പ്രവർത്തനം ട്രാക്ക് ചെയ്യാൻ ഇത് സഹായിക്കും.')],
 'ഡാറ്റ കൃത്യമായാൽ\nസമയം ലാഭിക്കാം.', topics.CTAS['dash'][0], theme='new',
 cap_ml='സെയിൽസ് ടീമിന്റെ വിവരങ്ങൾ കൃത്യമായി മനസ്സിലാക്കാൻ ഡാഷ്ബോർഡ് ഉപയോഗിക്കാം. ദിവസേനയുള്ള റിപ്പോർട്ടുകൾ എളുപ്പത്തിൽ ട്രാക്ക് ചെയ്യാം. നിങ്ങളുടെ ബിസിനസിൽ ഡാഷ്ബോർഡ് ഉണ്ടോ?',
 cap_en='Track sales team reports instantly using a unified dashboard. Save time on manual data entry checks. How do you monitor your sales team?',
 cap_mg='Sales team data pettennu kaanaan dashboard sahayeekkum. Samayam laabheekkaam. Ningalude business-il dashboard undo?')

duo('dbd028', 'restaurant', 'B', 'cafe', 'റസ്റ്റോറന്റിലെ ദിവസേനയുള്ള\nവിൽപ്പന എങ്ങനെ കാണാം?', [('A', 'wide', 'റോഷാ, റസ്റ്റോറന്റിലെ ഓർഡറുകളും കണക്കുകളും ട്രാക്ക് ചെയ്യാൻ പാടാണ്.'), ('V', 'V', 'ആൽവിനേ, ഓരോ ദിവസത്തെയും ടോട്ടൽ സെയിൽസ് അറിയേണ്ടേ?'), ('A', 'A', 'ഡാഷ്ബോർഡ് വഴി എല്ലാ വിവരങ്ങളും ഒരൊറ്റ സ്ക്രീനിൽ കാണാം.'), ('V', 'wide', 'ബിസിനസ് മാറ്റങ്ങൾ മനസ്സിലാക്കാൻ ഇത് സഹായിക്കും.')],
 'തീരുമാനങ്ങൾ വേഗത്തിലാക്കാൻ\nഡാഷ്ബോർഡ് സഹായിക്കും.', topics.CTAS['dash'][0], theme='crm',
 cap_ml='റസ്റ്റോറന്റ് ഉടമകൾക്ക് വിവരങ്ങൾ എളുപ്പത്തിൽ കാണാൻ ഡാഷ്ബോർഡ് സഹായിക്കും. ദൈനംദിന കണക്കുകൾ പെട്ടെന്ന് ലഭ്യമാകും. നിങ്ങളുടെ റസ്റ്റോറന്റിൽ ഇത് ഉപയോഗിക്കാറുണ്ടോ?',
 cap_en='Monitor your restaurant daily orders and sales easily with a simple dashboard. Get clear real-time updates. Are you tracking your restaurant data?',
 cap_mg='Restaurant daily sales dashboard vazhi pettennu kaanaam. Clear updates kittum. Ningalude restaurant-il ithu upayogikkaarundo?')

duo('dbd029', 'multi_branch', 'B', 'hotellobby', 'പല സ്ഥലത്തെ വിവരങ്ങൾ\nഒരുമിച്ച് കാണാൻ കഴിയുമോ?', [('A', 'wide', 'ജെയ്സൺ, വ്യത്യസ്ത സോഫ്റ്റ്\u200cവെയറുകളിൽ നിന്നുള്ള വിവരങ്ങൾ ഒരുമിപ്പിക്കാമോ?'), ('V', 'V', 'നീതൂ, അതെങ്ങനെ സാധ്യമാകും എന്ന് ചിന്തിക്കുകയാണോ?'), ('A', 'A', 'നിലവിലുള്ള ഡാറ്റ സിസ്റ്റങ്ങളിൽ നിന്ന് വിവരങ്ങൾ ഡാഷ്ബോർഡിലേക്ക് എത്തിക്കാം.'), ('V', 'wide', 'സ്ഥാപനത്തിന്റെ വിവരങ്ങൾ എപ്പോഴും കൈവശമുണ്ടാകും.')],
 'ബിസിനസ് വിവരങ്ങൾ\nഎപ്പോഴും ഒപ്പമുണ്ടാകും.', topics.CTAS['dash'][0], theme='faq',
 cap_ml='വ്യത്യസ്ത ഡാറ്റ സോഴ്സുകളിൽ നിന്നുള്ള വിവരങ്ങൾ ഒരൊറ്റ ഡാഷ്ബോർഡിൽ കാണാം. ബിസിനസ്സ് നിയന്ത്രണം എളുപ്പമാക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് ഡാഷ്ബോർഡ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Connect various data sources into a single dashboard interface. Keep your multi-branch records organised. Want to simplify your reports?',
 cap_mg='Vyakthyastha data sources oru dashboard-il kaanaam. Business control eluppamaakku. Kooduthal vivarangal ariyaamoo?')

duo('dbd030', 'trader', 'B', 'teashop', 'സ്റ്റോക്ക് വിവരങ്ങൾ\nസ്ക്രീനിൽ എങ്ങനെ കാണാം?', [('A', 'wide', 'വിഷ്ണൂ, കച്ചവടത്തിലെ സ്റ്റോക്ക് വിവരങ്ങൾ അറിയാൻ വൈകുന്നുണ്ടോ?'), ('V', 'V', 'അനൂ, എല്ലാ ദിവസവും കണക്കുകൾ പരിശോധിക്കാറുണ്ടോ?'), ('A', 'A', 'ഡാഷ്ബോർഡ് ഉപയോഗിച്ചാൽ സ്റ്റോക്ക് ഡാറ്റ എപ്പോഴും ലഭ്യമാകും.'), ('V', 'wide', 'വ്യാപാരം കൂടുതൽ കാര്യക്ഷമമാക്കാൻ ഇത് സഹായിക്കും.')],
 'കൃത്യമായ കണക്കുകൾ\nമികച്ച വളർച്ച തരും.', topics.CTAS['dash'][0], theme='new',
 cap_ml='വ്യാപാരികൾക്ക് സ്റ്റോക്ക് വിവരങ്ങൾ എളുപ്പത്തിൽ മനസ്സിലാക്കാൻ ഡാഷ്ബോർഡ് സഹായിക്കും. എല്ലാ ഡാറ്റയും വിരൽത്തുമ്പിൽ. സംശയങ്ങൾ കമന്റിൽ ചോദിക്കൂ.',
 cap_en='Keep check on your trade inventory and stock data with custom dashboards. Access reports on your phone anytime. Do you monitor stock live?',
 cap_mg='Traders-nu stock data dashboard vazhi kaanaam. Data phone-il eppozhum kittum. Ningal stock live aayi nokkaarundo?')

