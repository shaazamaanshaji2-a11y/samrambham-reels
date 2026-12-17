# hire: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd027', 'first_employee', 'A', 'office', 'ഇന്റർവ്യൂവിൽ ചോദിക്കേണ്ട ചോദ്യങ്ങൾ\nഎന്തൊക്കെ? ഏത് പോയിന്റ് പ്രധാനമാണ്?', [('A', 'wide', 'രാഹുലേ, എന്റെ കടയ്ക്ക് ആദ്യ സ്റ്റാഫ് വേണം, എന്ത് ചോദിക്കണം?'), ('V', 'V', 'നേഹേ, അനുഭവം, കഴിവുകൾ, സമയക്രമം, പ്രതീക്ഷകൾ എന്നിവ ചോദിക്കുക.'), ('A', 'A', 'അത് മതി എന്നു തോന്നുന്നില്ലേ?'), ('V', 'wide', 'കൂടാതെ ഒരു ചെറിയ ജോലിയ്ക്ക് അവരെ പരീക്ഷിക്കുന്ന ഒരു ടാസ്ക് ചേർക്കുക.'), ('V', 'V', 'റഫറൻസുകളും പശ്ചാത്തല പരിശോധനയും എഴുതിയ സമ്മതത്തോടെ നടത്തണം.'), ('A', 'wide', 'ഇപ്പോള്\u200d എനിക്ക് ഒരു പ്ലാൻ ഉണ്ടായി.')],
 'നിങ്ങളുടെ കട തുടങ്ങുന്ന\nസുഹൃത്തിന് പങ്കിടൂ.', topics.CTAS['hire'][1], theme='crm',
 cap_ml='ഇന്റർവ്യൂവിൽ എന്ത് ചോദിക്കണം? വിജയത്തിനായി ഇവയുണ്ട്. ഇത് സുഹൃത്തിന് പങ്കിടൂ?',
 cap_en='What to ask in interviews? These are key points. Share it with a friend?',
 cap_mg='ഇന്റർവ്യൂവിൽ എന്ത് ചോദിക്കണം? വിജയത്തിനായി ഇവയുണ്ട്. ഇത് സുഹൃത്തിന് പങ്കിടൂ?')
