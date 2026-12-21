# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd034', 'ten_staff', 'A', 'shop', 'ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?', [('A', 'wide', 'സുരേഷേ, ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം എന്ന് പലരും ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'ബിനൂ, പത്ത് ജീവനക്കാർ ഉള്ള സ്ഥാപനങ്ങളിൽ ഇഎസ്ഐ വേണം.'), ('A', 'A', 'വിഹിതം അടയ്ക്കാൻ എന്തെങ്കിലും സമയപരിധി ഉണ്ടോ?'), ('V', 'wide', 'മാസം കഴിഞ്ഞ് പതിനഞ്ച് ദിവസത്തിനകം തുക അടയ്ക്കണം.'), ('V', 'V', 'ജീവനക്കാരെ ചേർത്താൽ കൃത്യമായി കണക്ക് സൂക്ഷിക്കണം.'), ('A', 'wide', 'ഇത് കടയിലെ അക്കൗണ്ടന്റിനോട് പറയാം.')],
 'പത്ത് സ്റ്റാഫ് ആയാൽ\nഇഎസ്ഐ കൃത്യമായി അടയ്ക്കുക', topics.CTAS['pay'][0], theme='crm',
 cap_ml='പത്ത് സ്റ്റാഫുള്ള സ്ഥാപനങ്ങളിൽ ഇഎസ്ഐ രജിസ്ട്രേഷനും വിഹിതവും എങ്ങനെ കൈകാര്യം ചെയ്യണം എന്ന് നോക്കാം.',
 cap_en='How to manage ESIC contribution and registration for your business with ten staff members.',
 cap_mg='Ten staffullam businessil ESIC contribution eppol cheyyanamennu ariyo?')

duo('pyd035', 'salary_split', 'B', 'teashop', 'ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?', [('A', 'wide', 'വിഷ്ണൂ, ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് തുക കുറയ്ക്കാൻ പറ്റുമോ?'), ('V', 'V', 'അനൂ, അങ്ങനെ കുറയ്ക്കാൻ നിയമപരമായി സാധിക്കില്ല.'), ('A', 'A', 'അലവൻസ് കൂടുതൽ വെച്ചാൽ എന്താണ് പ്രശ്നം?'), ('V', 'wide', 'അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ അത് വേജിൽ ചേർക്കും.'), ('V', 'V', 'ശരിയായ രീതിയിൽ അക്കൗണ്ട്സ് കൈകാര്യം ചെയ്യണം.'), ('A', 'wide', 'ഇത് അറിഞ്ഞത് നന്നായി, പ്രശ്നം ഒഴിവാക്കാം.')],
 'ശമ്പളം കഷ്ണങ്ങളാക്കിയാൽ\nപിഎഫ് കുറയില്ല കൂട്ടുക', topics.CTAS['pay'][1], theme='new',
 cap_ml='ശമ്പള ഘടന മാറ്റിയാൽ പിഎഫ് കുറയ്ക്കാൻ പറ്റുമോ എന്ന സംശയം പലർക്കുമുണ്ട്. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can you reduce PF by splitting salary? Send this to your business friend who needs it.',
 cap_mg='Salary split cheythal PF kurakkan pattanmo? ee reel business friendsinu ayച്ചു kodukku.')

