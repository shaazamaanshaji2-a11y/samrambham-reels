# aic: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act014', 'shop_owner', 'A', 'cafe', '3 കാര്യങ്ങൾ: AI കൺറന്റ്', [('A', 'wide', 'റോഷാ, 3 കാര്യങ്ങൾ: AI കൺറന്റ്'), ('V', 'V', 'ആൽവിനേ, 1. ലക്ഷ്യം നിർവചിക്കുക'), ('A', 'A', '2. നിയമങ്ങൾ എഴുതുക'), ('V', 'wide', '3. മനുഷ്യ പരിശോധന ഉറപ്പാക്കുക')],
 'പടി 1,2,3\nവീഡിയോ പോലെ പോസ്റ്റ്', topics.CTAS['aic'][0], theme='tip',
 cap_ml='AI കൺറന്റ് സജ്ജമാക്കാൻ 3 പ്രധാന കാര്യങ്ങൾ. ഈ ലിസ്റ്റ് നിങ്ങളുടെ ടീമിന് സഹായകരമോ?',
 cap_en='Three key steps to set AI content. Is this list helpful for your team?',
 cap_mg='AI content set cheyyan 3 steps. Ithu teaminu helpful aano?')

