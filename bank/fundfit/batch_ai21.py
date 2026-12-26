# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd050', 'profitable_shop', 'B', 'shop', 'ലോൺ എടുക്കണോ അതോ ഇൻവെസ്റ്ററെ എടുക്കണോ?', [('A', 'wide', 'സുരേഷേ, ലോൺ എടുക്കണോ അതോ ഇൻവെസ്റ്ററെ എടുക്കണോ?'), ('V', 'V', 'ബിനൂ, ബിസിനസ് ലാഭത്തിൽ ആണെങ്കിൽ ലോൺ ആണ് നല്ലത്.'), ('A', 'A', 'എന്തുകൊണ്ടാണ് ഇൻവെസ്റ്ററെ ഒഴിവാക്കേണ്ടത്?'), ('V', 'wide', 'ഇൻവെസ്റ്റർക്ക് ഭാവിയിലെ ലാഭത്തിൽ പങ്കു നൽകേണ്ടി വരും.'), ('V', 'V', 'എന്നാൽ ലോൺ തിരിച്ചടച്ചാൽ പിന്നെ ബാധ്യത തീർന്നു.'), ('A', 'wide', 'വളർച്ചയ്ക്ക് ഏതാണ് കൂടുതൽ നല്ലത്?')],
 'സ്ഥിരമായ ലാഭമുള്ള ബിസിനസിന്\nലോൺ ആണ് നല്ലത്', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='ബിസിനസിന് പണം ആവശ്യമായി വരുമ്പോൾ ലോൺ എടുക്കുന്നതാണോ അതോ ഇൻവെസ്റ്ററെ കണ്ടെത്തുന്നതാണോ നല്ലത് എന്ന് പലർക്കും സംശയമുണ്ട്. ലാഭത്തിൽ നടക്കുന്ന സ്ഥാപനങ്ങൾക്ക് ലോൺ എടുകുന്നതാണ് ലാഭകരം. ഈ വീഡിയോ കണ്ടു നോക്കൂ.',
 cap_en='Choosing between a loan and an investor for your business expansion. Watch this to understand what works best for a profitable setup.',
 cap_mg='Bisinesile panam thevavarumbol loan edukanathano investorine edukanathano nallathu? Innu ithu parishodhikkam.')

duo('ffd051', 'stock_credit', 'B', 'teashop', 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ ഉള്ള\nഒളിഞ്ഞ ചെലവ്', [('A', 'wide', 'വിഷ്ണൂ, കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ ഉള്ള ഒളിഞ്ഞ ചെലവ് എന്താണ്?'), ('V', 'V', 'അനൂ, സപ്ലൈയേഴ്സ് നൽകുന്ന ക്രെഡിറ്റിന് വലിയ വില നൽകേണ്ടി വരാം.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'ക്യാഷ് ഡിസ്കൗണ്ട് നഷ്ടപ്പെടാനും സാധ്യതയുണ്ട്.'), ('V', 'V', 'ഇത് പലപ്പോഴും വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിനേക്കാൾ ചെലവേറിയതാണ്.'), ('A', 'wide', 'ഇനിമുതൽ കണക്ക് നോക്കി മാത്രം വാങ്ങാം.')],
 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ\nഒളിഞ്ഞിരിക്കുന്ന ചെലവുകൾ അറിയുക', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ പലപ്പോഴും നമ്മൾ അതിന്റെ യഥാർത്ഥ ചെലവ് ശ്രദ്ധിക്കാറില്ല. ക്യാഷ് ഡിസ്കൗണ്ട് നഷ്ടപ്പെടുന്നതും ഉയർന്ന വില നൽകേണ്ടി വരുന്നതും എങ്ങനെയെന്ന് നോക്കാം.',
 cap_en='The hidden costs of buying stock on credit. Understand why supplier credit can sometimes cost more than working capital.',
 cap_mg='Kadamayi stock edukumpol ulla ollinja chelvu enthanennu ariyo? Innu ithu kurichu ariyam.')

