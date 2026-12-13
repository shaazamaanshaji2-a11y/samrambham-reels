# app: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd014', 'delivery_business', 'A', 'teashop', 'ആപ്പ് അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ എന്ത്?', [('A', 'wide', 'വിഷ്ണൂ, ആപ്പ് പുറത്തിറക്കി അന്ന് മുതൽ ഒരിക്കലും തൊടാതിരിക്കുന്നു.'), ('V', 'V', 'അനൂ, പുതിയ ഫോൺ വരുമ്പോൾ ആപ്പ് തുറക്കാൻ പറ്റാതേക്കില്ലേ?'), ('A', 'A', 'അതെ, ഓപ്പറേറ്റിംഗ് സിസ്റ്റം മാറുമ്പോൾ പഴയ കോഡ് തിരിച്ചറിയാൻ കഴിയില്ല.'), ('V', 'wide', 'മാർക്കറ്റിൽ നിന്ന് പുറത്തുപോകാൻ ഇതാണ് എളുപ്പമുള്ള വഴി.')],
 'ആപ്പ് ജീവനുള്ള\nതിരിച്ചുവരുന്ന് പരിപാലിക്കണം.', topics.CTAS['app'][0], theme='crm',
 cap_ml='ആപ്പ് ഉണ്ടാക്കി വെച്ചിട്ട് പരിപാലിക്കാതെ വയ്ക്കുന്നത് ഒരു വീഴ്ചയാണ്. ഫോണുകളുടെ സോഫ്റ്റ്വെയർ മാറുമ്പോൾ പഴയ ആപ്പ് പ്രവർത്തിക്കാതെ പോകാം. ഇത് ഉപയോക്താക്കളെ നഷ്ടപ്പെടുത്തും. നിങ്ങളുടെ ഡിജിറ്റൽ ഉത്പന്നങ്ങൾ നിരന്തരം പരിശോധിക്കുന്നുണ്ടോ?',
 cap_en='Launching an app without maintaining it is a mistake. As phone software changes, old apps may stop working. This loses users. Do you check your digital products regularly?',
 cap_mg='Launching an app without maintaining it is a mistake. As phone software changes, old apps may stop working. This loses users. Do you check your digital products regularly?')

duo('apd016', 'clinic', 'B', 'office', 'ആപ്പ് ഉണ്ടാക്കിയാൽ ഡൗൺലോഡ് ചെയ്യുമോ?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് നല്ലതായി ഉണ്ടാക്കിയാൽ എല്ലാവരും ഡൗൺലോഡ് ചെയ്യുമെന്നാണ് വിശ്വാസം.'), ('V', 'V', 'നേഹേ, അല്ല, ഡൗൺലോഡ് ചെയ്യാൻ കാരണം വേണം.'), ('A', 'A', 'ചെയ്തുചെയ്യാൻ പറ്റുന്ന എളുപ്പം ആവശ്യമാണ്.'), ('V', 'wide', 'ഉപയോക്താവിന് മൂല്യം കാണിക്കണം.')],
 'ഉപയോഗിക്കാൻ എളുപ്പം\nകൊണ്ടുവരണം.', topics.CTAS['app'][0], theme='faq',
 cap_ml='നല്ല ആപ്പ് ഉണ്ടാക്കിയാൽ എല്ലാവരും ഡൗൺലോഡ് ചെയ്യും എന്ന് ചിലർ വിശ്വസിക്കുന്നു. പക്ഷേ, ഉപയോക്താക്കൾക്ക് ആപ്പ് ഉപയോഗിക്കാൻ എളുപ്പം ആയിരിക്കണം. മൂല്യം കാണിക്കുന്ന സൗകര്യങ്ങൾ ആവശ്യമാണ്. നിങ്ങളുടെ ഉപയോക്താക്കൾ എന്തിനാണ് ആപ്പ് ഉപയോഗിക്കുന്നത്?',
 cap_en='Some believe a good app gets downloads from all. But users need ease of use. Features must show value. What do your users use the app for?',
 cap_mg='Some believe a good app gets downloads from all. But users need ease of use. Features must show value. What do your users use the app for?')

