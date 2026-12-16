# acc: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd001', 'new_company_acc', 'B', 'office', 'മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ\nചെയ്യാൻ പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, ഞങ്ങളുടെ പുതിയ കമ്പനിക്ക് ജിഎസ്\u200cടി മുടങ്ങി, ഇപ്പോൾ ഫയൽ ചെയ്യാമോ?'), ('V', 'V', 'നേഹേ, മുടങ്ങിയ റിട്ടേൺ 3 വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും, അതിനകം ഫയൽ ചെയ്യണം.'), ('A', 'A', 'പക്ഷേ ഡാറ്റ ലോക്ക് ആയാൽ?'), ('V', 'wide', 'GSTR‑1‑ൽ ലോക്ക് ചെയ്ത വിൽപ്പന സംഖ്യ GSTR‑3B‑യിൽ തിരുത്താം, പക്ഷേ 3B‑യുടെ സമയം ശ്രദ്ധിക്കുക.'), ('V', 'V', 'പഴയ റിട്ടേണുകൾ ക്ലിയർ ചെയ്യാതെ പുതിയത് ഫയൽ ചെയ്താൽ ശിക്ഷ വരാം.'), ('A', 'wide', 'ഇത് Gulf‑ലെ എന്റെ സഹോദരന് അയക്കണം.')],
 'മുടങ്ങിയ റിട്ടേൺ സമയത്ത് ഫയൽ\nചെയ്യുക\nപോർട്ടൽ ബ്ലോക്ക് ഒഴിവാക്കൂ', topics.CTAS['acc'][0], theme='new',
 cap_ml='ജിഎസ്ടി, ലൈസൻസ്, ട്രേഡ് എന്നിവയുടെ പുതിയ കമ്പനി മാനേജ്മെന്റ് അറിയൂ. മുടങ്ങിയ റിട്ടേൺ സമയത്ത് ഫയൽ ചെയ്യണം. Gulf‑ലെ സഹോദരന് ഇത് അയക്കൂ.',
 cap_en='Learn how to manage GST and licence for a new company. File delayed returns promptly. Send this to your brother in the Gulf.',
 cap_mg='GST, licence, new company management ariyuka. Delayed return file cheyyuka. Gulf-lulla brother-ine send cheyy.')

duo('act002', 'freelancer_itr', 'A', 'home', 'ഫ്രീലാൻസർക്ക് ഐറ്റിആർ ഫയൽ ചെയ്യാൻ\nഎന്തൊക്കെ വേണം?', [('A', 'wide', 'അരുണേ, ഞാൻ ഫ്രീലാൻസർ, ഐറ്റിആർ ഫയലിനായി എന്തു രേഖകൾ വേണം?'), ('V', 'V', 'സ്നേഹേ, പാൻ കാർഡ്, ബാങ്ക് സ്റ്റേറ്റ്മെന്റ്, ഇൻവോയിസുകൾ, വരുമാന വിശദീകരണം എന്നിവ വേണ്ട.'), ('A', 'A', 'വരുമാനം കുറവാണെങ്കിൽ?'), ('V', 'wide', 'വരുമാനം 5 ലക്ഷം വരെ പ്രിസംപ്റ്റീവ് ടാക്സ് ഒഴിവാക്കാം, പക്ഷേ രേഖകൾ സൂക്ഷിക്കുക.'), ('V', 'V', 'പുതിയ ഇൻകം‑ടാക്സ് ആക്റ്റ് 2025‑ൽ 2026‑ൽ മാറിയതിനാൽ ഫോം നമ്പർ പരിശോധിക്കുക.'), ('A', 'wide', 'ഇപ്പോൾ എല്ലാ രേഖകളും കൂട്ടി ഫയൽ ചെയ്യാം.')],
 'രേഖകൾ തയ്യാറാക്കി ഫയൽ ചെയ്യുക\nപുതിയ നിയമം പരിശോധിക്കുക', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഐറ്റിആർ, ലൈസൻസ്, ഫ്രീലാൻസ് ബിസിനസ് സംബന്ധിച്ച അടിസ്ഥാനങ്ങൾ ഇവിടെ. രേഖകൾ തയ്യാറാക്കി ഫയൽ ചെയ്യൂ. നിങ്ങളുടെ ഫ്രീലാൻസ് കൂട്ടുകാരന് ഇത് അയക്കൂ.',
 cap_en='Basic steps for ITR and licence for freelancers. Gather documents and file. Send this to your freelancer buddy.',
 cap_mg='ITR, licence, freelance basics ivide. Documents ready cheythu file cheyyuka. Freelancer friend-ine send cheyy.')

