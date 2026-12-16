# staff: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd002', 'staff_left', 'A', 'office', 'ജോലി വിട്ടാൽ മത്സരിക്കരുത് എന്ന ക്ലോസ്\nനടക്കുമോ?', [('A', 'wide', 'രാഹുലേ, ജോലി വിട്ടാൽ മത്സരിക്കരുത് എന്ന ക്ലോസ് നടക്കുമോ?'), ('V', 'V', 'നേഹേ, നിയമം പറയുന്നു, നോൺ‑സോളിസിറ്റേഷൻ ക്ലോസ് സാധാരണയായി ശൂന്യമാണ്.'), ('A', 'A', 'അത് അർത്ഥം ജീവനക്കാരൻ കസ്റ്റമറിനെ കൊണ്ടുപോകാമോ?'), ('V', 'wide', 'നോൺ‑സോളിസിറ്റേഷൻ ഒഴിവാക്കാൻ, കോൺഫിഡൻഷ്യാലിറ്റി, IP അസൈൻമെന്റ്, ക്ലയന്റ് നിയന്ത്രണം ചേർക്കണം.'), ('V', 'V', 'ഇല്ലാതെ, ജീവനക്കാരൻ ക്ലയന്റിനെ പിടിക്കുമ്പോൾ കമ്പനി നഷ്ടം നേരിടും.'), ('A', 'wide', 'അടുത്ത് ഒരു നല്ല സ്റ്റാഫ് അഗ്രിമെന്റ് തയ്യാറാക്കും.')],
 'കരാർ ശരിയായി തീർക്കുക\nതർക്കം ഒഴിവാക്കാം', topics.CTAS['staff'][0], theme='faq',
 cap_ml='നോൺ‑സോളിസിറ്റേഷൻ ക്ലോസുകൾ ശരിയായി എഴുതുന്നത് പ്രധാനമാണ്. ക്ലയന്റിനെ നഷ്ടപ്പെടുത്താതിരിക്കാൻ. ഈ വിഷയം നിങ്ങൾക്കു സഹായകരമെന്ന് തോന്നിയോ?',
 cap_en='Properly drafting non‑solicitation clauses is essential. Prevent losing clients. Do you find this useful?',
 cap_mg='Non‑solicitation clauses thirikkunnu. Clients ellam safe. Nammude help kittunnu?')
