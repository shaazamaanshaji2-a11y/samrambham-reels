# nri: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrd033', 'gulf_returnee', 'A', 'teashop', 'തിരിച്ചെത്തിയ പ്രവാസിക്ക് ബിസിനസ്\nവായ്പ ലഭിക്കുമോ?', [('A', 'wide', 'വിഷ്ണൂ, പ്രവാസി ജീവിതം അവസാനിപ്പിച്ച് നാട്ടിൽ വന്നു, സ്വന്തമായി ബിസിനസ് തുടങ്ങാൻ വായ്പ ലഭിക്കുമോ?'), ('V', 'V', 'അനൂ, രണ്ട് വർഷമെങ്കിലും വിദേശത്ത് നിന്ന ശേഷം സ്ഥിരമായി തിരിച്ചെത്തിയവർക്ക് എൻഡിപിആർഇഎം വഴി ലഭിക്കും.'), ('A', 'A', 'അതിന് ബാങ്ക് വഴിയാണോ അപേക്ഷ നൽകേണ്ടത്?'), ('V', 'wide', 'പാർട്ണർ ബാങ്കുകൾ വഴിയാണ് വായ്പ ലഭ്യമാക്കുന്നത്.'), ('V', 'V', 'കൃത്യമായി തിരിച്ചടച്ചാൽ മൂലധന സബ്സിഡിയും പലിശ ഇളവും ലഭിക്കാൻ അവസരമുണ്ട്.'), ('A', 'wide', 'എന്നാൽ വേഗം ബാങ്കിൽ പോയി വിവരങ്ങൾ ചോദിക്കാം.')],
 'ഗൾഫ് നിർത്തി നാട്ടിലെത്തുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['nri'][1], theme='faq',
 cap_ml='കേരളത്തിൽ തിരിച്ചെത്തിയ പ്രവാസികൾക്ക് ബിസിനസ് വായ്പ ലഭിക്കാൻ നോർക്ക റൂട്ട്സ് എൻഡിപിആർഇഎം പദ്ധതി സഹായിക്കും. വിശദ വിവരങ്ങൾക്ക് പങ്കാളികളായ ബാങ്കുകളെ സമീപിക്കാം. ഗൾഫ് നിർത്തി വരുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='NORKA NDPREM scheme helps returned Keralite NRIs get business loans through partner banks. Share this with a friend returning from the Gulf.',
 cap_mg='Kerala-yil thirichethiya pravasikalhkk business loan labhikkaan NORKA NDPREM scheme sahaayikkum. Gulf nirthi varunna suhruthukkalhkk ithu ayachu kodukkoo.')

duo('nrd034', 'nri_investing', 'B', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിലെ കമ്പനിയിൽ പണം\nമുടക്കാമോ?', [('A', 'wide', 'ആസിഫേ, ഞാൻ ഗൾഫിലാണ്, നാട്ടിലുള്ള സുഹൃത്തിന്റെ കമ്പനിയിൽ പണം നിക്ഷേപിച്ചാൽ പ്രശ്നമുണ്ടോ?'), ('V', 'V', 'ഷഹാനേ, പ്രശ്നമില്ല, പക്ഷേ ഫെമ നിയമങ്ങൾ കൃത്യമായി പാലിച്ചിരിക്കണം.'), ('A', 'A', 'അതിന് പ്രത്യേക ഫോം സമർപ്പിക്കേണ്ടതുണ്ടോ?'), ('V', 'wide', 'ഓഹരികൾ നൽകിയാൽ മുപ്പത് ദിവസത്തിനകം എഫ്സി-ജിപിആർ സമർപ്പിക്കണം.'), ('V', 'V', 'അതുപോലെ എല്ലാ വർഷവും ജൂലൈ പതിനഞ്ചിനകം എഫ്എൽഎ റിട്ടേണും നൽകണം.'), ('A', 'wide', 'എന്നാൽ കമ്പനി ഓഡിറ്ററോട് ഇന്നുതന്നെ സംസാരിക്കാം.')],
 'വിദേശത്തിരുന്ന് ഇൻവെസ്റ്റ്\nചെയ്യുന്നവർ\nഫെമ ഫോമുകൾ സമയത്ത് നൽകൂ', topics.CTAS['nri'][0], theme='new',
 cap_ml='പ്രവാസികൾ നാട്ടിലെ കമ്പനികളിൽ നിക്ഷേപിക്കുമ്പോൾ ഫെമ മാനദണ്ഡങ്ങൾ പാലിക്കേണ്ടതുണ്ട്. എഫ്സി-ജിപിആർ, എഫ്എൽഎ റിട്ടേണുകൾ യഥാസമയം സമർപ്പിക്കാൻ മറക്കരുത്. ഇത്തരം കാര്യങ്ങൾ നിങ്ങളുടെ ബിസിനസ് പങ്കാളിയെ ഓർമ്മിപ്പിക്കാൻ ഷെയർ ചെയ്യൂ.',
 cap_en='NRIs investing in Indian companies must ensure FEMA compliance including FC-GPR and FLA returns. Share this with your business partner abroad.',
 cap_mg='Pravasikal naattile company-kalil invest cheyyumbol FEMA niyamangal paalikkaanam. Ithokke ningalhudde business partner-kku ayachu kodukkoo.')
