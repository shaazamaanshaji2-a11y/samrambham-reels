# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd017', 'small_shop', 'A', 'teashop', 'ആപ്പ് വേണ്ടിവരുമോ അതോ ഈ സംവിധാനം മതി?', [('A', 'wide', 'വിഷ്ണൂ, എപ്പോഴാണ് പ്രത്യേക ആപ്പ് തന്നെ വേണ്ടത്?'), ('V', 'V', 'അനൂ, കൂടുതൽ ഹാർഡ്\u200cവെയർ ഫീച്ചറുകൾ വേണമെങ്കിൽ.'), ('A', 'A', 'സാധാരണ ആവശ്യങ്ങൾക്ക് ഇത് ധാരാളമാണ്.'), ('V', 'wide', 'ആവശ്യങ്ങൾ തിരിച്ചറിഞ്ഞ് മാത്രം തിരഞ്ഞെടുക്കുക.')],
 'ആവശ്യങ്ങൾ നോക്കി\nമാത്രം തീരുമാനിക്കുക', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='എല്ലാ ബിസിനസിനും വലിയ ആപ്പ് വേണമെന്നില്ല. നിങ്ങളുടെ ആവശ്യത്തിന് ഏതാണ് അനുയോജ്യമെന്ന് നോക്കൂ.',
 cap_en='Not every business needs a heavy app. See what suits your specific requirements best.',
 cap_mg='Ella business-num valiya app venamenna illa. Ningalude avashyathinu ethanu anojyamennu nookko.')

duo('pwt018', 'startup', 'A', 'office', '3 കാര്യം: പുതിയ സംരംഭകർ ഇത് ചെയ്യണം', [('A', 'wide', 'രാഹുലേ, ആപ്പ് തുടങ്ങും മുൻപ് ഈ മൂന്ന് കാര്യം നോക്കൂ.'), ('V', 'V', 'നേഹേ, ആദ്യം ഉപയോക്താക്കളുടെ ആവശ്യം മനസ്സിലാക്കുക.'), ('A', 'A', 'പിന്നീട് സാങ്കേതിക വിദ്യ കൃത്യമായി തിരഞ്ഞെടുക്കുക.'), ('V', 'wide', 'വലിയ ചിലവുകളിലേക്ക് ചാടിയിറങ്ങരുത്.')],
 'തുടക്കം തന്നെ വേണം\nകൃത്യമായ ഒരു പ്ലാൻ', topics.CTAS['pwa'][0], theme='tip',
 cap_ml='ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this to a friend who is starting a business.',
 cap_mg='Business thudangunna suhruthinu ith ayachu kodukku.')

