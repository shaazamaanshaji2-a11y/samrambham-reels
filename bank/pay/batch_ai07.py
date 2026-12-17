# pay: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd015', 'twenty_staff', 'B', 'office', 'എത്ര സ്റ്റാഫ് ആയാൽ പിഎഫ് നിർബന്ധമാകും?', [('A', 'wide', 'രാഹുലേ, ഞങ്ങളുടെ സ്ഥാപനത്തിൽ ജീവനക്കാരുടെ എണ്ണം കൂടുന്നു, എപ്പോഴാണ് പിഎഫ് എടുക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, ഇരുപത് ജീവനക്കാർ ആയാൽ സ്ഥാപനം പിഎഫിൽ രജിസ്റ്റർ ചെയ്യണം.'), ('A', 'A', 'പത്തുപേർ ഉള്ളപ്പോൾ തന്നെ പിഎഫ് രജിസ്ട്രേഷൻ വേണ്ടിവരുമോ?'), ('V', 'wide', 'പത്തുപേരാകുമ്പോൾ ഇഎസ്ഐ രജിസ്ട്രേഷനാണ് നിർബന്ധമാകുന്നത്.'), ('V', 'V', 'നിയമങ്ങൾ കൃത്യമായി പാലിച്ചാൽ ഭാവിയിലെ ലേബർ പരിശോധനകൾ ഒഴിവാക്കാം.'), ('A', 'wide', 'അപ്പോ പിഎഫും ഇഎസ്ഐയും കൃത്യ സമയത്ത് തന്നെ രജിസ്റ്റർ ചെയ്യണം.')],
 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാർക്ക് അയക്കൂ', topics.CTAS['pay'][1], theme='faq',
 cap_ml='കേരളത്തിൽ ബിസിനസ് നടത്തുന്നവർ പിഎഫ്, ഇഎസ്ഐ നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം. ജീവനക്കാരുടെ എണ്ണം അടിസ്ഥാനമാക്കിയാണ് ഇത് നിർബന്ധമാകുന്നത്. പുതിയ കടയോ ബിസിനസ്സോ തുടങ്ങുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Kerala business owners must know EPF and ESIC registration rules based on employee count. Share this with a friend starting a new shop.',
 cap_mg='Keralathil business nadathunnavar EPF, ESIC niyamangal arinjirikkanam. Pudiya kada thudangunna koottukarkku ithu ayachu kodukku.')

duo('pyd016', 'new_hires_incentive', 'B', 'teashop', 'പുതിയ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ\nആനുകൂല്യം ഉണ്ടോ?', [('A', 'wide', 'വിഷ്ണൂ, പുതിയ ആളുകളെ സ്ഥാപനത്തിലേക്ക് നിയമിക്കുമ്പോൾ എന്തെങ്കിലും കേന്ദ്ര ആനുകൂല്യം ലഭിക്കുമോ?'), ('V', 'V', 'അനൂ, ഇപിഎഫ്ഒ രജിസ്ട്രേഷൻ ഉള്ള തൊഴിൽ ഉടമകൾക്ക് പിഎം വിബിആർവൈ പദ്ധതി വഴി ആനുകൂല്യം ലഭിക്കും.'), ('A', 'A', 'അതിന് എന്തൊക്കെ നിബന്ധനകൾ ആണ് ഉള്ളത്?'), ('V', 'wide', 'പുതിയ ജീവനക്കാരെ കുറഞ്ഞത് ആറുമാസമെങ്കിലും ജോലിയിൽ തുടർച്ചയായി നിലനിർത്തണം.'), ('V', 'V', 'ഓരോ ജീവനക്കാരന്റെയും ശമ്പള സ്ലാബ് അനുസരിച്ചാണ് രണ്ടു വർഷത്തേക്ക് ആനുകൂല്യം ലഭിക്കുക.'), ('A', 'wide', 'എന്നാൽ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകി പുതിയ ആളുകളെ രജിസ്റ്റർ ചെയ്യാം.')],
 'നിയമനങ്ങൾ കൃത്യമാക്കൂ\nആനുകൂല്യം ഉറപ്പാക്കൂ', topics.CTAS['pay'][1], theme='new',
 cap_ml='കേരളത്തിൽ പുതിയ ജീവനക്കാരെ എടുക്കുന്ന ബിസിനസ് ഉടമകൾക്ക് പിഎം വിബിആർവൈ പദ്ധതി വഴി ലഭിക്കുന്ന ആനുകൂല്യങ്ങൾ അറിയാമോ? ലേബർ നിയമങ്ങൾ പാലിക്കുന്നത് ബിസിനസ് വളർച്ചയ്ക്ക് സഹായകരമാണ്. കൂടുതൽ വിവരങ്ങൾക്കായി കമന്റ് ചെയ്യൂ?',
 cap_en='Kerala business owners hiring new staff can benefit from PM-VBRY scheme under EPFO. Are you utilizing government incentives for new hires?',
 cap_mg='Keralathil pudiyastaffine edukkumbol PM-VBRY padhathi vazhi aanukooolyam kittumo? Kooduthal vivarangalkkayi comment cheyyu?')

duo('pyt017', 'salary_split', 'B', 'shop', '3 കാര്യം: ശമ്പള വിഹിതം\nനിർണ്ണയിക്കുമ്പോൾ', [('A', 'wide', 'സുരേഷേ, സ്റ്റാഫിന്റെ ശമ്പളം വിഭജിച്ച് നിശ്ചയിക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ബിനൂ, ആദ്യമായി ജീവനക്കാരുടെ അലവൻസുകൾ ആകെ ശമ്പളത്തിന്റെ അമ്പത് ശതമാനത്തിൽ കൂടരുത്.'), ('A', 'A', 'അതിൽ കൂടുതൽ വന്നാൽ എന്താണ് സംഭവിക്കുക?'), ('V', 'wide', 'അമ്പത് ശതമാനത്തിൽ കൂടുതൽ വരുന്ന അലവൻസ് തുക അടിസ്ഥാന ശമ്പളത്തിലേക്ക് കൂട്ടിച്ചേർക്കും.'), ('V', 'V', 'എല്ലാ ജീവനക്കാർക്കും കൃത്യമായ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകാൻ ഓർക്കുക.'), ('A', 'wide', 'എന്നാൽ പേറോൾ ഘടന ഇന്നുതന്നെ പുനഃപരിശോധിക്കാം.')],
 'ശമ്പളം കൃത്യമായി നൽകൂ\nനിയമപ്രശ്നങ്ങൾ ഒഴിവാക്കൂ', topics.CTAS['pay'][0], theme='tip',
 cap_ml='ബിസിനസ് സ്ഥാപനങ്ങളിൽ ജീവനക്കാരുടെ ശമ്പളം വിഭജിക്കുമ്പോൾ ലേബർ കോഡ് അനുസരിച്ചുള്ള നിയമങ്ങൾ പാലിക്കണം. അലവൻസുകൾ നിശ്ചിത പരിധിയിൽ കൂടിയാൽ പിഎഫ് കണക്കാക്കുന്ന രീതി മാറും. നിങ്ങളുടെ പേറോൾ ഘടന ശരിയാണോ?',
 cap_en='When structuring staff salary in your Kerala business, follow Labour Code rules on allowances limit. Is your payroll structure compliant?',
 cap_mg='Business sthapanangalil staffinte salary vibhajikkumbol Labour Code niyamangal paalikkanam. Ningalude payroll structure krithyamaano?')

