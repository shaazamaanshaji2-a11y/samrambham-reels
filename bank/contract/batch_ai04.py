# contract: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd006', 'vendor_deal', 'A', 'office', 'വെണ്ടർ കരാറിൽ നിർബന്ധമായി വേണ്ട\nകാര്യങ്ങൾ ഏതെല്ലാം?', [('A', 'wide', 'രാഹുലേ, സാധനങ്ങൾ സപ്ലൈ ചെയ്യുന്ന വെണ്ടറുമായി പുതിയ കരാർ വയ്ക്കുകയാണ്.'), ('V', 'V', 'നേഹേ, വളരെ നല്ല കാര്യം. സ്കോപ്പ് ഓഫ് വർക്കും പേയ്മെൻ്റ് ടേംസും കൃത്യമായി എഴുതണം.'), ('A', 'A', 'വേറെ എന്തൊക്കെയാണ് പ്രത്യേകം ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'സാധനം വൈകിയാൽ എന്ത് ചെയ്യണം, തർക്കം വന്നാൽ എങ്ങനെ തീർപ്പാക്കണം എന്ന് വേണം.'), ('V', 'V', 'ഒപ്പം കോൺഫിഡൻഷ്യാലിറ്റിയും കരാർ അവസാനിപ്പിക്കാനുള്ള വഴികളും ചേർക്കണം.'), ('A', 'wide', 'ശരിയാണ്, ഇതെല്ലാം വ്യക്തമായി മുൻകൂട്ടി എഴുതി വെക്കാം.')],
 'വ്യക്തമായ കരാർ\nബിസിനസിന് സുരക്ഷ', topics.CTAS['contract'][1], theme='faq',
 cap_ml='കേരളത്തിൽ ബിസിനസ് ചെയ്യുമ്പോൾ വെണ്ടർ കരാറുകൾ വളരെ പ്രധാനമാണ്. പേയ്മെൻ്റ് ടേംസും സപ്ലൈ സമയവും കൃത്യമായി കരാറിൽ രേഖപ്പെടുത്തണം. കരാറുകളെക്കുറിച്ച് കൂടുതൽ അറിയാൻ കമൻ്റ് ചെയ്യൂ. നിങ്ങളുടെ ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Vendor contracts are crucial for every business in Kerala. Ensure clear payment terms and delivery timelines in your agreement. Send this to a friend running a shop.',
 cap_mg='Kerala-yil business cheyyumpol vendor contract-ukal valare pradhanamanu. Payment terms-um supply samayavum karthyamaayi rekhapepeduthanam. Ningalude business cheyyunna koottukaranu ithu ayachu kodukku.')
