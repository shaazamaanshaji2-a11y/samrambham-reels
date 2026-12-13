# aic: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act025', 'creator_business', 'B', 'home', '3 കാര്യങ്ങൾ: AI കണ്ടെന്റ് ഓട്ടോമേഷൻ', [('A', 'wide', 'അരുണേ, 3 കാര്യങ്ങൾ: AI കണ്ടെന്റ് ഓട്ടോമേഷൻ'), ('V', 'V', 'സ്നേഹേ, എന്താണ്\u200c മൂന്നു പ്രധാന ചുവടുകൾ?'), ('A', 'A', '1) ലക്ഷ്യ നിർവചനം, 2) നിയമം സജ്ജമാക്കൽ, 3) അന്തിമ പരിശോധന.'), ('V', 'wide', 'ഈ മൂന്ന്, AI‑നെ നിങ്ങളുടെ സഹായി ആക്കും.')],
 'ലക്ഷ്യം + നിയമം + പരിശോധന\nAI‑ന്\u200dറെ ഫലങ്ങൾ മെച്ചം', topics.CTAS['aic'][0], theme='tip',
 cap_ml='AI കണ്ടെന്റ് ഓട്ടോമേഷൻക്ക് മൂന്ന് ചുവടുകൾ: ലക്ഷ്യ നിർവചനം, നിയമം സജ്ജമാക്കൽ, പരിശോധന. ഇത് നിങ്ങളുടെ പ്രവർത്തനം മെച്ചപ്പെടുത്തുമോ?',
 cap_en='Three steps for AI content automation: define goals, set rules, review. Will this improve your workflow?',
 cap_mg='AI content automationinu three steps: goal define, rules set, review. Ith ningalude workflow improve cheyyumo?')

