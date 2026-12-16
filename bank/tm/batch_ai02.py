# tm: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd004', 'd2c_brand', 'B', 'office', 'ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് പേര് ആരെങ്കിലും കോപ്പി ചെയ്താൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, ആദ്യമേ ട്രേഡ്മാർക്ക് രജിസ്റ്റർ ചെയ്തിട്ടുണ്ടോ എന്ന് നോക്കൂ.'), ('A', 'A', 'എന്നാൽ രജിസ്റ്റർ ചെയ്തിട്ടില്ലെങ്കിൽ?'), ('V', 'wide', 'ഫയൽ ചെയ്യുമ്പോൾ ക്ലാസ്സ് 45 ല്\u200d 10 വർഷം സാധൂകരിക്കും.'), ('V', 'V', 'ഇത് ചെയ്യാതെ ഇരിക്കുന്നത് ബ്രാൻഡ് നഷ്\u200dടം വരുത്താം, മറ്റാർക്കും അതുപയോഗിക്കാൻ കഴിയും.'), ('A', 'wide', 'ഇപ്പോൾ തന്നെ രജിസ്റ്റർ ചെയ്യാം.')],
 'ട്രേഡ്മാർക്ക് ഇല്ലാതെ\nബ്രാൻഡ് നഷ്ടം', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ട്രേഡ്മാർക്കിന്റെ പ്രാധാന്യം അറിയാൻ, ലൈസൻസ്, ജി എസ് ടി, എഫ് എസ് എസ് എ ഐ, ട്രേഡ്മാർക്ക്, ലോൺ എന്നിവയെക്കുറിച്ച് മനസ്സിലാക്കൂ. ഇത് നിങ്ങളുടെ ബിസിനസിനു എത്രമാത്രം സഹായിക്കും? നിങ്ങൾ പങ്കിടാൻ ആഗ്രഹിക്കുമോ?',
 cap_en='Understanding the importance of trademarks, along with license, GST, FSSAI, trademarks, and loans, is crucial. How much can this help your business? Would you like to share this?',
 cap_mg='Trademarkinte pradhanyam ariyan, license, GST, FSSAI, trademark, loan enniva kurichum manassilakuka. Ith businessinu entha sahayikkum? Ningal share cheyyan interestundo?')

duo('tmd005', 'food_brand', 'B', 'cafe', 'ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്ത്\nവ്യത്യാസം?', [('A', 'wide', 'റോഷാ, ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിൽ എന്ത് വ്യത്യാസം?'), ('V', 'V', 'ആൽവിനേ, ടിഎം ഫയൽ ചെയ്തതിനു ശേഷം ഉടൻ ഉപയോഗിക്കാം, ആർ രജിസ്റ്റർ ചെയ്തതിന് ശേഷം മാത്രം.'), ('A', 'A', 'അതായത് എനിക്ക് ഉടൻ ഉപയോഗിക്കാൻ കഴിയുമോ?'), ('V', 'wide', 'അതെ, പക്ഷേ രജിസ്റ്റർ ചെയ്യാത്തപക്ഷം മറ്റുള്ളവർക്കും അതേ പേര് ഉപയോഗിക്കാൻ കഴിയും.'), ('V', 'V', 'റജിസ്ട്രേഷൻ ഇല്ലാതെ, 10 വർഷം സാധൂകരിക്കില്ല, ക്ലാസ് 45 വരെ മാത്രം.'), ('A', 'wide', 'ഇനി രജിസ്ട്രേഷൻ ചെയ്യാൻ തുടങ്ങാം.')],
 'ടിഎം ഉടൻ ഉപയോഗം\nആർ രജിസ്ട്രേഷൻ ശേഷമേ', topics.CTAS['tm'][0], theme='new',
 cap_ml='ടിഎം ചിഹ്നവും ആർ ചിഹ്നവും തമ്മിലുള്ള വ്യത്യാസം മനസ്സിലാക്കാൻ, ലൈസൻസ്, ജി എസ് ടി, എഫ് എസ് എസ് എ ഐ, ട്രേഡ്മാർക്ക്, ലോൺ എന്നിവയെക്കുറിച്ച് അറിയൂ. ഇത് നിങ്ങളുടെ ബിസിനസിന് എത്രമാത്രം സഹായിക്കും? നിങ്ങൾ പങ്കിടാൻ ആഗ്രഹിക്കുമോ?',
 cap_en='Understanding the difference between TM and R symbols, along with license, GST, FSSAI, trademarks, and loans, is essential. How can this help your business? Would you like to share this?',
 cap_mg='TM chihnanum R chihnanum madhyile vyayatham manassilakuka, license, GST, FSSAI, trademark, loan enniva kurichum. Ith businessinu entha sahayikkum? Ningal share cheyyan interestundo?')

duo('tmt006', 'salon_clinic', 'B', 'teashop', 'ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന് മുമ്പ്\nഎന്ത് നോക്കണം?', [('A', 'wide', 'വിഷ്ണൂ, ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന് മുമ്പ് എന്ത് നോക്കണം?'), ('V', 'V', 'അനൂ, ആദ്യം നിങ്ങളുടെ ബിസിനസ് ക്ലാസ്സുകൾ പരിശോധിക്കണം, 45 ക്ലാസ്സുകൾ.'), ('A', 'A', 'എന്താണ് ക്ലാസ്സ് 45?'), ('V', 'wide', 'അത് സാധനങ്ങളും സേവനങ്ങളും ഉൾപ്പെടുന്ന 45 വിഭാഗങ്ങളാണ്, നിങ്ങളുടെ ഉൽപ്പന്നം ഏത് വിഭാഗത്തിൽ വരുമെന്ന് നോക്കണം.'), ('V', 'V', 'അത് തീരുമാനിച്ചാൽ ഫയൽ ചെയ്യാം, 30 ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം, 4 മാസത്തിനുള്ളിൽ എതിര്\u200dപ്പുകൾ വരാം.'), ('A', 'A', 'ഇത് ശ്രദ്ധിക്കാതെ പോയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'wide', 'മറ്റാർക്കും അതേ പേര് ഉപയോഗിക്കാൻ കഴിയും, ബ്രാൻഡ് നഷ്ടപ്പെടാം.'), ('A', 'wide', 'ഇനി ക്ലാസ്സ് പരിശോധിച്ച് ഫയൽ ചെയ്യും.')],
 'ക്ലാസ്സ് പരിശോധിച്ച്\nഫയൽ ചെയ്യുക', topics.CTAS['tm'][0], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ചെയ്യുന്നതിന് മുമ്പ്, ലൈസൻസ്, ജി എസ് ടി, എഫ് എസ് എസ് എ ഐ, ട്രേഡ്മാർക്ക്, ലോൺ എന്നിവയെക്കുറിച്ച് മനസ്സിലാക്കൂ. ഇത് നിങ്ങളുടെ ബിസിനസിന് എത്രമാത്രം സഹായിക്കും? നിങ്ങൾ പങ്കിടാൻ ആഗ്രഹിക്കുമോ?',
 cap_en='Before filing a trademark, understand license, GST, FSSAI, trademarks, and loans. How much can this help your business? Would you like to share this?',
 cap_mg='Trademark cheyyunnathinu munpe, license, GST, FSSAI, trademark, loan enniva kurichum manassilakuka. Ith businessinu entha sahayikkum? Ningal share cheyyan interestundo?')

