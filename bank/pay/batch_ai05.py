# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyt011', 'new_hires_incentive', 'B', 'teashop', '3 കാര്യം: പുതിയ സ്റ്റാഫിനെ\nഎടുക്കുമ്പോൾ ശ്രദ്ധിക്കുക', [('A', 'wide', 'വിഷ്ണൂ, പുതിയ സ്റ്റാഫുകളെ നിയമിക്കുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'അനൂ, ആദ്യം തന്നെ നിയമന ഉത്തരവ് നൽകേണ്ടത് അത്യാവശ്യമാണ്.'), ('A', 'A', 'പിഎഫ് ആനുകൂല്യങ്ങൾ കിട്ടുമോ?'), ('V', 'wide', 'പിഎഫ്ഒ രജിസ്ട്രേഷൻ ഉള്ള സ്ഥാപനങ്ങൾക്ക് പുതിയ നിയമനങ്ങൾക്ക് ഇളവുകൾ ലഭിക്കാം.'), ('V', 'V', 'ആറ് മാസത്തിൽ കൂടുതൽ ജോലിയിൽ തുടരുന്നവർക്കാണ് ഇത് ബാധകം.'), ('A', 'A', 'തുക നേരിട്ട് ലഭിക്കുമോ?'), ('V', 'wide', 'അത് നിബന്ധനകൾക്കും വേജ് സ്ലാബിനും അനുസരിച്ചായിരിക്കും.'), ('A', 'wide', 'ഞാൻ ഈ വിവരങ്ങൾ നോക്കാം.')],
 'പുതിയ നിയമനങ്ങളിൽ\nഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക', topics.CTAS['pay'][1], theme='tip',
 cap_ml='കേരളത്തിൽ പുതിയ സ്റ്റാഫുകളെ ജോലಿಗೆ എടുക്കുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്ററും പിഎഫ് ആനുകൂല്യങ്ങളും എങ്ങനെ ബാധകമാകുന്നു എന്ന് നോക്കൂ.',
 cap_en='Check appointment letters and hiring incentives when onboarding new staff in your Kerala business.',
 cap_mg='Keralathil puthiya staffukale jolikku edukkumbol appointment letterum PF anukoolyangalum engane badhakamakunnu ennu nooks.')

