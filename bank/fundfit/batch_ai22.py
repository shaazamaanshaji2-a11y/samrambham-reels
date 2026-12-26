# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd052', 'profitable_shop', 'A', 'shop', 'ലോൺ എടുക്കണോ ഇൻവെസ്റ്ററെ എടുക്കണോ?', [('A', 'wide', 'സുരേഷേ, ലോൺ എടുക്കണോ ഇൻവെസ്റ്ററെ എടുക്കണോ?\nഏതാണ് ബിസിനസിന് നല്ലത്?'), ('V', 'V', 'ബിനൂ, ലാഭമുള്ള ബിസിനസിന് ലോൺ ആണ് നല്ലത്.\nഇൻവെസ്റ്റർക്ക് ലാഭം വീതിച്ചു നൽകണം.'), ('A', 'A', 'ലോൺ തിരിച്ചടച്ചാൽ തീർന്നില്ലേ?'), ('V', 'wide', 'അതെ, ഇൻവെസ്റ്റർ കമ്പനിയിൽ ഓഹരി എടുക്കും.\nഭാവിയിലെ ലാഭവും നൽകേണ്ടി വരും.'), ('A', 'A', 'വലിയ വളർച്ചയ്ക്ക് എന്താണ് പോംവഴി?'), ('V', 'V', 'സ്ഥിരമായി ലാഭമുള്ള സ്ഥാപനങ്ങൾക്ക് ലോൺ.\nവലിയ മാറ്റങ്ങൾക്ക് ഇൻവെസ്റ്റർ വേണം.'), ('A', 'wide', 'ശരി, ബാങ്ക് ലോൺ തന്നെ നോക്കാം.')],
 'ലാഭമുള്ള ബിസിനസിൽ ലോൺ മെച്ചം,\nഓഹരി നഷ്ടപ്പെടില്ല.', topics.CTAS['fundfit'][0], theme='crm',
 cap_ml='കേരളത്തിൽ ബിസിനസ് വളർത്താൻ ലോൺ എടുക്കണോ അതോ ഇൻവെസ്റ്ററെ കണ്ടെത്തണോ എന്ന് സംശയമുണ്ടോ? ബാങ്ക് ലോൺ എക്വിറ്റിയെക്കാൾ എങ്ങനെയെന്ന് അറിയാം.',
 cap_en='Confused between taking a business loan or bringing in an investor in Kerala? Understand the difference before you decide.',
 cap_mg='Keralathil business valarthan loan edukkano atho investorne kandethano ennu samshayam undo? Bank loan equitykkalum enganeyennu ariyam.')

duo('ffd053', 'stock_credit', 'A', 'teashop', 'കടമായി സ്റ്റോക്ക് എടുക്കുന്നതിന്റെ\nഒളിഞ്ഞ ചെലവ്', [('A', 'wide', 'വിഷ്ണൂ, കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ\nഎന്താണ് ഒളിഞ്ഞിരിക്കുന്ന ചെലവ്?'), ('V', 'V', 'അനൂ, സപ്ലൈയർ നൽകുന്ന വിലകൂടിയ സാധനങ്ങളും\nനഷ്ടപ്പെടുന്ന കാഷ് ഡിസ്കൗണ്ടും ആണ്.'), ('A', 'A', 'അത് ലോണിനേക്കാൾ കൂടുമോ?'), ('V', 'wide', 'പലപ്പോഴും വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിനേക്കാൾ\nചെലവ് ഇതിന് വരാറുണ്ട്.'), ('A', 'A', 'കണക്ക് കൂട്ടി നോക്കണ്ടേ?'), ('V', 'V', 'തീർച്ചയായും, കണക്ക് നോക്കിയില്ലെങ്കിൽ\nലാഭം മുഴുവൻ അതിൽ പോകും.'), ('A', 'wide', 'ഇനിമുതൽ ശ്രദ്ധിക്കാം.')],
 'കട സ്റ്റോക്കിന്റെ ഒളിഞ്ഞ ചെലവ്\nലാഭം കുറയ്ക്കും.', topics.CTAS['fundfit'][1], theme='faq',
 cap_ml='കേരളത്തിലെ കടകളിൽ കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ നഷ്ടമാകുന്ന ഡിസ്കൗണ്ടും ഒളിഞ്ഞിരിക്കുന്ന ചെലവുകളും അറിയാം.',
 cap_en='Know the hidden costs and lost cash discounts when buying stock on credit for your shop in Kerala.',
 cap_mg='Keralathile kadakalil kadamayi stock edukkumbol nashtamakuna discountum olinjirikuma chelavukalum ariyam.')

