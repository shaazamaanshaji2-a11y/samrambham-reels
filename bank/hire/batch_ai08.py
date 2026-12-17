# hire: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrt023', 'first_employee', 'B', 'teashop', '3 കാര്യം: ഇന്റർവ്യൂവിൽ ചോദിക്കേണ്ട\nപ്രധാന ചോദ്യങ്ങൾ!', [('A', 'wide', 'വിഷ്ണൂ, ആദ്യമായി സ്റ്റാഫിനെ എടുക്കുമ്പോൾ ഇന്റർവ്യൂവിൽ എന്തൊക്കെയാണ് പ്രധാനമായും ചോദിക്കേണ്ടത്?'), ('V', 'V', 'അനൂ, ഒന്നാമതായി, മുൻ ജോലിയിൽ ചെയ്ത കാര്യങ്ങൾ വിശദമായി ചോദിക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'മുൻപ് നേരിട്ട ഒരു വലിയ പ്രശ്നം അവർ എങ്ങനെ പരിഹരിച്ചു എന്ന് ചോദിക്കുക.'), ('V', 'V', 'മൂന്നാമതായി, സ്ഥാപനത്തിലെ ജോലി സമയവും രീതിയും അവർക്ക് അനുയോജ്യമാണോ എന്ന് ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഇനി ഇന്റർവ്യൂ ചെയ്യുമ്പോൾ ഈ ചോദ്യങ്ങൾ കൃത്യമായി ചോദിക്കാം.')],
 'ശരിയായ ചോദ്യങ്ങൾ ചോദിക്കൂ\nനല്ല ജീവനക്കാരെ കണ്ടെത്തു', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ബിസിനസ്സിലേക്ക് ആദ്യമായി ജീവനക്കാരെ എടുക്കുമ്പോൾ ഇന്റർവ്യൂവിൽ ചോദിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ശരിയായ ആളുകളെ കണ്ടെത്താൻ ഇത് സഹായിക്കും. സംശയങ്ങൾക്ക് HIRING എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Essential questions to ask candidates during a job interview for your small business. Select the right talent easily. Comment HIRING to know more.',
 cap_mg='Business-il staff interview edukkumbol chodikkeenda pradhana karyangal. Kooduthal ariyan HIRING enn comment cheyyoo.')

