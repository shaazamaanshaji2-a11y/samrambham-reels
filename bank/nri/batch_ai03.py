# nri: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrd005', 'gulf_returnee', 'A', 'gulfoffice', 'തിരിച്ചു വന്ന പ്രവാസിക്ക് ഏതൊക്കെ\nസ്കീമുകൾ ഉണ്ട്?', [('A', 'wide', 'ആസിഫേ, പ്രവാസി ജീവിതം അവസാനിപ്പിച്ച് നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ പദ്ധതിയുണ്ട്.'), ('V', 'V', 'ഷഹാനേ, എങ്കിൽ നോർക്കയുടെ എൻഡിപിആർഇഎം പദ്ധതി ശ്രദ്ധിക്കാം.'), ('A', 'A', 'കുറഞ്ഞത് എത്ര കൊല്ലം വിദേശത്ത് വേണം?'), ('V', 'wide', 'രണ്ട് കൊല്ലമെങ്കിലും വിദേശത്ത് നിന്നവർക്ക് അപേക്ഷിക്കാം.'), ('V', 'V', 'ബാങ്ക് വഴി വായ്പയും കൃത്യമായി തിരിച്ചടച്ചാൽ പലിശ ഇളവും കിട്ടും.'), ('A', 'wide', 'ആദ്യം തന്നെ ബാങ്കിൽ അന്വേഷിക്കാം.')],
 'ഗൾഫ് നിർത്തി വരുന്ന പ്രവാസി\nസുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['nri'][1], theme='faq',
 cap_ml='കേരളത്തിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന പ്രവാസികൾക്ക് നോർക്ക സ്കീമുകൾ ലഭ്യമാണ്. ചുരുങ്ങിയത് രണ്ട് വർഷം വിദേശത്ത് ജോലി ചെയ്തവർക്ക് അപേക്ഷിക്കാം. നിങ്ങളുടെ ഗൾഫ് സുഹൃത്തുക്കൾക്ക് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='NORKA schemes are available for Pravasi Keralites returning to start a business. Minimum 2 years of abroad stay is required. Send this to your Pravasi friends.',
 cap_mg='Keralathil business thudangan aagrahikkunna pravasikalhkk NORKA schemes labhyamaan. Gulfil ulla koottukaarkk ithu ayachu kodukkoo.')

duo('nrt007', 'returnee_loan', 'B', 'office', '3 കാര്യം: പ്രവാസി ബിസിനസ് വായ്പകൾ\nഎടുക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, പ്രവാസി സബ്സിഡി ലോണുകൾ കിട്ടാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'നേഹേ, ഒന്ന്, കുറഞ്ഞത് രണ്ടു വർഷത്തെ പ്രവാസി രേഖകൾ വേണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ട്, പദ്ധതി ചിലവിന്റെ അടിസ്ഥാനത്തിൽ പുതിയ സംരംഭം ആയിരിക്കണം.'), ('V', 'V', 'മൂന്ന്, അന്തിമ അനുമതിയും തുകയും തീരുമാനിക്കുന്നത് ബാങ്കുകളാണ്.'), ('A', 'wide', 'രേഖകൾ എല്ലാം ശരിയാക്കി ബാങ്കിനെ സമീപിക്കാം.')],
 'കൃത്യമായ വിവരം ബിസിനസ്\nവിജയത്തിന് സഹായിക്കും', topics.CTAS['nri'][1], theme='tip',
 cap_ml='പ്രവാസി സംരംഭകർക്ക് വായ്പ ലഭിക്കാൻ കൃത്യമായ പ്രൊജക്റ്റ് റിപ്പോർട്ടും രേഖകളും വേണം. അന്തിമ തീരുമാനം ബാങ്കുകളുടേതാണ്. കൂടുതൽ വിവരങ്ങൾക്കായി കമന്റ് ചെയ്യൂ.',
 cap_en='Pravasi entrepreneurs need proper project reports and documents for bank loans. Final approval rests with the bank. Share this with anyone planning a business.',
 cap_mg='Pravasi samrambhakarhkk loan labhikkan krithyamaaya documents venam. Business thudangan agrahikkunnavarkk ithu ayachu kodukkoo.')

