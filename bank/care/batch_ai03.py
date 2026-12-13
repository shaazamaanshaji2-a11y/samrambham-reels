# care: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd015', 'old_website', 'B', 'office', 'ഡൊമെയ്ൻ റിന്യൂ മറന്നാൽ ആകാം', [('A', 'wide', 'രാഹുലേ, ആ ഇടവേളയിൽ ഡൊമെയ്ൻ മറ്റുള്ളവർ എടുക്കാം.'), ('V', 'V', 'നേഹേ, എന്റെ പേരിലൊക്കെ ഉണ്ടല്ലോ, ബാക്കി പെട്ടി.'), ('A', 'A', 'ഡോമെയ്ൻ ഓണർഷിപ്പ് ഹെഡ് ലൈൻസ് ഉറപ്പാക്കുക.'), ('V', 'wide', 'ആട്മ് ഐഡി മാത്രമല്ല, ലോഗിൻ ക്രെഡിഷ്യൽസ് സേവ് ചെയ്യുക.')],
 'ഡൊമെയ്ൻ ഓണർഷിപ്പ്\nനമ്മുടെ പേരിൽ', topics.CTAS['care'][0], theme='crm',
 cap_ml='ഡൊമെയ്ൻ റിന്യൂ മറന്നാൽ അത് മറ്റൊരാൾ എടുക്കും. ആക്സസ് വിവരങ്ങൾ ഓർഗനൈസ് ചെയ്യുക. നിങ്ങളുടെ ഡൊമെയ്ൻ ട്രാക്കിംഗ് ആരംഭിച്ചിട്ടുണ്ടോ?',
 cap_en='If you forget domain renewal, others can take it. Organize your access details. Do you track your domain?',
 cap_mg='Domen renew marnathu aayil othera enthu konnum. Access details organise cheyyu. Ninge domen tracking arambichithunna?')
