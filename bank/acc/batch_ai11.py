# acc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd023', 'nil_filer', 'B', 'shop', 'കച്ചവടം ഒന്നുമില്ലെങ്കിൽ ജിഎസ്റ്റി\nറിട്ടേൺ ചെയ്യണോ?', [('A', 'wide', 'സുരേഷേ, കട തുടങ്ങിയിട്ട് ഈ മാസം കച്ചവടം ഒന്നുമില്ല. ജിഎസ്റ്റി റിട്ടേൺ ചെയ്യണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും വേണം, ഇതിനെയാണ് നിൽ റിട്ടേൺ എന്ന് പറയുന്നത്.'), ('A', 'A', 'ഒരു വിൽപ്പനയും നടന്നിട്ടില്ലെങ്കിലും ഫയൽ ചെയ്യേണ്ടതുണ്ടോ?'), ('V', 'wide', 'അതെ, സമയത്ത് ഫയൽ ചെയ്തില്ലെങ്കിൽ വൈകുന്ന ഓരോ ദിവസത്തിനും പിഴ വരും.'), ('V', 'V', 'തുടർച്ചയായി ഫയൽ ചെയ്തില്ലെങ്കിൽ ജിഎസ്റ്റി രജിസ്ട്രേഷൻ റദ്ദാകാനും സാധ്യതയുണ്ട്.'), ('A', 'wide', 'എന്നാൽ ഇപ്പോൾ തന്നെ ഇത് കൃത്യമായി ഫയൽ ചെയ്യാം.')],
 'വ്യാപാരം ഇല്ലെങ്കിലും\nറിട്ടേൺ നൽകണം', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കേരളത്തിൽ ജിഎസ്റ്റി ബിസിനസ് ഉള്ളവർ കച്ചവടം ഇല്ലെങ്കിലും റിട്ടേൺ സമർപ്പിക്കണം. നിൽ റിട്ടേൺ വൈകിയാൽ പിഴ വരും. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Even with zero sales, GST nil returns must be filed on time in Kerala to avoid penalties. Share this with a shop owner friend.',
 cap_mg='Kachavadam illengilum GST return file cheyyano? Nil return samayathu cheythillel fine varum. Ee video shop thudangiya suhruthinu ayachu kodukkoo.')

duo('acd024', 'notice_holder', 'A', 'office', 'വർഷങ്ങളായി മുടങ്ങിയ ജിഎസ്റ്റി ഇനി\nകൊടുക്കാമോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ കുറച്ചു പഴയ ജിഎസ്റ്റി റിട്ടേണുകൾ മുടങ്ങിപ്പോയി. അത് ഇപ്പോൾ കൊടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, നിയമപ്രകാരം അവസാന തീയതി കഴിഞ്ഞ് മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടലിൽ അത് ബ്ലോക്ക് ആകും.'), ('A', 'A', 'മൂന്ന് വർഷത്തിനുള്ളിൽ ഉള്ളതാണെങ്കിലോ?'), ('V', 'wide', 'എങ്കിൽ വൈകിയുള്ള പിഴ ഒടുക്കി റിട്ടേൺ നൽകാൻ സാധിക്കും.'), ('V', 'V', 'പക്ഷേ 3B ചെയ്യും മുൻപ് ജിഎസ്റ്റിആർ വൺ കൃത്യമായി പരിശോധിച്ച് തിരുത്തണം.'), ('A', 'wide', 'ഞാൻ വേഗം ടാക്സ് ടീമുമായി സംസാരിച്ചു വഴി കണ്ടെത്താം.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='കേരളത്തിൽ ജിഎസ്റ്റി റിട്ടേണുകൾ മുടങ്ങിയവർ മൂന്ന് വർഷ പരിധി ഓർക്കുക. സമയം കഴിഞ്ഞാൽ ഫയലിംഗ് ബ്ലോക്ക് ആകും. ഈ വിവരങ്ങൾ ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയക്കൂ.',
 cap_en='Pending GST returns cannot be filed after 3 years from the due date. Send this important update to a friend starting a shop.',
 cap_mg='Mudangiya GST return 3 varsham kazhinjal file cheyyan pattilla. Ee karyam business thudangunna koottukaranu ayachu kodukkoo.')

duo('act025', 'freelancer_itr', 'B', 'home', '3 കാര്യം: ഫ്രീലാൻസർ ഐടിആർ ചെയ്യുമ്പോൾ', [('A', 'wide', 'അരുണേ, ഫ്രീലാൻസിംഗ് ചെയ്യുന്നവർ ഐടിആർ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റും ലഭിച്ച പേയ്\u200cമെന്റ് രേഖകളും ശേഖരിക്കണം.'), ('V', 'V', 'രണ്ടാമതായി ബിസിനസ് സംബന്ധമായ ചെലവുകൾക്ക് ബില്ലുകൾ സൂക്ഷിക്കണം.'), ('A', 'wide', 'നികുതി കണക്കാക്കാൻ വേറെ എന്തെങ്കിലും വേണോ?'), ('V', 'V', 'മൂന്നാമതായി പ്രെസംപ്റ്റീവ് ടാക്സേഷൻ രീതി നിങ്ങൾക്ക് അനുയോജ്യമാണോ എന്ന് പരിശോധിക്കണം.'), ('A', 'wide', 'എന്നാൽ വിവരങ്ങൾ എല്ലാം ശേഖരിച്ച് ഐടിആർ ചെയ്യാം.')],
 'കൃത്യമായ കണക്ക്\nനികുതി ലാഭിക്കും', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസ് ജോലികൾ ചെയ്യുന്നവർ ഐടിആർ ചെയ്യുമ്പോൾ പ്രധാന രേഖകൾ സൂക്ഷിക്കണം. വരുമാനവും ചെലവും കൃത്യമായി കണക്കാക്കാം. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ എഴുതൂ.',
 cap_en='Freelancers in Kerala must keep track of bank statements and expense bills for ITR filing. Comment ITR for support.',
 cap_mg='Freelancer ITR file cheyyumpol bank statementum billukalum sookshikkanam. Ningalute doubts comment cheyyoo.')

