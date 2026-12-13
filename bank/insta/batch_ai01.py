# insta: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd003', 'coach', 'B', 'classroom', 'ഓരോ ദിവസവും റീൽ ഇടാൻ സമയം ഇല്ല.', [('A', 'wide', 'ആദർശേ, ഓരോ ദിവസവും റീൽ പോസ്റ്റ് ചെയ്യാൻ സമയം കണ്ടെത്താൻ കഴിയില്ല.'), ('V', 'V', 'നിമ്മീ, എത് ചെയ്യണം? കണ്ടബിനസ് കുറയുന്നത്.'), ('A', 'A', 'ഓട്ടോമേറ്റഡ് ഷെഡ്യൂളിംഗ് ഉപയോഗിച്ച് മുൻകൂട്ടി റീൽ ക്രമീകരിക്കാം.'), ('V', 'wide', 'സമയം ലക്ഷ്യം, റീൽ സ്വയമേവ പോകുന്നു.')],
 'സമയം\nലക്ഷ്യമാക്കി.', topics.CTAS['insta'][0], theme='new',
 cap_ml='കോച്ച്മാർക്കുള്ള ടിപ്പ്. ഓരോ ദിവസവും റീൽ ഇടാൻ സമയം ഇല്ലെങ്കിൽ എന്ത് ചെയ്യണം? ഓട്ടോമേറ്റഡ് ഷെഡ്യൂളിംഗ്. നിങ്ങളുടെ കണ്ടബിനസിലും ഇത് ഉണ്ട്േ?',
 cap_en='Tip for coaches. No time for daily reels? Use automated scheduling. Do you have this in your content too?',
 cap_mg='Tip for coaches. No time for daily reels? Use automated scheduling. Do you have this in your content too?')

duo('igt007', 'coach', 'B', 'home', '3 കാര്യം: ഓട്ടോമേഷൻ മുന്നിൽ.', [('A', 'wide', 'അരുണേ, ഓട്ടോമേഷൻ തുടങ്ങുന്നതിന് മുൻപ് 3 കാര്യം മനസ്സിലാക്കണം.'), ('V', 'V', 'സ്നേഹേ, ഏതൊക്കെ കാര്യം?'), ('A', 'A', 'ഓഫിഷ്യൽ ഏപിഐ, 24 മണിക്കൂർ വീണ്ടോ, കസ്റ്റമർ ഡാറ്റ.'), ('V', 'wide', 'ഇത് മനസ്സിലാക്കിയാൽ മാത്രം തുടങ്ങൂ.')],
 '3 കാര്യം\nമനസ്സിലാക്കൂ.', topics.CTAS['insta'][0], theme='tip',
 cap_ml='കോച്ച്മാർക്കുള്ള ടിപ്പ്. ഓട്ടോമേഷൻ തുടങ്ങുന്നതിന് മുൻപ് 3 കാര്യം മനസ്സിലാക്കണം. ഓഫിഷ്യൽ ഏപിഐ, 24 മണിക്കൂർ വീണ്ടോ, കസ്റ്റമർ ഡാറ്റ. നിങ്ങൾ ഇത് മനസ്സിലാക്കി ഓട്ടോമേഷൻ തുടങ്ങിേ?',
 cap_en='Tip for coaches. Know 3 things before starting automation. Official API, 24-hour window, customer data. Did you understand this before starting automation?',
 cap_mg='Tip for coaches. Know 3 things before starting automation. Official API, 24-hour window, customer data. Did you understand this before starting automation?')

