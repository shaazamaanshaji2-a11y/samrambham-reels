# iec: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('iet024', 'service_export', 'A', 'home', '3 കാര്യം: IEC എടുക്കുമ്പോൾ', [('A', 'wide', 'അരുണേ, IEC കോഡ് എടുക്കാൻ ആഗ്രഹിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, IEC ഒരിക്കൽ എടുത്താൽ കാലാവധി ഇല്ല, പക്ഷേ വാർഷിക അപ്ഡേറ്റ് ആവശ്യമാണ്.'), ('A', 'A', 'എപ്പോഴാണ് അപ്ഡേറ്റ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ഏപ്രിൽ‑ജൂൺ വരെ DGFT പോർട്ടലിൽ ഓൺലൈൻ അപ്ഡേറ്റ് ചെയ്യണം, ഇല്ലെങ്കിൽ ഡീആക്ടീവ്.'), ('V', 'V', 'എക്സ്പോർട്ട് ചെയ്യാൻ IEC ആവശ്യമുണ്ട്; സർവീസ് എക്സ്പോർട്ട്\u200cക്ക് FTP‑ൽ ബിനിഫിറ്റ് ആഗ്രഹിക്കുമ്പോൾ മാത്രം.'), ('A', 'wide', 'ഇപ്പോൾ തന്നെ അപ്ഡേറ്റ് ചെയ്ത്, ബിസിനസ് പ്ലാൻ പൂർത്തിയാക്കാം.')],
 'IEC അപ്ഡേറ്റ് സമയം\nനഷ്ടപ്പെടുത്തരുത്\nഎക്സ്പോർട്ട് വിജയകരമാക്കൂ', topics.CTAS['iec'][0], theme='tip',
 cap_ml='IEC, GST, ലൈസൻസ്, ട്രേഡ് തുടങ്ങിയവയുടെ അപ്ഡേറ്റ് സമയം അറിയാമോ? കേരളത്തിലെ സേവന എക്\u200cസ്\u200cപോർട്ടർമാർക്ക് ഇത് പ്രധാനമാണ്. ഈ ടിപ്പ് നിങ്ങളുടെ ബിസിനസിന് സഹായകരമോ?',
 cap_en="Do you know the IEC update timeline with GST and licences? It's vital for service exporters in Kerala. Is this tip useful for your business?",
 cap_mg='IEC, GST, licence, trade update time ariyamo? Kerala service exporters-ine important aanu. Ee tip ningalude business-ine upakarikkumo?')

