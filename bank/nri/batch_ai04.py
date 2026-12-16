# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrd009', 'returnee_loan', 'B', 'gulfoffice', 'നോർക്ക ലോൺ എങ്ങനെ കിട്ടും എന്ന്\nഅറിയാമോ?', [('A', 'wide', 'ആസിഫേ, നോർക്ക ലോൺ എങ്ങനെ കിട്ടും എന്ന് അറിയാമോ?'), ('V', 'V', 'ഷഹാനേ, കുറഞ്ഞത് രണ്ട് വർഷം വിദേശത്ത് ജോലി ചെയ്ത് തിരിച്ചെത്തിയവർക്ക് ഇത് ലഭിക്കും.'), ('A', 'A', 'എന്തൊക്കെയാണ് ഇതിന്റെ പ്രധാന ആനുകൂല്യങ്ങൾ?'), ('V', 'wide', 'പതിനഞ്ച് ശതമാനം ക്യാപിറ്റൽ സബ്\u200cസിഡിയും ആദ്യ നാല് വർഷം പലിശയിളവും ഉണ്ട്.'), ('V', 'V', 'ബാങ്ക് വഴിയാണ് ലോൺ അനുവദിക്കുന്നത്.'), ('A', 'wide', 'ഞാൻ ഈ വിവരം നാട്ടിലേക്ക് പോകുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കാം.')],
 'രണ്ട് വർഷം കഴിഞ്ഞവർക്ക്\nസബ്\u200cസിഡി ആനുകൂല്യം', topics.CTAS['nri'][1], theme='faq',
 cap_ml='നോർക്ക വഴി ബിസിനസ് ലോൺ എങ്ങനെയെന്ന് അറിയാമോ? വ്യവസ്ഥകൾ മനസ്സിലാക്കി ബാങ്കിനെ സമീപിക്കുക. വിദേശത്തു നിന്ന് മടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Know how to get a Norka business loan. Understand terms and approach the bank. Send this to your friend returning from abroad.',
 cap_mg='Norka vazhi business loan enganeyennu ariyamo? Vyvasthakal manassilakki bank-ine samippikkuka. Videasatthu ninnu madangunna ningalude friend-inu ithu ayachu kodukku.')

duo('nrt010', 'nri_investing', 'B', 'home', '3 കാര്യം: പ്രവാസി ബിസിനസ് തുടങ്ങുമ്പോൾ\nശ്രദ്ധിക്കാൻ', [('A', 'wide', 'അരുണേ, 3 കാര്യം: പ്രവാസി ബിസിനസ് തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കാൻ'), ('V', 'V', 'സ്നേഹേ, ആദ്യമായി രണ്ട് വർഷത്തിൽ കൂടുതൽ വിദേശത്ത് ജോലി ചെയ്തрихуക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ് പറയൂ.'), ('V', 'wide', 'ബാങ്ക് വഴി ലഭിക്കുന്ന ലോണിന് കൃത്യമായ രേഖകൾ സമർപ്പിക്കണം.'), ('V', 'V', 'മൂന്നാമതായി സബ്\u200cസിഡി ലഭിക്കാൻ കൃത്യമായി തിരിച്ചടവ് നടത്തണം.'), ('A', 'wide', 'ഈ പ്രധാന വിവരങ്ങൾ പ്രവാസിയായ സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'പ്രവാസികൾക്കായി\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ', topics.CTAS['nri'][0], theme='tip',
 cap_ml='പ്രവാസികൾ നാട്ടിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ഇത് പ്രവാസിയായ നിങ്ങളുടെ പ്രിയപ്പെട്ട സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things NRIs should know when starting a business back home. Send this to your NRI friend.',
 cap_mg='Pravasikal nattil business thudangunbol arinjirikkenda pradhana karyangal. Ithu pravasiyaya ningalude priyappetta friend-inu ayachu kodukku.')

