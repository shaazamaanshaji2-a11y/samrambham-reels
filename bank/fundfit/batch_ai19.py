# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd044', 'profitable_shop', 'A', 'shop', 'ലോൺ എടുക്കണോ അതോ ഇൻവെസ്റ്ററെ എടുക്കണോ?', [('A', 'wide', 'സുരേഷേ, ബിസിനസ് വളർത്താൻ ലോൺ ആണോ അതോ ഇൻവെസ്റ്ററെ എടുക്കണോ നല്ലത്?'), ('V', 'V', 'ബിനൂ, സ്ഥിരമായി ലാഭമുള്ള ബിസിനസിന് ലോൺ എടുക്കുന്നതാണ് പലപ്പോഴും ലാഭകരം.'), ('A', 'A', 'എന്നാൽ പിന്നെ ഇൻവെസ്റ്ററെ എടുത്തുകൂടേ?'), ('V', 'wide', 'ഇൻവെസ്റ്റർക്ക് ഭാവിയിലെ ലാഭത്തിന്റെ വിഹിതം എന്നും നൽകേണ്ടി വരും.'), ('V', 'V', 'എന്നാൽ ലോൺ തിരിച്ചടച്ചു കഴിഞ്ഞാൽ ആ ബാധ്യത തീരുന്നു.'), ('A', 'wide', 'ശരി, തുകയുടെ കണക്ക് നോക്കി മാത്രം ഇനി തീരുമാനമെടുക്കാം.')],
 'ലാഭത്തിന്റെ വിഹിതം\nനൽകുന്നതിനേക്കാൾ\nപലപ്പോഴും ലോൺ ആണ് നല്ലത്', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='ബിസിനസിലേക്ക് പണം കണ്ടെത്താൻ ലോൺ എടുക്കുന്നതാണോ അതോ ഇൻവെസ്റ്ററെ കൂട്ടുന്നതാണോ നല്ലത്? രണ്ടും തമ്മിലുള്ള വ്യത്യാസം അറിയാം.',
 cap_en='Should you take a business loan or bring in an investor for your shop in Kerala? Here is how to decide.',
 cap_mg='Business-ilekku panam kandethan loan edkunathano investor-e kuttunathano nallathu?')

duo('fft045', 'stock_credit', 'B', 'teashop', '3 കാര്യം: കടമായി സ്റ്റോക്ക്\nഎടുക്കുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, കടമായി സ്റ്റോക്ക് വാങ്ങുമ്പോൾ എന്ത് വലിയ ചെലവാണ് വരുന്നത്?'), ('V', 'V', 'അനൂ, ക്രെഡിറ്റ് വിലയും ക്യാഷ് ഡിസ്കൗണ്ട് നഷ്ടപ്പെടുന്നതുമാണ് ഒളിഞ്ഞ ചെലവ്.'), ('A', 'A', 'അത് ലോണിനേക്കാൾ കൂടുതൽ ആകുമോ?'), ('V', 'wide', 'പലപ്പോഴും സപ്ലൈയർ നൽകുന്ന കടത്തിന്റെ വില ലോൺ പലിശയേക്കാൾ കൂടും.'), ('V', 'V', 'കണക്കുകൂട്ടി നോക്കാതെ കടം വാങ്ങിയാൽ ലാഭം നഷ്ടപ്പെടും.'), ('A', 'wide', 'ഇനിമുതൽ ഈ കാര്യം പ്രത്യേകം ശ്രദ്ധിക്കാം.')],
 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ\nഒളിഞ്ഞിരിക്കുന്ന ചെലവ്\nശ്രദ്ധിക്കുക', topics.CTAS['fundfit'][1], theme='tip',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ പലരും അറിയാത്ത ചില ഒളിഞ്ഞ ചെലവുകൾ ഉണ്ട്. ഇത് ബിസിനസിനെ എങ്ങനെ ബാധിക്കും?',
 cap_en='Hidden costs of buying stock on credit and why working capital loan might be cheaper.',
 cap_mg='Kadamayi stock edukumpol palarum ariyatha chil olinja chilavukal undu.')

duo('ffd046', 'partnership_raise', 'B', 'office', 'പാർട്ണർഷിപ്പ് ഫേമിൽ ഇൻവെസ്റ്ററെ\nഎടുക്കാമോ?', [('A', 'wide', 'രാഹുലേ, പാർട്ണർഷിപ്പ് ബിസിനസിൽ പുതിയൊരു ഇൻവെസ്റ്ററെ പെട്ടെന്ന് ചേർക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, പാർട്ണർഷിപ്പ് ഫേമിൽ ഷെയറുകൾ ഇല്ല, പുതിയ ആൾ പാർട്ണർ ആയി വരണം.'), ('A', 'A', 'അപ്പോൾ ബാധ്യതകളും മാറുமோ?'), ('V', 'wide', 'അതെ, എല്ലാ പങ്കാളികളുടെയും ഉത്തരവാദിത്തങ്ങളും സമ്മതവും ഇവിടെ പ്രധാനമാണ്.'), ('V', 'V', 'അല്ലെങ്കിൽ ഫേം കമ്പനിയായി മാറ്റേണ്ടി വരും.'), ('A', 'wide', 'ഇത് അറിയാതെ ആളെ ചേർക്കാൻ നോക്കിയത് നന്നായി ഒഴിവാക്കി.')],
 'പാർട്ണർഷിപ്പിൽ ഇൻവെസ്റ്ററെ\nചേർക്കുമ്പോൾ\nഎല്ലാ പങ്കാളികളുടെയും സമ്മതം\nവേണം', topics.CTAS['fundfit'][0], theme='new',
 cap_ml='പാർട്ണർഷിപ്പ് ബിസിനസിൽ പുതിയ നിക്ഷേപകരെ ചേർക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട നിയമപരമായ പ്രധാന കാര്യങ്ങൾ.',
 cap_en='How to bring an investor into a partnership firm in Kerala without legal issues.',
 cap_mg='Partnership business-il puthiya nishpekare cherkkumpol arinjirikkanulla karyangal.')

