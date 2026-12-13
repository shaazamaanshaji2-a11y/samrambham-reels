# uiux: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd003', 'app_owner', 'A', 'office', 'യുഐയും യുഎക്സും തമ്മിൽ\nഎന്താണ് വ്യത്യാസം?', [('A', 'wide', 'രാഹുലേ, ആപ്പിൽ ഭംഗിയുള്ള കളറുകൾ ഉള്ളത് കൊണ്ട് മാത്രം കാര്യമില്ലേ?'), ('V', 'V', 'നേഹേ, കാണാൻ ഭംഗിയുള്ളത് യുഐ, ഉപയോഗിക്കാൻ എളുപ്പമുള്ളത് യുഎക്സ്.'), ('A', 'A', 'ആളുകൾക്ക് കാര്യങ്ങൾ പെട്ടെന്ന് ചെയ്യാൻ സാധിക്കണം അല്ലേ?'), ('V', 'wide', 'അതെ, ലളിതമായ ഡിസൈനാണ് നല്ല ആപ്പിന്റെ അടിത്തറ.')],
 'ഡിസൈൻ എന്നാൽ കളർ മാത്രമല്ല\nഎളുപ്പത്തിൽ ഉപയോഗിക്കലുമാണ്', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='ആപ്പ് നിർമ്മിക്കുമ്പോൾ യുഐ ഒപ്പം യുഎക്സും വളരെ പ്രധാനമാണ്. ഉപഭോക്താക്കൾക്ക് ഉപയോഗിക്കാൻ എളുപ്പമുള്ള ഡിസൈൻ തിരഞ്ഞെടുക്കുക. നിങ്ങളുടെ ആപ്പ് ഡിസൈൻ മെച്ചപ്പെടുത്താൻ ആഗ്രഹിക്കുന്നുണ്ടോ?',
 cap_en='Understanding the difference between UI and UX is critical for your mobile app. Focus on user simplicity alongside visual appeal. Do you want to optimize your app design?',
 cap_mg='App nirmikkumbol UI oppam UX-um valare pradhanamaanu. Upabhokthakkalkk use cheyyaan eluppamulla design thiranjeduLabor. Ningalude app design improve cheyyaan aagrahikkunnundo?')

duo('uxd006', 'nri_business', 'B', 'gulfoffice', 'ചെറിയ ഫോണിലും നിങ്ങളുടെ\nവെബ്സൈറ്റ് വ്യക്തമാണോ?', [('A', 'wide', 'ആസിഫേ, മൊബൈലിൽ വെബ്സൈറ്റ് തുറക്കുമ്പോൾ അക്ഷരങ്ങൾ ചെറുതായി കാണുന്നു.'), ('V', 'V', 'ഷഹാനേ, ചെറിയ ഫോണുകളിലും വായിക്കാവുന്ന ഡിസൈനാണ് വേണ്ടത്.'), ('A', 'A', 'അതിന് എന്താണ് പ്രത്യേകം ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'എല്ലാ സ്ക്രീനിലും ഒരുപോലെ വർക്ക് ചെയ്യുന്ന ലേഔട്ട് വേണം.')],
 'എല്ലാ ഫോണിലും തെളിയുന്ന\nലേഔട്ട് ഉറപ്പാക്കൂ', topics.CTAS['uiux'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് വെബ്സൈറ്റ് എല്ലാവിധ മൊബൈൽ സ്ക്രീനുകളിലും വ്യക്തമായി കാണാൻ സാധിക്കണം. മികച്ച ലേഔട്ട് ഉപഭോക്താക്കൾക്ക് കൂടുതൽ സംതൃപ്തി നൽകും. വെബ്സൈറ്റ് പരിശോധിച്ച് മെച്ചപ്പെടുത്താൻ താല്പര്യമുണ്ടോ?',
 cap_en='Ensure your online shop looks perfect across all mobile screen sizes. Consistent dynamic layouts lead to better user retention. Want to evaluate your mobile site layout?',
 cap_mg='Ningalude business website ellavidha mobile screen-kalilum vyakthamayi kaanaan saadhikkanam. Mikacha layout upabhokthaakkalkk kooduthal samthrupthi nalkum. Website parishodhichu improve cheyyaan thaalparyamundo?')

