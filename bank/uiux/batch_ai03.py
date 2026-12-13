# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd010', 'product_team', 'B', 'classroom', 'കോഡ് എഴുതും മുൻപ് ഫിഗ്മ പ്രോട്ടോടൈപ്പ്', [('A', 'wide', 'ആദർശേ, ആദ്യം തന്നെ കോഡ് എഴുതാറുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, പിന്നെ എന്തിനാണ് പ്രോട്ടോടൈപ്പ്?'), ('A', 'A', 'ചെലവ് കുറയ്ക്കാൻ സഹായിക്കും.'), ('V', 'wide', 'മാറ്റങ്ങൾ വരുത്താൻ വളരെ എളുപ്പമാണ്.')],
 'മുൻകൂട്ടി കാണാം\nചെലവ് കുറയ്ക്കാം', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='കോഡ് എഴുതുന്നതിന് മുൻപ് ഫിഗ്മ പ്രോട്ടോടൈപ്പ് ചെയ്യുന്നത് എന്തിനാണ്? ഡിജിറ്റൽ സംരംഭകർ ഇത് അറിഞ്ഞിരിക്കേണ്ടത് എന്തുകൊണ്ട്?',
 cap_en='Why do a Figma prototype before writing code? Why should digital entrepreneurs know this?',
 cap_mg='Code ezhuthunnatinu munpu Figma prototype cheyyunnathu enthaaninu? Digital sambarambakar ithu arinjirikkendathu enthenthukondu?')

duo('uxt011', 'nri_business', 'A', 'gulfoffice', '3 കാര്യം: മികച്ച ഡിസൈൻ തിരഞ്ഞെടുക്കാൻ', [('A', 'wide', 'ആസിഫേ, വെബ്സൈറ്റ് തുടങ്ങുന്നതിന് മുൻപ്.'), ('V', 'V', 'ഷഹാനേ, എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('A', 'A', 'ലളിതമായ ഘടനയും ഫോണ്ടുകളും.'), ('V', 'wide', 'ഇവയാണ് പ്രധാനം.')],
 'ശരിയായ തീരുമാനം\nബിസിനസ്സ് വളർത്തും', topics.CTAS['uiux'][0], theme='tip',
 cap_ml='മികച്ച ഡിസൈൻ തിരഞ്ഞെടുക്കാൻ അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='What are the 3 important things to know to choose a good design? Ask your doubts.',
 cap_mg='Mikacha design theranj edukkaan arinjirikkendathaaya pradhanapeta 3 kaaryangal enthenthokkeyaanu? Ningalude samshayangal chodikku.')
