# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd027', 'home_baker', 'A', 'home', 'Own website aano Amazon/Flipkart aano?', [('A', 'wide', 'അരുണേ, മാർക്കറ്റ്\u200dപ്ലേസിൽ സ്വന്തം ബ്രാൻഡ് കാണിക്കാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ സ്വന്തം വെബ്സൈറ്റിന്റെ ഗുണം എന്താണ്?'), ('A', 'A', 'സ്വന്തം സൈറ്റിൽ ഉപഭോക്താക്കൾ നമ്മുടെ സ്വന്തമായിരിക്കും.'), ('V', 'wide', 'ബ്രാൻഡ് വളർത്താൻ സ്വന്തം സൈറ്റ് സഹായകരമാകും.')],
 'സ്വന്തം ബ്രാൻഡ് ഉണ്ടാക്കാൻ\nവെബ്സൈറ്റ് വേണം.', topics.CTAS['shop'][0], theme='faq',
 cap_ml='സ്വന്തം വെബ്സൈറ്റ് വേണോ അതോ മാർക്കറ്റ്\u200dപ്ലേസ് വേണോ? രണ്ടിന്റെയും വ്യത്യാസങ്ങൾ അറിയുക. നിങ്ങളുടെ ബിസിനസ് സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Own website or marketplace? Know the differences. Send this to your business friends.',
 cap_mg='Swantham website venam atho marketplace venam? Randidnteyum vyathyasangal ariyuka. Ningalude business friends-nu ithu ayachu kodukkoo.')

duo('spd028', 'boutique', 'A', 'shop', 'Online shop thudangum munpu 4 karyam', [('A', 'wide', 'സുരേഷേ, ഫോട്ടോയും വിലയും മാത്രം പോരാ ഓൺലൈൻ ഷോപ്പിന്.'), ('V', 'V', 'ബിനൂ, പിന്നെ എന്തൊക്കെയാണ് പ്രധാനമായി നോക്കേണ്ടത്?'), ('A', 'A', 'സ്റ്റോക്കും ഓർഡർ നോട്ടിഫിക്കേഷനും കൃത്യമായിരിക്കണം.'), ('V', 'wide', 'തുടങ്ങും മുമ്പ് ഇവയെല്ലാം ഉറപ്പാക്കുക.')],
 'ശരിയായ തയ്യാറെടുപ്പുകൾ\nവിജയം നൽകും.', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങും മുൻപ് അറിയേണ്ട കാര്യങ്ങൾ. ഡിജിറ്റൽ ഷോപ്പ് തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ടവ. നിങ്ങളുടെ ബിസിനസ് സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to know before starting an online shop. Important points for digital shops. Send this to your business friends.',
 cap_mg='Online shop thudangum munpu ariyenda kaaryangal. Digital shop thudangumbol shraddikkendavakal. Ningalude business friends-nu ithu ayachu kodukkoo.')

