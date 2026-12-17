# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmd006', 'local_shop_gtm', 'B', 'shop', 'ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ\nസാധനങ്ങൾ വിൽക്കേണ്ടത്?', [('A', 'wide', 'സുരേഷേ, പുതിയ ഉൽപ്പന്നം വിപണിയിൽ ഇറക്കുമ്പോൾ ഡിസ്ട്രിബ്യൂട്ടർ വഴി കൊടുക്കണോ അതോ നേരിട്ട് വിൽക്കണോ?'), ('V', 'V', 'ബിനൂ, ആദ്യം നേരിട്ട് വിറ്റ് കസ്റ്റമർമാരുടെ അഭിപ്രായം അറിയണം.'), ('A', 'A', 'അത് എന്തുകൊണ്ട് ആദ്യം ചെയ്യണം?'), ('V', 'wide', 'ഉൽപ്പന്നത്തിലെ കുറവുകൾ മനസ്സിലാക്കാൻ നേരിട്ടുള്ള വിൽപ്പന സഹായിക്കും.'), ('V', 'V', 'കടക്കാരും ഡിസ്ട്രിബ്യൂട്ടർമാരും അവരുടെ ലാഭം നോക്കിയേ ഉൽപ്പന്നം എടുക്കൂ.'), ('A', 'wide', 'ശരി, ആദ്യം നേരിട്ട് വിറ്റ് അനുഭവം ഉണ്ടാക്കാം.')],
 'നേരിട്ടുള്ള വിൽപ്പന പഠനം,\nവലിയ വിപണിക്ക് അടിത്തറ.', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='കേരളത്തിലെ പുതിയ ബിസിനസുകൾക്കായി വിപണി പ്രവേശന തന്ത്രങ്ങൾ. ആദ്യ ഘട്ടത്തിൽ നേരിട്ട് വിൽക്കുന്നത് എങ്ങനെ ഗുണം ചെയ്യും എന്ന് നോക്കാം.',
 cap_en='Go-to-market strategies for new businesses in Kerala. Learn why direct selling helps in the initial phase.',
 cap_mg='Keralathile puthiya businessukalkayi vipi prveshana tharangal. Aadhyam nerittu vilkkunnathu engane gunam cheyyum.')

duo('gmt007', 'b2b_service_gtm', 'A', 'office', '3 കാര്യം: ബിസിനസ് വളർത്താൻ ജിടിഎം\nപ്ലാൻ.', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് തുടങ്ങുമ്പോൾ ജിടിഎം പ്ലാൻ നിർബന്ധമാണോ?'), ('V', 'V', 'നേഹേ, ആദ്യം ആരെയാണ് ലക്ഷ്യമിടുന്നത് എന്ന് വ്യക്തത വേണം.'), ('A', 'A', 'അത് എങ്ങനെ കണ്ടെത്താം?'), ('V', 'wide', 'കസ്റ്റമർമാർ എവിടെ സമയം ചെലവഴിക്കുന്നു എന്ന് നോക്കുക.'), ('V', 'V', 'ഒരു പ്രധാന ചാനൽ തിരഞ്ഞെടുത്ത് ആദ്യം പരീക്ഷിക്കുക.'), ('A', 'wide', 'ശരി, ആദ്യം ഒരു ചാനലിൽ മാത്രം ശ്രദ്ധ കേന്ദ്രീകരിക്കാം.')],
 'കൃത്യമായ ലക്ഷ്യമുണ്ടെങ്കിൽ,\nവളർച്ച എളുപ്പമാകും.', topics.CTAS['gtm'][1], theme='tip',
 cap_ml='കേരളത്തിൽ സംരംഭം തുടങ്ങുന്നവർ ജിടിഎം പ്ലാൻ തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഇത് പ്രൊജക്റ്റ് റിപ്പോർട്ടിലും സഹായിക്കും.',
 cap_en='Key points to consider while preparing a GTM plan for your business in Kerala. This also helps in project reports.',
 cap_mg='Keralayil samrambham thudangunnavar GTM plan thayarakkumbol sraddhikkenda karyangal.')

duo('gmd008', 'd2c_launch', 'A', 'home', 'പ്രോഡക്റ്റ് റെഡി, പക്ഷേ സെയിൽ\nഇല്ലെങ്കിൽ ചെയ്യേണ്ടത്.', [('A', 'wide', 'അരുണേ, ഉൽപ്പന്നം തയ്യാറാണ്, പക്ഷേ ആദ്യ വിൽപ്പന നടക്കുന്നില്ല എന്താകും കാരണം?'), ('V', 'V', 'സ്നേഹേ, സ്ഥാപകൻ തന്നെ നേരിട്ട് വിപണിയിൽ ഇറങ്ങി വിൽക്കാൻ ശ്രമിക്കണം.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് മാറ്റം വരുന്നത്?'), ('V', 'wide', 'ആളുകളുടെ എതിർപ്പുകൾ നേരിട്ട് മനസ്സിലാക്കാം.'), ('V', 'V', 'അതിന് ശേഷം മാത്രം കൃത്യമായ സെയിൽസ് സ്ക്രിപ്റ്റ് തയ്യാറാക്കുക.'), ('A', 'wide', 'ഞാൻ നേരിട്ട് കസ്റ്റമറോട് സംസാരിച്ചു തുടങ്ങാം.')],
 'സ്ഥാപകൻറെ നേരിട്ടുള്ള വിൽപ്പന,\nവിപണി മാറ്റിമറിക്കും.', topics.CTAS['gtm'][0], theme='new',
 cap_ml='പുതിയ ഉൽപ്പന്നങ്ങൾ വിപണിയിൽ എത്തിക്കുമ്പോൾ സ്ഥാപകൻ നേരിട്ട് വിൽക്കേണ്ടതിന്റെ പ്രാധാന്യം എന്തുകൊണ്ട് എന്ന് അറിയുക.',
 cap_en='Understand why founder-led sales are crucial when launching new products in the market.',
 cap_mg='Puthiya ulppannangal vipariyil ethikkumbol sthapakan nerittu vilkkendathinte pradhanyam ariyuka.')

