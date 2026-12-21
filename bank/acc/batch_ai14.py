# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd030', 'nil_filer', 'A', 'shop', 'സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി\nറിട്ടേൺ ഫയൽ ചെയ്യണോ?', [('A', 'wide', 'സുരേഷേ, കടയിൽ സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും ചെയ്യണം, വിൽപന ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ നൽകണം.'), ('A', 'A', 'അത് നിർബന്ധമാണോ?'), ('V', 'wide', 'അതെ, കണക്കുകൾ കൃത്യമായി നൽകിയില്ലെങ്കിൽ പിഴ വരാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ വഴി ഫയൽ ചെയ്യാൻ കഴിയാതെ വരും.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ എല്ലാ റിട്ടേണുകളും ശരിയാക്കാം.')],
 'വിൽപന ഇല്ലെങ്കിലും\nറിട്ടേൺ മറക്കരുത്', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കച്ചവടം ഇല്ലാത്ത മാസങ്ങളിലും ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതുണ്ട്. ഇത് എങ്ങനെയെന്ന് അറിയാൻ ഈ റീൽ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='GST returns are mandatory even with zero sales. Send this to a business friend who needs to know.',
 cap_mg='sales illenkilum gst return file cheyyanam. ithu friendinu send cheythu kodukku.')

duo('acd031', 'notice_holder', 'B', 'office', 'മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ\nചെയ്യാൻ പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, പറ്റും, എന്നാൽ മൂന്ന് വർഷത്തിലധികം പഴക്കമുള്ളവ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും.'), ('A', 'A', 'പെട്ടെന്ന് തന്നെ ഫയൽ ചെയ്യുന്നതല്ലേ നല്ലത്?'), ('V', 'wide', 'അതെ, കൃത്യസമയത്ത് ചെയ്തില്ലെങ്കിൽ വലിയ തുക പിഴ വരാം.'), ('V', 'V', 'സെയിൽസ് ഫിഗറുകൾ ജിഎസ്ടിആർ വണ്ണിൽ നിന്ന് ലോക്ക് ആകുകയും ചെയ്യും.'), ('A', 'wide', 'ഞാൻ ബാക്കി റിട്ടേണുകൾ ഉടൻ പരിശോധിക്കാം.')],
 'മുടങ്ങിയ കണക്കുകൾ\nഉടൻ ശരിയാക്കൂ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='കാലാവധി കഴിഞ്ഞ ജിഎസ്ടി റിട്ടേണുകൾ പിന്നീട് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ബിസിനസ് ചെയ്യുന്ന പ്രവാസിയായ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Pending GST returns and portal restrictions. Share this with your business partner in the Gulf.',
 cap_mg='pending gst returns pularkkunna munpu shariyakku. ithu ni unte friendinu send cheyoo.')

duo('act032', 'freelancer_itr', 'A', 'home', '3 കാര്യം: ഫ്രീലാൻസർ ഐടിആർ ഫയൽ ചെയ്യാൻ', [('A', 'wide', 'അരുണേ, ഫ്രീലാൻസർക്ക് ഐടിആർ ഫയൽ ചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം നിങ്ങളുടെ ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റും വരുമാന വിവരങ്ങളും എടുക്കുക.'), ('A', 'A', 'രണ്ടാമത് എന്താണ് വേണ്ടത്?'), ('V', 'wide', 'ചെലവുകളുടെ രേഖകളും ടാക്സ് ഡിഡക്ഷൻ വിവരങ്ങളും സൂക്ഷിക്കുക.'), ('V', 'V', 'മൂന്നാമതായി പുതിയ ടാക്സ് നിയമങ്ങൾ അനുസരിച്ച് പ്രിസംപ്ടീവ് ടാക്സേഷൻ നോക്കാം.'), ('A', 'wide', 'ഞാൻ ഈ രേഖകളെല്ലാം ഇന്ന് തന്നെ റെഡിയാക്കാം.')],
 'ഫ്രീലാൻസർ ഐടിആർ\nകൃത്യമായി നൽകാം', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസർമാർ ഐടിആർ ഫയൽ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ഫ്രീലാൻസ് ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important points for freelancers filing ITR under the new tax rules. Send this to a freelancer friend.',
 cap_mg='freelancer itr file cheyyane 3 karyangal. ithu oru freelancer friendinu send cheythu kodukku.')

