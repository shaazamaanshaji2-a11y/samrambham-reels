# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd065', 'stock_credit', 'A', 'shop', 'കടമായി സ്റ്റോക്ക് എടുക്കുന്നതിന്റെ\nഒളിഞ്ഞ ചെലവ് എന്താണ്?', [('A', 'wide', 'സുരേഷേ, കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ എന്താണ് ഒളിഞ്ഞിരിക്കുന്ന ചെലവ്?'), ('V', 'V', 'ബിനൂ, സപ്ലൈയർ ഡിസ്കൗണ്ട് കിട്ടാതെ വരുന്നതും കൂടിയ വിലയുമാണ് പ്രശ്നം.'), ('A', 'A', 'അത് ലോണിനേക്കാൾ കൂടുമോ?'), ('V', 'wide', 'ചിലപ്പോൾ ക്യാഷ് ഡിസ്കൗണ്ട് നഷ്ടപ്പെടുന്നത് വലിയ തുകയാകും.'), ('V', 'V', 'വർക്കിംഗ് ക്യാപിറ്റൽ ലോൺ എടുത്താൽ ചിലപ്പോൾ ലാഭകരമാകും.'), ('A', 'wide', 'ഇനി ഇത് കണക്കാക്കി മാത്രം സ്റ്റോക്ക് എടുക്കാം.')],
 'കടം വാങ്ങും മുൻപ്\nഒളിഞ്ഞ ചെലവ് നോക്കൂ', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ ക്യാഷ് ഡിസ്കൗണ്ട് നഷ്ടപ്പെടുന്നത് ശ്രദ്ധിക്കണം. ഇത് ലോണിനേക്കാൾ ചെലവ് കൂട്ടാം. ബിസിനസ് ലോൺ വിവരങ്ങൾക്ക് ഈ വീഡിയോ കാണൂ.',
 cap_en='Understand the hidden cost of taking stock on credit versus using working capital loans for your shop in Kerala.',
 cap_mg='Kadamayi stock edukumpol cash discount nashtapedunnathu sradhikkanam. It loaninekal chilav koottam.')

duo('ffd066', 'partnership_raise', 'B', 'office', 'പാർട്ണർഷിപ്പ് ഫേമിൽ ഇൻവെസ്റ്ററെ\nഎടുക്കാമോ?', [('A', 'wide', 'രാഹുലേ, പാർട്ണർഷിപ്പ് ഫേമിലേക്ക് പുതിയ ഇൻവെസ്റ്ററെ എങ്ങനെ കൊണ്ടുവരും?'), ('V', 'V', 'നേഹേ, പാർട്ണർഷിപ്പിൽ ഷെയറുകൾ ഇല്ല, പുതിയ പങ്കാളിയായി ചേർക്കണം.'), ('A', 'A', 'അപ്പോൾ എല്ലാ പങ്കാളികളുടെയും സമ്മതം വേണോ?'), ('V', 'wide', 'തീർച്ചയായും, അല്ലെങ്കിൽ കമ്പനിയായി മാറ്റേണ്ടി വരും.'), ('V', 'V', 'എല്ലാ പങ്കാളികളുടെയും ബാധ്യതയും ഇതിൽ വരും.'), ('A', 'wide', 'ഇത് മനസ്സിലാക്കി മാത്രം આગળ നീങ്ങാം.')],
 'പങ്കാളി ആകുമ്പോൾ\nഎല്ലാവരുടെയും സമ്മതം വേണം', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='പാർട്ണർഷിപ്പ് ഫേമിൽ പുതിയ നിക്ഷേപകരെ എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. കേരളത്തിലെ ബിസിനസ് സംരംഭകർക്കായി ഈ വിവരം ഷെയർ ചെയ്യൂ.',
 cap_en='How to bring investors into a partnership firm and what it means for liabilities.',
 cap_mg='Partnership firmil puthiya nishpekakare edukkumpol sradhikkenda karyangal. Share this with a business friend.')

duo('fft067', 'profitable_shop', 'A', 'teashop', '3 കാര്യം: ഈട് ഇല്ലാതെ ലോൺ കിട്ടുമോ?', [('A', 'wide', 'വിഷ്ണൂ, ഈട് ഒന്നും ഇല്ലാതെ ബിസിനസിന് ലോൺ കിട്ടുമോ സുഹൃത്തേ?'), ('V', 'V', 'അനൂ, സിജിറ്റ്എംഎസ്ഇ സ്കീം വഴി ഈട് ഇല്ലാതെ ലോൺ ലഭിക്കാറുണ്ട്.'), ('A', 'A', 'അതിന്റെ തുക എത്ര വരെയാണ്?'), ('V', 'wide', 'അഞ്ച് കോടിയിൽ നിന്നും പത്ത് കോടിയായി ഉയർത്തിയിട്ടുണ്ട്.'), ('V', 'V', 'ബാങ്ക് മാനദണ്ഡങ്ങൾ അനുസരിച്ചാണ് അപ്പ്രൂവൽ.'), ('A', 'wide', 'ഈ സ്കീമിനെക്കുറിച്ച് ബാങ്കിൽ ചോദിച്ചു നോക്കാം.')],
 'ഈട് ഇല്ലാത്ത ലോണിന്\nസിജിറ്റ്എംഎസ്ഇ നോക്കൂ', topics.CTAS['fundfit'][0], theme='tip',
 cap_ml='ഈട് ഇല്ലാതെ ബിസിനസ് ലോൺ കിട്ടാൻ സിജിറ്റ്എംഎസ്ഇ സ്കീം സഹായിക്കും. പുതിയ പരിധി അറിയാൻ ഈ വീഡിയോ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Collateral-free business loans under the credit guarantee scheme for MSMEs in Kerala.',
 cap_mg='eed illathe business loan kittan scheme sahayikkum. Send this to your friend starting a shop.')

