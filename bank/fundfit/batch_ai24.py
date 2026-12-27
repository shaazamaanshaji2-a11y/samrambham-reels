# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd056', 'profitable_shop', 'B', 'shop', 'ലോൺ എടുക്കണോ ഇൻവെസ്റ്ററെ എടുക്കണോ?', [('A', 'wide', 'സുരേഷേ, ബിസിനസ് വികസിപ്പിക്കാൻ ലോൺ ആണോ ഇൻവെസ്റ്ററെ ആണോ എടുക്കേണ്ടത്?'), ('V', 'V', 'ബിനൂ, ലാഭമുള്ള ബിസിനസിന് ഓഹരി കൊടുക്കുന്നതിനേക്കാൾ നല്ലത് ലോൺ എടുക്കുന്നതാണ്.'), ('A', 'A', 'ഓഹരി കൊടുക്കുമ്പോൾ എന്താണ് പ്രശ്നം?'), ('V', 'wide', 'ഇൻവെസ്റ്റർക്ക് ഭാവിയിലെ എല്ലാ ലാഭത്തിലും സ്ഥിരമായി ഓഹരി നൽകേണ്ടി വരും.'), ('V', 'V', 'എന്നാൽ ലോൺ ആണെങ്കിൽ പലിശയടച്ചു തീർത്താൽ ബാധ്യത തീർന്നു കിട്ടും.'), ('A', 'wide', 'അപ്പോൾ സ്ഥിരമായി ലാഭം തരുന്ന ഷോപ്പിന് ലോൺ തന്നെയാണ് ലാഭകരം അല്ലേ?')],
 'ലാഭമുള്ള ബിസിനസിന്\nലോൺ ആണ് നല്ലത്', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='ബിസിനസ് വളർത്താൻ ലോൺ എടുക്കുന്നതാണോ ഇൻവെസ്റ്ററെ വെക്കുന്നതാണോ നല്ലത്? കേരളത്തിലെ സംരംഭകർ അറിയേണ്ട കാര്യങ്ങൾ.',
 cap_en='Should you take a business loan or bring in an investor for your shop in Kerala? Key points to consider.',
 cap_mg='Business valarthan loan edukannathano investor vekannathano nallathu? Kerala sthapanangalkulla tips.')

duo('ffd057', 'stock_credit', 'B', 'teashop', 'കടമായി സ്റ്റോക്ക് എടുക്കുന്നതിന്റെ\nഒളിഞ്ഞ ചെലവ്', [('A', 'wide', 'വിഷ്ണൂ, സപ്ലയറുടെ പക്കൽ നിന്നും കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('V', 'V', 'അനൂ, കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ ക്യാഷ് ഡിസ്കൗണ്ട് നഷ്ടപ്പെടാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'ചിലപ്പോൾ ആ കടത്തിന്റെ വില ബാങ്ക് ലോൺ പലിശയേക്കാൾ കൂടിപ്പോയേക്കാം.'), ('V', 'V', 'സപ്ലയർ വില കൂട്ടിയോ ഡിസ്കൗണ്ട് കളഞ്ഞോ ആണ് ആ കടം തരുന്നത്.'), ('A', 'wide', 'ഇത് ഞാൻ ശ്രദ്ധിച്ചിരുന്നില്ല, ഇനി കണക്ക് നോക്കി മാത്രം സ്റ്റോക്ക് എടുക്കാം.')],
 'കടമായി സ്റ്റോക്ക് എടുത്താൽ\nഒളിഞ്ഞിരിക്കുന്ന ചെലവ് ഏറെയാണ്', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ പലപ്പോഴും വലിയ തുക നഷ്ടമാകാറുണ്ട്. കേരളത്തിലെ വ്യാപാരികൾ ഈ കാര്യം ശ്രദ്ധിക്കുക.',
 cap_en='The hidden costs of buying stock on credit for your business in Kerala. Know the facts.',
 cap_mg='Kadamayi stock edukumbol ulla chalanavukal. Kerala business owners must check this.')

duo('fft058', 'partnership_raise', 'A', 'office', 'ഈട് ഇല്ലാതെ ലോൺ കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, ഈട് നൽകാൻ ഒന്നുമില്ലെങ്കിൽ ബാങ്കിൽ നിന്നും ബിസിനസ് ലോൺ കിട്ടുമോ?'), ('V', 'V', 'നേഹേ, സിജിറ്റ്എംഎസ്ഇ പദ്ധതി വഴി ഈട് ഇല്ലാതെ ലോൺ ലഭിക്കാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'ആർക്കൊക്കെയാണ് ഈ ലോണിന് അപേക്ഷിക്കാൻ സാധിക്കുന്നത്?'), ('V', 'wide', 'യോഗ്യതയുള്ള മൈക്രോ ചെറിയ സംരംഭങ്ങൾക്ക് ഇതിനായി ബാങ്കുകളെ സമീപിക്കാം.'), ('V', 'V', 'ഗാരണ്ടി പരിധി പത്ത് കോടി രൂപ വരെയായി ഉയർത്തിയിട്ടുണ്ട്.'), ('A', 'wide', 'ഈട് നൽകാൻ ഇല്ലാത്തവർക്ക് വലിയൊരു ആശ്വാസമാണിത്.')],
 'ഈട് ഇല്ലാതെ ലോൺ\nനേടാൻ വഴികളുണ്ട്', topics.CTAS['fundfit'][0], theme='tip',
 cap_ml='ഈട് ഇല്ലാതെ ബിസിനസ് ലോൺ കിട്ടുമോ? കേരളത്തിലെ സംരംഭകർക്കായി പ്രധാനപ്പെട്ട വിവരങ്ങൾ.',
 cap_en='Can you get a business loan without collateral in Kerala? Important scheme details.',
 cap_mg='Eedu illathe business loan kittumo? Details for Kerala business owners.')

