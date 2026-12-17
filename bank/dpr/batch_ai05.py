# dpr: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd010', 'pmegp_dpr', 'B', 'home', 'പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോര്ട്ടിൽ\nഎന്ത് വേണം?', [('A', 'wide', 'അരുണേ, പിഎംഇജിപിക്ക് പ്രോജക്ട് റിപ്പോര്ട്ടിൽ എന്ത് വേണം?'), ('V', 'V', 'സ്നേഹേ, പ്രോജക്ട് ചെലവ്, സ്വയംനിക്ഷേപം, കടം, വിറ്റുവരവ്, ചെലവ്, ലാഭം, DSCR, CA സർട്ടിഫൈഡ് CMA ഡാറ്റ.'), ('A', 'A', 'CA സർട്ടിഫൈഡ് CMA എന്താണ്?'), ('V', 'wide', 'CMA യിൽ മാസാന്ത വരുമാനവും ചെലവുകളും ഉൾപ്പെടും, CA സർട്ടിഫിക്കേഷൻ ബാങ്കിന് വിശ്വാസം നൽകും.'), ('V', 'V', 'PMEGP-ൽ 10% സ്വയംനിക്ഷേപം ആവശ്യമാണ്.'), ('A', 'wide', 'CA-യോട് CMA തയ്യാറാക്കാൻ പറയാം.')],
 'CMA സർട്ടിഫിക്കേഷൻ, PMEGP-ൽ\nനിർബന്ധമാണ്', topics.CTAS['dpr'][0], theme='faq',
 cap_ml='പിഎംഇജിപി പ്രോജക്ട് റിപ്പോര്ട്ട് എങ്ങനെ തയ്യാറാക്കണം? CA-യോട് CMA തയ്യാറാക്കൽ, സ്വയംനിക്ഷേപം 10% ഉൾപ്പെടുത്തൽ എന്നിവ ശ്രദ്ധിക്കണം. നിങ്ങളുടെ ബിസിനസിന് എന്ത് ആവശ്യമുണ്ട്?',
 cap_en='How to prepare a PMEGP project report? Get CA-certified CMA, include 10% equity. What does your business need?',
 cap_mg='PMEGP project report prepare cheyyan CA CMA, 10% equity include cheyyan. Ninte business vendi enth needed?')

