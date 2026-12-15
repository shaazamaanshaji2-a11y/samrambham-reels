# dpr: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpt007', 'pmegp_dpr', 'A', 'cafe', '3 കാര്യം: DPR തയ്യാറാക്കാൻ', [('A', 'wide', 'റോഷാ, DPR തയ്യാറാക്കാൻ 3 പ്രധാന കാര്യങ്ങൾ'), ('V', 'V', 'ആൽവിനേ, 1. ബിസിനസ്, മാർക്കറ്റ്, ചെലവുകൾ യാഥാർത്ഥ്യമായി രേഖപ്പെടുത്തുക'), ('A', 'A', '2. സ്വന്തം നിക്ഷേപം, വായ്പ അനുപാതം കാണിക്കുക'), ('V', 'wide', '3. DSCR 1.2‑മുകളിൽ ഉറപ്പാക്കുക, ബാങ്ക് ചോദ്യം ഒഴിവാക്കാൻ'), ('V', 'V', 'ഇത് നിങ്ങളുടെ അപേക്ഷയെ ശക്തമാക്കും'), ('A', 'wide', 'ഇപ്പോൾ ഞാൻ ഈ മൂന്ന് കാര്യങ്ങൾ പാലിക്കും')],
 '3 പോയിന്റുകൾ, വിജയകരമായ DPR\nപങ്കിടൂ', topics.CTAS['dpr'][0], theme='tip',
 cap_ml='DPR വിജയകരമാക്കാൻ 3 പ്രധാന പോയിന്റുകൾ. ഇവയാൽ അപേക്ഷ ശക്തമാകും. പങ്കിടൂ!',
 cap_en='Three key points to make your DPR successful. These strengthen your application. Share!',
 cap_mg='DPR successful aakkan 3 points. Itha application strong aakkan. Share cheyyu!')

