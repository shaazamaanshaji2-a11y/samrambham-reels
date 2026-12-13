# fix: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fxd015', 'no_mobile_view', 'A', 'cafe', 'വെബ്സൈറ്റ് മൊബൈലിൽ\nശരിയായി കാണുന്നുണ്ടോ?', [('A', 'wide', 'റോഷാ, ഫോണിൽ നോക്കുമ്പോൾ സൈറ്റിലെ അക്ഷരങ്ങൾ ചെറുതാണ്.'), ('V', 'V', 'ആൽവിനേ, റെസ്പോൺസീവ് ഡിസൈൻ ഇല്ലാത്തത് കൊണ്ടാണോ?'), ('A', 'A', 'സ്ക്രീൻ സൈസ് മാറുന്നതിന് അനുസരിച്ച് ലേഔട്ട് മാറണം.'), ('V', 'wide', 'മൊബൈലിൽ നോക്കുന്നവരാണ് ഇപ്പോൾ കൂടുതൽ.')],
 'മൊബൈൽ വ്യൂ\nനിർബന്ധമാണ്', topics.CTAS['fix'][0], theme='new',
 cap_ml='മൊബൈൽ ഫോണിൽ വെബ്സൈറ്റ് കൃത്യമായി കാണുന്നുണ്ടോ എന്ന് ഉറപ്പുവരുത്തുക. റെസ്പോൺസീവ് ഡിസൈൻ ഉണ്ടെങ്കിൽ മാത്രമേ എല്ലാ സ്ക്രീനിലും സൈറ്റ് ഭംഗിയായി വരൂ. നിങ്ങളുടെ സൈറ്റ് ഫോണിൽ നോക്കിയോ?',
 cap_en='Ensure your website looks perfect on mobile devices. Responsive design allows the layout to adjust to any screen size. Does your site work well on mobile?',
 cap_mg='Mobile phonil website krithyamaayi kaanunnundo ennu urappuvaruthuka. Responsive design undenkil maathrame ella screen-ilum site bhangiyaayi varoo. Ningalude site phonil nokkiyo?')

duo('fxd016', 'hacked_worry', 'B', 'home', 'പാഡ്\u200cലോക്ക് ഇല്ലാത്ത വെബ്സൈറ്റ്:\nപ്രശ്നം എന്താണ്?', [('A', 'wide', 'അരുണേ, സൈറ്റിന്റെ പേരിന് അടുത്ത് ചുവന്ന മാർക്ക് കാണിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, എച്ച് ടി ടി പി എസ് ഇല്ലാത്തത് കൊണ്ടാണോ?'), ('A', 'A', 'സെക്യൂരിറ്റി സർട്ടിഫിക്കറ്റ് ഇല്ലാത്തത് ഡാറ്റ റിസ്കിലാക്കും.'), ('V', 'wide', 'ലോക്ക് ചിഹ്നം ഇല്ലെങ്കിൽ കസ്റ്റമേഴ്സിന് വിശ്വാസം വരില്ല.')],
 'സെക്യൂരിറ്റിക്ക്\nഎച്ച് ടി ടി പി എസ് വേണം', topics.CTAS['fix'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റുകളിൽ എച്ച് ടി ടി പി എസ് അഥവാ പാഡ്\u200cലോക്ക് ചിഹ്നം ഉണ്ടെന്ന് ഉറപ്പാക്കുക. ഇത് വെബ്സൈറ്റിലെ വിവരങ്ങൾ സുരക്ഷിതമാക്കാൻ സഹായിക്കും. നിങ്ങളുടെ സൈറ്റിൽ ഇതില്ലേ?',
 cap_en='Make sure your website has HTTPS and the padlock icon. This helps in securing data between the user and the server. Is your site secured?',
 cap_mg='Websitukalil HTTPS athava padlock chihnam undennu urappaakkuka. Ithu websitile vivarangal surakshithamaakkan sahaayikkum. Ningalude sitil ithille?')

duo('fxd019', 'slow_website', 'B', 'teashop', 'വെബ്സൈറ്റ് ലോഡ് ആകാൻ\nതാമസമെടുക്കുന്നുണ്ടോ?', [('A', 'wide', 'വിഷ്ണൂ, കസ്റ്റമർ സൈറ്റിൽ കയറുമ്പോൾ ബ്ലാങ്ക് സ്ക്രീൻ കാണുന്നു.'), ('V', 'V', 'അനൂ, ഹോസ്റ്റിംഗ് സർവർ എവിടെയാണെന്ന് നോക്കിയിട്ടുണ്ടോ?'), ('A', 'A', 'സർവർ ലൊക്കേഷനും കോഡിംഗും വേഗതയെ ബാധിക്കുന്ന കാര്യമാണ്.'), ('V', 'wide', 'സ്പീഡ് കുറഞ്ഞാൽ ബിസിനസ് കുറയാൻ സാധ്യതയുണ്ട്.')],
 'വേഗത കുറഞ്ഞാൽ\nബിസിനസ് കുറയും', topics.CTAS['fix'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റിന്റെ വേഗത ബിസിനസിനെ നേരിട്ട് ബാധിക്കും. സർവർ ലൊക്കേഷനും വെബ്സൈറ്റ് കോഡിംഗും വേഗത തീരുമാനിക്കുന്ന ഘടകങ്ങളാണ്. നിങ്ങളുടെ വെബ്സൈറ്റ് സ്പീഡ് ചെക്ക് ചെയ്തോ?',
 cap_en='Website speed directly impacts your business. Server location and coding quality determine how fast it loads. Have you checked your website speed?',
 cap_mg='Websitinte vegatha businessine nerittu baadhikkum. Server location-um website coding-um vegatha theerumaanikkunna ghadakangalaanu. Ningalude website speed check cheytho?')

duo('fxt020', 'hacked_worry', 'B', 'classroom', '3 കാര്യം:\nവെബ്സൈറ്റ് സുരക്ഷിതമാക്കാൻ', [('A', 'wide', 'ആദർശേ, സൈറ്റ് ഹാക്ക് ചെയ്യപ്പെടുമെന്ന് പേടിയുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, എച്ച് ടി ടി പി എസ്, ലോഗിൻ സെക്യൂരിറ്റി, ബാക്കപ്പ് ഇവ നോക്കൂ.'), ('A', 'A', 'ഓരോ വെബ്സൈറ്റിന്റെയും ആവശ്യങ്ങൾ അനുസരിച്ച് ഇത് മാറും.'), ('V', 'wide', 'ഈ കാര്യങ്ങൾ ഡെവലപ്പറോട് ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'സുരക്ഷ\nആദ്യം നോക്കുക', topics.CTAS['fix'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റ് സുരക്ഷിതമായിരിക്കാൻ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. എച്ച് ടി ടി പി എസ് സർട്ടിഫിക്കറ്റ്, സ്ട്രോങ്ങ് ലോഗിൻ, കൃത്യമായ ബാക്കപ്പ്. നിങ്ങളുടെ വെബ്സൈറ്റിൽ ഇവയെല്ലാം ഉണ്ടോ?',
 cap_en='Keep your website secure with these 3 tips: HTTPS certificate, strong login security, and regular backups. Does your website have all of these?',
 cap_mg='Website surakshithamaayirikkan ee 3 kaaryangal shradhikkuka. HTTPS certificate, strong login, krithyamaaya backup. Ningalude websitil ivayellam undo?')

