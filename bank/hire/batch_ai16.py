# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd043', 'first_employee', 'B', 'office', 'ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ\nഎന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, റോൾ കൃത്യമായി എഴുതി തയ്യാറാക്കുക എന്നതാണ് ആദ്യം വേണ്ടത്.'), ('A', 'A', 'ജോലിയുടെ സമയം എങ്ങനെയാണ് തീരുമാനിക്കുന്നത്?'), ('V', 'wide', 'പണിയും സമയവും ശമ്പളവും വ്യക്തമായി പറഞ്ഞിരിക്കണം.'), ('V', 'V', 'എല്ലാ ജീവനക്കാർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകിയിരിക്കണം.'), ('A', 'wide', 'ഇത് ഉടൻ തന്നെ നടപ്പിലാക്കാൻ നോക്കാം.')],
 'ആദ്യത്തെ സ്റ്റാഫ്\nനിയമനം ശരിയായി ചെയ്യുക', topics.CTAS['hire'][0], theme='faq',
 cap_ml='ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ കേരളത്തിലെ ബിസിനസ്സുകാർ അറിഞ്ഞിരിക്കേണ്ട നിയമങ്ങൾ.',
 cap_en='Key rules to remember when hiring your first employee in Kerala.',
 cap_mg='Aadhyathe staffine edukkumbol ariyendathu.')
