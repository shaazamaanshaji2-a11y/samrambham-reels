# dash: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd036', 'owner_abroad', 'B', 'home', 'ഡെയ്\u200cലി ഓണർ നോക്കേണ്ട പ്രധാന കണക്കുകൾ?', [('A', 'wide', 'അരുണേ, എല്ലാ റിപ്പോർട്ടുകളും ഓരോന്നായി നോക്കാൻ സമയമില്ല.'), ('V', 'V', 'സ്നേഹേ, വേണ്ടപ്പെട്ട വിവരങ്ങൾ മാത്രം എങ്ങനെ ഒറ്റനോട്ടത്തിൽ കാണാം?'), ('A', 'A', 'ഡാഷ്ബോർഡിൽ പ്രധാനപ്പെട്ട നമ്പറുകൾ മാത്രം കാണിക്കാം.'), ('V', 'wide', 'സമയം ലാഭിക്കാൻ ഇത് സഹായിക്കും.')],
 'പ്രധാന കണക്കുകൾ\nഒറ്റനോട്ടത്തിൽ', topics.CTAS['dash'][0], theme='faq',
 cap_ml='ബിസിനസ് ഉടമകൾ ദിവസവും നോക്കേണ്ട പ്രധാന നമ്പറുകൾ ഡാഷ്ബോർഡിൽ ക്രമീകരിക്കാം. നിങ്ങൾ ഏതെല്ലാം കണക്കുകളാണ് നോക്കാറുള്ളത്?',
 cap_en='View the most important daily numbers for business owners on a single screen. What metrics do you track?',
 cap_mg='Business odamakal divasavum nokkenda pradhana numbers dashboard-il kramീകരിക്കam. Ningal ethellam kanakukal aanu nokkarullathu?')
