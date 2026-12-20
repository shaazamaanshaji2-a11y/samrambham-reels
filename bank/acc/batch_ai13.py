# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd027', 'small_trader_acc', 'A', 'shop', 'സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി\nറിട്ടേൺ ഫയൽ ചെയ്യണോ?', [('A', 'wide', 'സുരേഷേ, കടയിൽ സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും ചെയ്യണം, ഇടപാടുകൾ ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ നൽകണം.'), ('A', 'A', 'അത് ചെയ്യേണ്ടതില്ലെന്നാണല്ലോ ഞാൻ കരുതിയത്.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ പിഴയും നോട്ടീസും വരാൻ സാധ്യത വളരെ കൂടുതലാണ്.'), ('V', 'V', 'പോർട്ടലിൽ കൃത്യസമയത്ത് ഇത് ചെയ്തില്ലെങ്കിൽ പിന്നീട് പ്രശ്നമാകും.'), ('A', 'wide', 'ഇത് ഉടൻ തന്നെ എന്റെ കടക്കാരൻ കൂട്ടുകാരന് അയച്ചു കൊടുക്കണം.')],
 'സെയിൽ ഇല്ലെങ്കിലും ജിഎസ്ടി,\nനിൽ റിട്ടേൺ നിർബന്ധമാണ്.', topics.CTAS['acc'][1], theme='faq',
 cap_ml='വ്യാപാരത്തിൽ വിൽപ്പന ഇല്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ നൽകേണ്ടതുണ്ട്. ഇത് ചെയ്യാതിരുന്നാൽ വരുന്ന പ്രശ്നങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. ഈ വിവരം നിങ്ങളുടെ കച്ചവടക്കാരനായ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Even with zero sales, GST returns must be filed to avoid penalties. Share this crucial information with your business owner friend.',
 cap_mg='Vyaaparathil vilpana illengilum GST return nalkendathundu. Ithu cheyyathirunnal varunna prashnangal enthennu nookkoo. Ee vivaram ningalude kachavadakkaraya koottukaranu ayachu kodukkoo.')

duo('acd028', 'notice_holder', 'A', 'office', 'മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ\nചെയ്യാൻ പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, വർഷങ്ങളായി മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, പറ്റും, പക്ഷെ പോർട്ടൽ നിയമങ്ങൾ ശ്രദ്ധിക്കേണ്ടതുണ്ട്.'), ('A', 'A', 'എത്ര നാളത്തെ കണക്കുകൾ വരെ നൽകാൻ സാധിക്കും?'), ('V', 'wide', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ആ വഴി ബ്ലോക്ക് ചെയ്യാറുണ്ട്.'), ('V', 'V', 'അതുകൊണ്ട് വൈകാതെ തന്നെ ബാക്കി ഉള്ളവ തീർക്കുക.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ അക്കൗണ്ടന്റിനെ ബന്ധപ്പെടാം.')],
 'മുടങ്ങിയ കണക്കുകൾ വേഗം തീർക്കൂ,\nബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാം.', topics.CTAS['acc'][1], theme='crm',
 cap_ml='മുടങ്ങി കിടക്കുന്ന ജിഎസ്ടി റിട്ടേണുകൾ പെട്ടെന്ന് തന്നെ ശരിയാക്കുന്നത് എങ്ങനെ? ഈ വിഷയം അറിയേണ്ട ആ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='How to clear pending GST returns before portal restrictions apply. Share this video with the friend who needs to know this.',
 cap_mg='Mudangi kidakkunna GST returnukal pettannu thanne sheriyaakkunnathu engane? Ee vishayam ariyenda aa suhruthinu ee video ayachu kodukkoo.')

duo('act029', 'freelancer_itr', 'A', 'cafe', '3 കാര്യം: ഫ്രീലാൻസർ ഐടിആർ ഫയൽ ചെയ്യാൻ', [('A', 'wide', 'റോഷാ, ഫ്രീലാൻസർമാർ ഐടിആർ ഫയൽ ചെയ്യുമ്പോൾ പ്രധാനമായും എന്തൊക്കെ വേണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം തന്നെ ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റും വരുമാന രേഖകളും കരുതുക.'), ('A', 'A', 'മറ്റെന്തെങ്കിലും പ്രധാനപ്പെട്ട രേഖകൾ ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'പാൻ കാർഡും ആധാർ ലിങ്ക് ചെയ്ത വിവരങ്ങളും നിർബന്ധമാണ്.'), ('V', 'V', 'പുതിയ നിയമപ്രകാരമുള്ള ടാക്സ് ഇയർ വിവരങ്ങൾ നോക്കി ചെയ്യുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഇനി മുതൽ ഞാൻ കൃത്യമായി ശ്രദ്ധിക്കാം.')],
 'ഫ്രീലാൻസർ ഐടിആർ ഫയൽ ചെയ്യാൻ,\nഈ മൂന്ന് കാര്യങ്ങൾ ഓർക്കുക.', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസറായി ജോലി ചെയ്യുന്നവർ ഐടിആർ ഫയൽ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ വിവരം ഫ്രീലാൻസറായ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential things freelancers need to keep in mind while filing their ITR. Send this to a freelancer friend.',
 cap_mg='Freelancer aayi joli cheyyunnavar ITR file cheyyumbol arinjirikkenda pradhana karyangal enthennu nokkoo. Ee vivaram freelancraya koottukaranu ayachu kodukkoo.')