duo('apd017', 'nri_business', 'B', 'gulfoffice', 'നെവിഴൽ ബ്രദർസിലേക്ക് ഈ വീഡിയോയെ', [('A', 'wide', 'ആസിഫേ, ഗൾഫിലെ ബിസിനസ്സിനായി ആപ്പ് പ്ലാൻ ചെയ്യുന്നു.'), ('V', 'V', 'ഷഹാനേ, പിതാവ് മാത്രമല്ല, കുടുംബം മുഴുവൻ കണക്ഷൻ വേണം.'), ('A', 'A', 'ഡിജിറ്റൽ ടൂൾസ് ഉപയോഗിച്ച് കമ്മ്യൂണിക്കേഷൻ എളുപ്പമാക്കണം.'), ('V', 'wide', 'ദൂരത്തിലാണെങ്കിലും ബിസിനസ് നിയന്ത്രിക്കാം.')],
 'ദൂരത്തിലാണെങ്കിലും\nബിസിനസ് നിയന്ത്രിക്കാം.', topics.CTAS['app'][0], theme='crm',
 cap_ml='ഗൾഫിലെ ബിസിനസ്സിന് ഡിജിറ്റൽ ടൂളുകൾ സഹായിക്കും. കുടുംബത്തെ കണക്ഷനിൽ നിർത്താൻ ആപ്പ് വെബ്സൈറ്റ് എന്നിവ ഉപയോഗിക്കാം. ദൂരത്തിലാണെങ്കിലും നിയന്ത്രണം സാധ്യമാണ്. നിങ്ങളുടെ ബ്രദർസിൽ ആരാണ് ബിസിനസ് കൂട്ടുപങ്കിലാക്കുന്നത്? അയാൾക്ക് ഇത് അയക്കൂ.',
 cap_en='Digital tools help Gulf businesses. Use apps or websites to keep family connected. You can manage from afar. Who is your business partner in the Gulf? Send this to him.',
 cap_mg='Digital tools help Gulf businesses. Use apps or websites to keep family connected. You can manage from afar. Who is your business partner in the Gulf? Send this to him.')

duo('apd018', 'startup_founder', 'B', 'home', 'ആപ്പ് ചെയ്യുന്നതിന് മുൻപ് ചോദിക്കൂ', [('A', 'wide', 'അരുണേ, ആപ്പ് നിർമ്മാണം തുടങ്ങും മുൻപ് ചോദിക്കേണ്ട ചോദ്യങ്ങൾ വിശദീകരിക്കൂ.'), ('V', 'V', 'സ്നേഹേ, ഉപയോക്താക്കൾ എന്തിനാണ് ഇത് വേണ്ടത്?'), ('A', 'A', 'ഏത് ഫോണുകളിൽ പ്രവർത്തിക്കണം?'), ('V', 'wide', 'ഇത് സോൽവ് ചെയ്ത് തുടങ്ങണം.')],
 'ചോദ്യങ്ങൾ ഉത്തരം\nപിന്നെ തുടങ്ങൂ.', topics.CTAS['app'][0], theme='new',
 cap_ml='ആപ്പ് നിർമ്മാണം തുടങ്ങും മുൻപ് ഉപയോക്താക്കൾക്ക് എന്തിനാണ് വേണ്ടത് എന്ന് വ്യക്തമാക്കണം. ഏത് ഡിവൈസിൽ പ്രവർത്തിക്കണം എന്നും ചോദിക്കണം. ഇത് ശരിയായ ഡിസൈൻ തീരുമാനത്തിലേക്ക് നയിക്കും. നിങ്ങൾക്ക് ഈ ചോദ്യങ്ങൾ ഉത്തരം പറയാനാകുമോ?',
 cap_en='Before building an app, clarify what users need it for. Ask which devices it must run on. This leads to the right design. Can you answer these questions?',
 cap_mg='Before building an app, clarify what users need it for. Ask which devices it must run on. This leads to the right design. Can you answer these questions?')

duo('apt019', 'institute', 'A', 'canteen', '3 കാര്യം: ആപ്പ് ചോദിക്കുമ്പോൾ', [('A', 'wide', 'അമലേ, ആപ്പ് വേണോ എന്ന് ചോദിക്കുമ്പോൾ 3 കാര്യം ചോദിക്കൂ.'), ('V', 'V', 'ആതിരേ, ഉപയോക്താക്കൾ ഏത് ഫോണുകൾ ഉപയോഗിക്കുന്നു?'), ('A', 'A', 'ഏത് ഫീച്ചറുകൾ ആണ് അത്യാവശ്യം?'), ('V', 'wide', 'ഏത് സമയത്ത് ആണ് ഉപയോഗിക്കുന്നത്?')],
 'ശരിയായ ചോദ്യം\nശരിയായ ഉത്തരം.', topics.CTAS['app'][0], theme='tip',
 cap_ml='ആപ്പ് വേണോ എന്ന് ചോദിക്കുമ്പോൾ 3 കാര്യം ചോദിക്കൂ. ഉപയോക്താക്കൾ ഏത് ഫോണുകൾ ഉപയോഗിക്കുന്നു, ഏത് ഫീച്ചറുകൾ ആണ് അത്യാവശ്യം, ഏത് സമയത്ത് ആണ് ഉപയോഗിക്കുന്നത്. ഇത് ശരിയായ പ്ലാനിംഗിലേക്ക് നയിക്കും. നിങ്ങൾക്ക് ഇത് ചോദിക്കാൻ നിങ്ങൾക്ക് കഴിയുമോ?',
 cap_en='When asked about an app, ask 3 things. What phones users use, which features are must, and when they use it. This leads to right planning. Can you ask this?',
 cap_mg='When asked about an app, ask 3 things. What phones users use, which features are must, and when they use it. This leads to right planning. Can you ask this?')

