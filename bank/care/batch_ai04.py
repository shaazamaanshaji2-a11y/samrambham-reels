# care: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd017', 'email_problem', 'A', 'cafe', 'ബിസിനസ് ഇമെയിൽ ഐഡി വേണമെന്നുണ്ടോ?', [('A', 'wide', 'റോഷാ, കസ്റ്റമേഴ്സിന് സാധാരണ ഇമെയിലിൽ നിന്ന് അയച്ചാൽ മതിയോ?'), ('V', 'V', 'ആൽവിനേ, ബിസിനസ് ഇമെയിൽ ഉപയോഗിച്ചാൽ കൂടുതൽ വിശ്വാസ്യത കിട്ടില്ലേ?'), ('A', 'A', 'സ്വന്തം ഡൊമെയ്ൻ ഉള്ള ഇമെയിൽ ഐഡി ബ്രാൻഡ് മൂല്യം കൂട്ടും.'), ('V', 'wide', 'ബിസിനസ് പേരിൽ തന്നെ ഇമെയിൽ തുടങ്ങുക.')],
 'ഇമെയിലിൽ വേണം\nബ്രാൻഡ് വിശ്വാസ്യത', topics.CTAS['care'][0], theme='faq',
 cap_ml='കസ്റ്റമേഴ്സുമായി ആശയവിനിമയം നടത്തുമ്പോൾ ബിസിനസ് ഇമെയിൽ ഐഡി ഉപയോഗിക്കുന്നത് സ്ഥാപനത്തിന്റെ വിശ്വാസ്യത വർദ്ധിപ്പിക്കും. നിങ്ങളുടെ ഓൺലൈൻ ഷോപ്പ് പേരിൽ ഇമെയിൽ ഉണ്ടോ?',
 cap_en='Using a professional business email when communicating with customers increases trust and brand value. Do you have an email address matching your online store domain?',
 cap_mg='Customers-umaayi aashayavinimayam nadathumpol business email ID upayogikkunnath sthapanathinte vishwasyatha vardhippikkum. Ningalude online shop peril email undo?')

