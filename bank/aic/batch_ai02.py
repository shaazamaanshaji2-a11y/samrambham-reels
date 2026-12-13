# aic: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd007', 'shop_owner', 'A', 'shop', 'AI kondu ella divasavum post: engane?', [('A', 'wide', 'സുരേഷേ, AI കൊണ്ട് എല്ലാ ദിവസവും പോസ്റ്റ് ചെയ്യാൻ എങ്ങനെ?'), ('V', 'V', 'ബിനൂ, പോസ്റ്റ് ഷെഡ്യൂൾ സജ്ജമാക്കാൻ എന്ത് വേണം?'), ('A', 'A', 'AI ആശയങ്ങളും ചിത്രങ്ങളും സൃഷ്ടിച്ച്, ഷെഡ്യൂൾ സിസ്റ്റം വഴി ദിനംപ്രതി പോസ്റ്റ് ചെയ്യാം, പക്ഷേ ഗുണനിലവാരം പരിശോധിക്കണം.'), ('V', 'wide', 'പോസ്റ്റ് ചെയ്യുന്നതിനു മുൻപ് എല്ലാം പരിശോധിക്കുക.')],
 'ഗുണം പരിശോധിക്കുക\nപോസ്റ്റ് സുരക്ഷിതമാക്കൂ', topics.CTAS['aic'][0], theme='faq',
 cap_ml='AI ഉപയോഗിച്ച് വെബ്സൈറ്റ്, ഓൺലൈൻ ഷോപ്പ്, ആപ്പ്, ഇൻസ്റ്റാഗ്രാം ഓട്ടോമേഷൻ എന്നിവയുടെ ദിനംപ്രതി പോസ്റ്റുകൾ സജ്ജമാക്കാം. എന്നാൽ ഓരോ പോസ്റ്റും ഗുണം ഉറപ്പാക്കണം. നിങ്ങളുടെ ബിസിനസ്സ് ഇതിൽ നിന്ന് എങ്ങനെ ലാഭം നേടും?',
 cap_en='With AI you can schedule daily posts for website, online shop, app and Instagram automation. Yet each post must be quality‑checked. How will your business benefit from this?',
 cap_mg='AI upayogichu website, online shop, app, Instagram automation daily posts set cheyyam. Paksha each post quality check cheyyanam. Ningalude business ithil ninn eppadi benefit cheyyum?')

