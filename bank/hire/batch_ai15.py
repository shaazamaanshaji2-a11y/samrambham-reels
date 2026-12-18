# hire: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd041', 'tech_hire', 'A', 'gulfoffice', 'ഗൾഫിൽ ജോലി ചെയ്യുന്ന സഹോദരന്, തെറ്റായ\nജീവനക്കാരെ ഒഴിവാക്കാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിൽ ജോലി ചെയ്യുന്ന സഹോദരന്, തെറ്റായ ജീവനക്കാരെ ഒഴിവാക്കാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ഷഹാനേ, റഫറൽ, ലിങ്ക്ഡ്ഇൻ, ജോബ് പോർട്ടൽ എന്നിവ വഴി അപേക്ഷകൾ ശേഖരിക്കുക.'), ('A', 'A', 'അവരുടെ പ്രവൃത്തി രീതികൾ എങ്ങനെ പരിശോധിക്കാം?'), ('V', 'wide', 'ഒരു ചെറിയ ജോലിയുടെ ടാസ്\u200cക് കൊടുത്ത് ഫലം വിലയിരുത്തുക.'), ('V', 'V', 'ലെബർ കോഡ് പ്രകാരം, റഫറൻസ്, ബാക്ക്ഗ്രൗണ്ട് ചെക്ക് അപേക്ഷകന്റെ സമ്മതത്തോടെ ചെയ്യണം.'), ('A', 'wide', 'ഇപ്പോൾ ഞാൻ ടാസ്\u200cക് സജ്ജമാക്കി, റഫറൻസ് ചോദിക്കും.')],
 'ഗൾഫിലെ സഹോദരന്\nഇത് അയക്കൂ', topics.CTAS['hire'][1], theme='new',
 cap_ml='ലൈസൻസ്, ജി.എസ്.ടി, എഫ്.എസ്.എസ്.എ.ഐ പോലുള്ള നിയമങ്ങൾ അറിയൂ. ഗൾഫിൽ ജോലി ചെയ്യുന്ന സഹോദരന് ഇത് ആവശ്യമാണ്. ഈ വിവരം നിങ്ങളുടെ ഗൾഫിലെ സഹോദരന് അയക്കൂ.',
 cap_en='Know licence, GST, FSSAI rules. This is needed for your brother working in Gulf. Send this to him.',
 cap_mg='License, GST, FSSAI rules ariyuka. Gulf-il work cheyyunna sahodaraninu vendi. Ee info sahodaranine ayakku.')

duo('hrt042', 'shop_staff', 'A', 'shop', '3 പ്രധാന കാര്യങ്ങൾ: സ്റ്റാഫ്\nനിയമനത്തിൽ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'സുരേഷേ, 3 പ്രധാന കാര്യങ്ങൾ: സ്റ്റാഫ് നിയമനത്തിൽ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ബിനൂ, കേന്ദ്രീകരിക്കുക: ജോലി വിവരണം, ആവശ്യമായ കഴിവുകൾ, ജോലി സമയം.'), ('A', 'A', 'അവരുടെ മുൻ അനുഭവം എങ്ങനെ പരിശോധിക്കും?'), ('V', 'wide', 'അഭ്യർത്ഥനയിൽ സമാന ജോലിയുടെ ഉദാഹരണം ചോദിച്ച്, ഫലങ്ങൾ കേൾക്കുക.'), ('V', 'V', 'ലെബർ കോഡ് പ്രകാരം, എല്ലാ സ്റ്റാഫിനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകണം, ഇത് നിയമപരമായ ആവശ്യമാണ്.'), ('A', 'wide', 'ഇപ്പോൾ ഞാൻ ചോദ്യപത്രം തയ്യാറാക്കി, അഭിമുഖം ഷെഡ്യൂൾ ചെയ്യുന്നു.')],
 'കേന്ദ്രീകൃത ചോദ്യങ്ങൾ\nനിയമം പാലിക്കാൻ ലെറ്റർ', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ലൈസൻസ്, ജി.എസ്.ടി, എഫ്.എസ്.എസ്.എ.ഐ സംബന്ധിച്ച മാർഗ്ഗനിർദ്ദേശം. കട സ്റ്റാഫിനെ നിയമിക്കാൻ ആലോചിക്കുന്ന സഹോദരന് ഇത് സഹായിക്കും. ഈ വിവരങ്ങൾ നിങ്ങളുടെ കട സ്റ്റാഫ് നിയമിക്കാൻ ഉദ്ദേശിക്കുന്ന സഹോദരന് അയക്കൂ.',
 cap_en='Guidelines on licence, GST, FSSAI. This will help a brother planning to hire shop staff. Send this to that brother.',
 cap_mg='License, GST, FSSAI guidelines. Kad staff ne hire cheyyan brotherinu upakarikkum. Ee info kad staff hire cheyyan brotherinu ayakku.')

