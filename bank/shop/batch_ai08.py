# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd040', 'boutique', 'A', 'shop', 'ഡെലിവറി എങ്ങനെ മാനേജ് ചെയ്യും ഇപ്പോൾ?', [('A', 'wide', 'സുരേഷേ, ഡെലിവറി എങ്ങനെ മാനേജ് ചെയ്യും എന്ന് പലരും ചോദിക്കാറുണ്ട്'), ('V', 'V', 'ബിനൂ, കൊറിയർ പാർട്ടണറെ കണ്ടെത്തുക എന്നതാണ് പ്രധാന വഴി'), ('A', 'A', 'ഷിപ്പിംഗ് നിരക്കും സർവീസും നോക്കി തിരഞ്ഞെടുക്കുക'), ('V', 'wide', 'കൃത്യസമയത്ത് പാക്കറ്റ് എത്തിക്കാൻ ശ്രദ്ധിക്കണം')],
 'ഡെലിവറി സുഗമമാക്കാൻ\nശരിയായ കൊറിയർ വേണം', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഓൺലൈൻ ഷോപ്പിലെ ഡെലിവറി എങ്ങനെ ശരിയാക്കാം എന്ന് നോക്കാം. കൊറിയർ സർവീസ് തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to manage delivery for your online shop easily. Check courier options and shipping terms. Send this to a friend who needs it.',
 cap_mg='Online shop delivery engane manage cheyyam ennu nokam. Courier partnerine select cheyyumbo shradhikkenda karyangal. Ithu kootukarkku send cheyyoo.')

duo('spd043', 'nri_seller', 'B', 'gulfoffice', 'ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ എന്തൊക്കെ വേണം?', [('A', 'wide', 'ആസിഫേ, പുതിയതായി ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ എന്തൊക്കെ വേണം'), ('V', 'V', 'ഷഹാനേ, നല്ല ഉൽപ്പന്ന ഫോട്ടോകളും വിലവിവരങ്ങളും വേണം'), ('A', 'A', 'സ്റ്റോക്ക് വിവരങ്ങൾ കൃത്യമായി സൂക്ഷിക്കണം'), ('V', 'wide', 'റിട്ടേൺ പോളിസിയും നോട്ടിഫിക്കേഷനും വേണം')],
 'അടിസ്ഥാന കാര്യങ്ങൾ അറിഞ്ഞു\nബിസിനസ് ഓൺലൈനിലേക്ക് മാറ്റൂ', topics.CTAS['shop'][0], theme='new',
 cap_ml='ആദ്യം ഓൺലൈൻ ഷോപ്പ് തുടങ്ങുമ്പോൾ ആവശ്യമായ അടിസ്ഥാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Essential things you need before starting a new online shop for your business. Send this to a friend who needs it.',
 cap_mg='Online shop thudangum munpu avasyamaya adisthana karyangal enthennu nokam. Ithu kootukarkku send cheyyoo.')
