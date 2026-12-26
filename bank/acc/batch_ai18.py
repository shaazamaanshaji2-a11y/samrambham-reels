# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd041', 'small_trader_acc', 'A', 'shop', 'സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി\nറിട്ടേൺ ഫയൽ ചെയ്യണോ?', [('A', 'wide', 'സുരേഷേ, സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും ചെയ്യണം, അതിനെയാണ് നിൽ റിട്ടേൺ എന്ന് വിളിക്കുന്നത്.'), ('A', 'A', 'കച്ചവടം നടക്കാത്ത മാസവും ഇത് കൊടുക്കണോ?'), ('V', 'wide', 'അതെ, അഞ്ച് രൂപയുടെ പോലും കച്ചവടം ഇല്ലെങ്കിലും ഇത് നിർബന്ധമാണ്.'), ('V', 'V', 'മുടങ്ങിയാൽ പിന്നീട് പോർട്ടലിൽ തടസ്സങ്ങൾ വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ തന്നെ ശരിയാക്കാം.')],
 'കച്ചവടമില്ലെങ്കിലും റിട്ടേൺ വേണം\nസമയത്ത് ചെയ്യാം', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കച്ചവടം ഇല്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതുണ്ട്. ഈ വിവരം നിങ്ങളുടെ കച്ചവടക്കാരായ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='GST returns are mandatory even with nil sales. Send this to your business friends.',
 cap_mg='Kachavadam illengilum GST return file cheyyanam. Indivaram kachavadamulla friendsinu ayachukodukku.')

duo('acd042', 'notice_holder', 'A', 'office', 'മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ\nചെയ്യാൻ പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, പറ്റും, എന്നാൽ മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും.'), ('A', 'A', 'പഴയ കണക്കുകൾ എല്ലാം ഒന്നിച്ച് തീർക്കാമോ?'), ('V', 'wide', 'കഴിഞ്ഞ ജൂലൈ മുതൽ കർശന നിയമങ്ങൾ വന്നിട്ടുണ്ട്.'), ('V', 'V', 'വൈകിയാൽ പിഴയും മറ്റു പ്രശ്നങ്ങളും വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'ഞാൻ ബാക്കി കണക്കുകൾ ഉടൻ നോക്കാം.')],
 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ\nപോർട്ടൽ ബ്ലോക്കാകും', topics.CTAS['acc'][1], theme='crm',
 cap_ml='വർഷങ്ങളായി മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഉടൻ ശരിയാക്കുക. ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Clear pending GST returns before the portal blocks them. Send this to your entrepreneur friend.',
 cap_mg='Varshangalay mudangiya GST return shariyakku. Indivaram puthiya business thudangunna suhruthinu ayachukodukku.')

duo('act043', 'freelancer_itr', 'A', 'cafe', '3 കാര്യം: ഫ്രീലാൻസർ ഐടിആർ ഫയൽ ചെയ്യാൻ', [('A', 'wide', 'റോഷാ, 3 കാര്യം: ഫ്രീലാൻസർ ഐടിആർ ഫയൽ ചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം നിങ്ങളുടെ ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റ് എടുക്കണം.'), ('A', 'A', 'രണ്ടാമത് എന്താണ് വേണ്ടത്?'), ('V', 'wide', 'വരുമാനത്തിന്റെ കൃത്യമായ കണക്കുകൾ വേണം.'), ('V', 'V', 'പുതിയ നിയമപ്രകാരം ടാക്സ് വർഷത്തിലെ വിവരങ്ങൾ ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'ഞാൻ ഈ രേഖകൾ എല്ലാം തയ്യാറാക്കാം.')],
 'ഫ്രീലാൻസർമാർക്ക് ഐടിആർ\nകൃത്യമായി ഫയൽ ചെയ്യാം', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസർമാർ ഐടിആർ ഫയൽ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം ഫ്രീലാൻസർ ആയ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things for freelancers filing ITR. Send this to your freelancer friend.',
 cap_mg='Freelancers ITR file cheyyumbozha shraddikkenda karyangal. Indivaram freelancer aya suhruthinu ayachukodukku.')

