# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrd042', 'gulf_returnee', 'B', 'gulfoffice', 'ഗൾഫിൽ നിന്ന് വന്ന് ബിസിനസ് തുടങ്ങാൻ\nലോൺ ഉണ്ടോ?', [('A', 'wide', 'ആസിഫേ, ഗൾഫിൽ നിന്ന് വന്ന് ബിസിനസ് തുടങ്ങാൻ ലോൺ ഉണ്ടോ?'), ('V', 'V', 'ഷഹാനേ, ഉണ്ട്, നോർക്കയുടെ വഴിയിൽ ബാങ്ക് ലോൺ കിട്ടും.'), ('A', 'A', 'എന്തൊക്കെയാണ് ഇതിന്റെ പ്രത്യേകതകൾ?'), ('V', 'wide', 'രണ്ട് വർഷം വിദേശത്ത് നിന്ന് മടങ്ങിയവർക്ക് അപേക്ഷിക്കാം.'), ('V', 'V', 'പതിനഞ്ച് ശതമാനം വരെ മൂലധന സബ്\u200cസിഡിയും ബാങ്ക് വഴി ലഭിക്കും.'), ('A', 'wide', 'ഇത് ഉടൻ തന്നെ ബാങ്കിൽ ചോദിച്ചു നോക്കണം.')],
 'മടങ്ങി എത്തിയവർക്ക് വലിയ സഹായം,\nബാങ്ക് വഴിയാണ് ലോൺ.', topics.CTAS['nri'][0], theme='faq',
 cap_ml='ഗൾഫിൽ നിന്ന് മടങ്ങി എത്തി ബിസിനസ് തുടങ്ങാൻ നോർക്ക വായ്പ സഹായമുണ്ട്. രണ്ട് വർഷം വിദേശത്ത് ജോലി ചെയ്തവർക്ക് ഇത് പ്രയോജനപ്പെടുത്താം. നാട്ടിൽ തിരിച്ചെത്തിയ ഏത് സുഹൃത്തിനാണ് ഈ വിവരം ആവശ്യമുള്ളത്?',
 cap_en='NORKA offers business loans for Gulf returnees starting a venture in Kerala. Check the details before applying. Share this with a friend planning to return.',
 cap_mg='Gulf-il ninnu manangi ethi business thudangaan NORKA loan sahayam undu. Ithu aarkku aanu anugrahamaavuka?')

duo('nrd043', 'nri_investing', 'B', 'office', 'പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ\nഇൻവെസ്റ്റ് ചെയ്യാമോ?', [('A', 'wide', 'രാഹുലേ, പ്രവാസിയായി നാട്ടിലെ ബിസിനസിൽ ഇൻവെസ്റ്റ് ചെയ്യാമോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും ചെയ്യാം, എന്നാൽ ചില നിയമങ്ങൾ പാലിക്കണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ഓഹരികൾ നൽകി മുപ്പത് ദിവസത്തിനകം ഫെമ ചട്ടപ്രകാരം ഫയൽ ചെയ്യണം.'), ('V', 'V', 'കൃത്യസമയത്ത് രേഖകൾ നൽകിയില്ലെങ്കിൽ നിയമപ്രശ്നങ്ങൾ വരാം.'), ('A', 'wide', 'ഇക്കാര്യത്തിൽ ഒരു വിദഗ്ദ്ധന്റെ സഹായം തേടാം.')],
 'വിദേശത്തു നിന്ന് പണം\nമുടക്കുമ്പോൾ,\nഫെമ നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം.', topics.CTAS['nri'][1], theme='new',
 cap_ml='വിദേശത്ത് നിന്ന് നാട്ടിലെ കമ്പനിയിൽ പണം മുടക്കുമ്പോൾ ഫെമ ചട്ടങ്ങൾ പാലിക്കേണ്ടതുണ്ട്. കൃത്യസമയത്ത് രേഖകൾ സമർപ്പിക്കാൻ ശ്രദ്ധിക്കുക. പ്രവാസിയായ ഏത് സുഹൃത്തിനാണ് ഈ വിവരം അയച്ചു കൊടുക്കേണ്ടത്?',
 cap_en='Non-residents investing in Kerala businesses must follow FEMA guidelines. Ensure timely filing of documents. Share this with your NRI friends.',
 cap_mg='Videshathil ninnu naattile companyyil panam mudakkumbol FEMA rules paalikkendathundu. Ithu aarkku anugrahamaavuka?')

duo('nrt044', 'returnee_loan', 'A', 'teashop', '3 കാര്യം: പ്രവാസി ലോൺ എടുക്കുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: പ്രവാസി ലോൺ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ടത്.'), ('V', 'V', 'അനൂ, ഒന്ന്, ബാങ്കുകൾ വഴി മാത്രമാണ് വായ്പകൾ അനുവദിക്കുന്നത്.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, തിരിച്ചടവ് കൃത്യമായാൽ മാത്രമേ പലിശയിളവ് ലഭിക്കൂ.'), ('V', 'V', 'മൂന്ന്, പ്രൊജക്റ്റ് റിപ്പോർട്ട് കൃത്യമായി തയ്യാറാക്കി നൽകുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഇനി മുതൽ ശ്രദ്ധിക്കാം.')],
 'ലോൺ എടുക്കും മുൻപ്,\nഈ മൂന്ന് കാര്യം ഓർക്കുക.', topics.CTAS['nri'][0], theme='tip',
 cap_ml='പ്രവാസികൾ ബിസിനസ് വായ്പകൾ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട കാര്യങ്ങൾ. ബാങ്ക് വഴിയുള്ള നടപടിക്രമങ്ങൾ മനസ്സിലാക്കുക. ഏത് പ്രവാസി സുഹൃത്തിനാണ് ഈ വീഡിയോ അയച്ചു കൊടുക്കേണ്ടത്?',
 cap_en='Three key things NRIs should know before taking a business loan in Kerala. Check the bank guidelines. Share this with an NRI friend.',
 cap_mg='Pravasikal business loans edukumbol arinjirikkanulla pradhaana karyangal. Ithu aarkku ayachu kodukkanam?')