duo('dmd018', 'old_website', 'A', 'shop', 'വെബ്സൈറ്റ് ബാക്ക്അപ്പ് കയ്യിലുണ്ടോ?', [('A', 'wide', 'സുരേഷേ, സർവർ തകരാറിലായാൽ സൈറ്റ് ഡാറ്റ നഷ്ടപ്പെടുമോ?'), ('V', 'V', 'ബിനൂ, ഡാറ്റ ബാക്ക്അപ്പ് കൃത്യമായി എടുക്കാറില്ലേ?'), ('A', 'A', 'ബാക്ക്അപ്പ് ഉണ്ടെങ്കിൽ പെട്ടെന്ന് സൈറ്റ് തിരികെ കൊണ്ടുവരാം.'), ('V', 'wide', 'കൃത്യമായ ബാക്ക്അപ്പ് ഉറപ്പാക്കുക.')],
 'ബാക്ക്അപ്പ് ഉണ്ടെങ്കിൽ\nസൈറ്റ് സുരക്ഷിതം', topics.CTAS['care'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റിലെ ഡാറ്റ പെട്ടെന്ന് നഷ്ടപ്പെടാതിരിക്കാൻ കൃത്യമായ ബാക്ക്അപ്പ് സംവിധാനം വേണം. സാങ്കേതിക തകരാറുകൾ വന്നാൽ ഇത് സഹായിക്കും. നിങ്ങളുടെ വെബ്സൈറ്റ് ബാക്ക്അപ്പ് എടുക്കാറുണ്ടോ?',
 cap_en='Having regular backups protects your website data against server crashes and technical issues. It ensures quick recovery when needed. Is your site getting backed up regularly?',
 cap_mg='Website-ile data pettenn nashtappadathirikkaan krithyamaya backup samvidhanam venam. Saangethika thakaraarukal vannaal ithu sahayeekkum. Ningalude website backup edukkarundo?')

duo('dmd021', 'nri_business', 'B', 'gulfoffice', 'ഡൊമെയ്നും ഹോസ്റ്റിംഗും ഒന്നാണോ?', [('A', 'wide', 'ആസിഫേ, ഡൊമെയ്ൻ വാങ്ങിയാൽ മാത്രം സൈറ്റ് ലൈവാകുമോ?'), ('V', 'V', 'ഷഹാനേ, ഹോസ്റ്റിംഗ് കൂടി വേണം എന്ന് കേട്ടിട്ടുണ്ടല്ലോ?'), ('A', 'A', 'ഡൊമെയ്ൻ വിലാസവും ഹോസ്റ്റിംഗ് ഫയലുകൾ വെക്കുന്ന സ്ഥലവുമാണ്.'), ('V', 'wide', 'രണ്ടിന്റെയും വിവരങ്ങൾ സ്വന്തമായി സൂക്ഷിക്കുക.')],
 'വിവരങ്ങൾ എപ്പോഴും\nകൈവശം കരുതുക', topics.CTAS['care'][0], theme='faq',
 cap_ml='ഡൊമെയ്ൻ എന്നത് നിങ്ങളുടെ വെബ്സൈറ്റ് വിലാസവും ഹോസ്റ്റിംഗ് എന്നത് ഫയലുകൾ സൂക്ഷിക്കുന്ന ഇടവുമാണ്. ഇവ രണ്ടിന്റെയും ലോഗിൻ വിവരങ്ങൾ എപ്പോഴും കൈവശം വെക്കുക. രണ്ടിന്റെയും വിവരങ്ങൾ നിങ്ങളുടെ കയ്യിലുണ്ടോ?',
 cap_en='A domain is your website address, while hosting is the storage space for your site files. Keep ownership and login access for both. Do you have access to both accounts?',
 cap_mg='Domain ennath ningalude website vilasavum hosting ennath files sookshikkunna idavumaan. Iva randinteyum login vivarangal eppozhum kaivasham vekkuka. Randinteyum vivarangal ningalude kayyilundo?')

duo('dmt022', 'new_business', 'B', 'hotellobby', '3 കാര്യം: വെബ്സൈറ്റ് സുരക്ഷ', [('A', 'wide', 'ജെയ്സൺ, വെബ്സൈറ്റ് സുരക്ഷിതമായി നിർത്താൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നീതൂ, പ്രധാനപ്പെട്ട ചില കാര്യങ്ങൾ ശരിയാക്കിയാൽ പോരേ?'), ('A', 'A', 'സ്വന്തം പേരിൽ ഡൊമെയ്ൻ, ബാക്ക്അപ്പ്, അപ്ഡേഷൻ എന്നിവ ഉറപ്പാക്കുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ കൃത്യമായി പരിശോധിക്കുക.')],
 'മൂന്ന് കാര്യങ്ങൾ\nകൃത്യമായി ചെയ്യുക', topics.CTAS['care'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റ് സുരക്ഷിതമായി സൂക്ഷിക്കാൻ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ: സ്വന്തം പേരിലുള്ള ഡൊമെയ്ൻ, കൃത്യമായ ബാക്ക്അപ്പ്, തുടർച്ചയായ അപ്ഡേഷൻ. ഈ കാര്യങ്ങൾ നിങ്ങളുടെ വെബ്സൈറ്റിൽ ഉണ്ടോ?',
 cap_en='3 essential steps for website care: domain ownership under your email, regular backups, and ongoing maintenance. Are these 3 items managed properly for your site?',
 cap_mg='Website surakshithamaayi sookshikkaan shradhikkenda 3 kaaryangal: swantham perilulla domain, krithyamaya backup, thudarchaaya maintenance. Ee kaaryangal ningalude website-il undo?')

