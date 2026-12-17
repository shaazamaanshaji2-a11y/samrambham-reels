# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act015', 'small_trader_acc', 'B', 'teashop', '3 കാര്യം: അക്കൗണ്ടന്റ് ഇല്ലാതെ കണക്ക്\nഎങ്ങനെ സൂക്ഷിക്കാം?', [('A', 'wide', 'വിഷ്ണൂ, അക്കൗണ്ടന്റ് ഇല്ലാതെ ചെറിയ കടയിലെ കണക്കുകൾ എങ്ങനെ സൂക്ഷിക്കാം?'), ('V', 'V', 'അനൂ, മൂന്ന് പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ കൃത്യമായി കണക്ക് വെക്കാം.'), ('A', 'A', 'ആദ്യം എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'വരുവാനും ചെലവിനുമുള്ള ബില്ലുകൾ എന്നും കൃത്യമായി സൂക്ഷിക്കുക.'), ('V', 'V', 'ജിഎസ്ടി നിയമങ്ങൾ മാറുന്നത് അനുസരിച്ച് റിട്ടേണുകൾ നൽകാൻ മറക്കരുത്.'), ('A', 'wide', 'ഇത് ഇനിമുതൽ കൃത്യമായി പാലിക്കാം.')],
 'കടയിലെ കണക്കുകൾ\nഎന്നും കൃത്യമായി സൂക്ഷിക്കുക.', topics.CTAS['acc'][1], theme='tip',
 cap_ml='അക്കൗണ്ടന്റ് ഇല്ലാതെ തന്നെ ബിസിനസ് കണക്കുകൾ എങ്ങനെ സൂക്ഷിക്കാം എന്ന് നോക്കാം. ഈ വിവരം ഒരു ബിസിനസ് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to manage business accounts without an accountant in Kerala. Send this to your business partner.',
 cap_mg='Accounts illathe business kanakkukal engane sookshikkam. Ithu oru business friendnu send cheyyoo.')

