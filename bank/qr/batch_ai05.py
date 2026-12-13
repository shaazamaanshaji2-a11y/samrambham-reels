# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd024', 'restaurant', 'B', 'cafe', 'മേശപ്പുറത്തെ ആ ചെറിയ കോഡ് എന്തിനാണ്?', [('A', 'wide', 'റോഷാ, ഹോട്ടൽ മേശകളിൽ കാണുന്ന കോഡ് എന്തിനാണ്?'), ('V', 'V', 'ആൽവിനേ, അത് വെച്ച് എന്ത് ചെയ്യാം?'), ('A', 'A', 'ഫോൺ വെച്ച് സ്കാൻ ചെയ്താൽ ഫുഡ് ലിസ്റ്റ് കാണാം.'), ('V', 'wide', 'സമയം ഒരുപാട് ലാഭിക്കാം.')],
 'സ്കാൻ ചെയ്യാം\nവിവരങ്ങൾ അറിയാം', topics.CTAS['qr'][0], theme='crm',
 cap_ml='മേശപ്പുറത്തെ ചെറിയ കോഡിന്റെ ഉപയോഗം അറിയാമോ? ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know the use of table codes? Send this tip to your friends.',
 cap_mg='Meshappurathe cheriya codinte upayogam ariyamo? Ee vivaram koottukarkku ayachu kodukku.')
