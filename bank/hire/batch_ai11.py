# hire: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrt030', 'first_employee', 'A', 'cafe', '3 കാര്യം: ആദ്യത്തെ സ്റ്റാഫിനെ\nഎടുക്കുമ്പോൾ ചെയ്യേണ്ടത്!', [('A', 'wide', 'റോഷാ, ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം ചെയ്യേണ്ട ജോലിയും സമയവും കൃത്യമായി എഴുതി തയ്യാറാക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'എല്ലാ ഉദ്യോഗാർത്ഥികളോടും ഒരേ രീതിയിലുള്ള ചോദ്യങ്ങൾ ചോദിക്കുക.'), ('V', 'V', 'മൂന്നാമതായി, ശമ്പളവും നിയമാനുസൃത ആനുകൂല്യങ്ങളും വ്യക്തമാക്കുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങളും ഞാൻ ആദ്യം തന്നെ കുറിച്ചു വെക്കാം.')],
 'കൃത്യമായ ആസൂത്രണം\nനല്ല ടീമിനെ നൽകും', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ ജോലി സ്വഭാവം, കൃത്യമായ ചോദ്യങ്ങൾ, വേതന വ്യവസ്ഥകൾ എന്നിവ ഉറപ്പാക്കുക. നിയമങ്ങൾ പാലിച്ചു മാത്രം നിയമനം നടത്തുക. ആദ്യമായി സ്റ്റാഫിനെ എടുക്കാൻ പോകുന്ന ബിസിനസ്സ് ഉടമയാണോ നിങ്ങൾ?',
 cap_en='When hiring your first employee in Kerala, define tasks clearly and maintain uniform interview questions. Are you planning your first hire soon?',
 cap_mg='Aadyathe staffine edukkumbol joli swabhaavavum interview chodhyingalum vyakthamakkuka. Ningal aadyamaayi staffine edukkaan pokunno?')

