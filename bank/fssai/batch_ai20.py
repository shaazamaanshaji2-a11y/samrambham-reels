# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd046', 'cloud_kitchen', 'A', 'canteen', 'ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ ലൈസൻസ്\nനിർബന്ധമാണോ?', [('A', 'wide', 'അമലേ, ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ ലൈസൻസ് നിർബന്ധമാണോ?'), ('V', 'V', 'ആതിരേ, അതെ, ഓരോ യൂണിറ്റിനും പ്രത്യേകമായി ലൈസൻസ് വേണം.'), ('A', 'A', 'ഓൺലൈൻ ആപ്പുകൾക്ക് ഇത് ചോദിക്കുമോ?'), ('V', 'wide', 'ഡെലിവറി ആപ്പുകൾ എഫ്എസ്എസ്എഐ നമ്പർ നിർബന്ധമായും ചോദിക്കും.'), ('V', 'V', 'ഇത് പോർട്ടലിൽ അപേക്ഷിച്ചു വാങ്ങാൻ സാധിക്കുന്നതാണ്.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ പോർട്ടലിൽ അപേക്ഷ നൽകാം.')],
 'ഓൺലൈൻ ഓർഡറുകൾക്ക്\nലൈസൻസ് അത്യാവശ്യമാണ്', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്ക് എഫ്എസ്എസ്എഐ ലൈസൻസ് എങ്ങനെയെന്ന് അറിയാം. പോർട്ടലിൽ കൃത്യമായി അപേക്ഷിക്കുക.',
 cap_en='Learn how to get an FSSAI licence for a cloud kitchen business in Kerala through the official portal.',
 cap_mg='Cloud kitchen thudangan agrahikkunnavarkku FSSAI licence enganeyennu ariyam. Portalil apekshikkuka.')

duo('fsd047', 'packaged_food', 'A', 'shop', 'ഫുഡ് ലേബലിൽ നിർബന്ധമായി എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'സുരേഷേ, ഫുഡ് ലേബലിൽ നിർബന്ധമായി എന്തൊക്കെ വേണം?'), ('V', 'V', 'ബിനൂ, ഉൽപ്പന്നത്തിന്റെ പേരും ചേരുവകളും കൃത്യമായി എഴുതണം.'), ('A', 'A', 'തീയതികൾ ചേർക്കേണ്ടത് എങ്ങനെയാണ്?'), ('V', 'wide', 'നിർമ്മാണ തീയതിയും കാലാവധിയും ലേബലിൽ കാണിക്കണം.'), ('V', 'V', 'പതിനാലക്ക നമ്പറും വെജ് ലോഗോയും നിർബന്ധമാണ്.'), ('A', 'wide', 'ഞാൻ പാക്കറ്റ് ലേബലുകൾ ഉടൻ പരിശോധിക്കാം.')],
 'പാക്കറ്റ് ലേബലിൽ\nഎല്ലാം കൃത്യമായി ചേർക്കുക', topics.CTAS['fssai'][1], theme='new',
 cap_ml='പാക്കറ്റ് ഭക്ഷണങ്ങൾ വിൽക്കുന്നവർ ലേബലിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം എന്ന് നോക്കാം. ഈ വിവരം ഫുഡ് ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check what mandatory details must be printed on packaged food labels before selling in Kerala.',
 cap_mg='Packaged food cheyyunnavar labelil entokke ulppaduthanam ennu nokkam. Share this to your friend.')

duo('fst048', 'home_baker', 'A', 'home', '3 കാര്യം: ഹോം ബേക്കർമാർ അറിയാൻ', [('A', 'wide', 'അരുണേ, ഹോം ബേക്കർമാർക്ക് എഫ്എസ്എസ്എഐ വേണോ?'), ('V', 'V', 'സ്നേഹേ, തീർച്ചയായും, ചെറിയ സംരംഭങ്ങൾക്കും ഇത് ബാധകമാണ്.'), ('A', 'A', 'ഏത് വിഭാഗത്തിൽ ആണ് വരുന്നത്?'), ('V', 'wide', 'വരുമാന പരിധി അനുസരിച്ച് രജിസ്ട്രേഷൻ എടുക്കാം.'), ('V', 'V', 'ഫോസ്കോസ് പോർട്ടൽ വഴി ഇതിനായി അപേക്ഷിക്കാവുന്നതാണ്.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ പോർട്ടൽ നോക്കാം.')],
 'രജിസ്ട്രേഷൻ നടപടികൾ\nഎളുപ്പത്തിൽ പൂർത്തിയാക്കാം', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='ഹോം ബേക്കറി നടത്തുന്നവർ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three important FSSAI registration points every home baker in Kerala should know.',
 cap_mg='Home bakery nadathunnavar arinjirikkanulla moonnu karyangal. Send this reel to a friend.')

