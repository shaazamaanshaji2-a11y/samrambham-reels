# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd034', 'first_employee', 'B', 'shop', 'ആദ്യമായി സ്റ്റാഫിനെ എടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെ?', [('A', 'wide', 'സുരേഷേ, ആദ്യമായി കടയിലേക്ക് ഒരാളെ ജോലിക്കെടുക്കാൻ നോക്കുന്നു.'), ('V', 'V', 'ബിനൂ, റോൾ കൃത്യമായി എഴുതി വെക്കുക, ജോലി സമയം വ്യക്തമാക്കുക.'), ('A', 'A', 'എല്ലാർക്കും ഒരേ ചോദ്യങ്ങൾ തന്നെയാണോ ചോദിക്കേണ്ടത്?'), ('V', 'wide', 'അതെ, എല്ലാ സ്ഥാനാർത്ഥികൾക്കും ഒരേ ചോദ്യങ്ങൾ ചോദിക്കുക.'), ('V', 'V', 'അവർ മുമ്പ് ചെയ്ത കാര്യങ്ങളെക്കുറിച്ച് മാത്രം ചോദിക്കുക.'), ('A', 'wide', 'ശരി, ഇത് മനസ്സിൽ വെച്ച് ഞാൻ ആളുകളെ നോക്കാം.')],
 'കൃത്യമായ ചോദ്യങ്ങൾ ചോദിക്കുക\nശരിയായ ആളെ കണ്ടെത്തുക', topics.CTAS['hire'][0], theme='crm',
 cap_ml='കേരളത്തിൽ ബിസിനസ്സിലേക്ക് ആദ്യമായി സ്റ്റാഫിനെ എടുക്കുമ്പോൾ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. റോളും ജോലിയും കൃത്യമായി തീരുമാനിക്കുക.',
 cap_en='Important tips for hiring your first employee in Kerala. Define the role clearly and ask the right questions.',
 cap_mg='Kerala businessil aadyamaayi staffine edukkuvool ee karyangal sradhikkuka. Roleum joliyum theerumanikkuka.')

duo('hrt036', 'hiring_mistake', 'B', 'office', '3 കാര്യം: തെറ്റായ ആളെ\nജോലിക്കെടുക്കാതിരിക്കാൻ എന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ്സിലേക്ക് തെറ്റായ ആളെ എടുത്താൽ വലിയ നഷ്ടമല്ലേ?'), ('V', 'V', 'നേഹേ, അതുതടയാൻ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കാം.'), ('A', 'A', 'ആദ്യം എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ജോലിയുമായി ബന്ധപ്പെട്ട ചെറിയൊരു പ്രാക്ടിക്കൽ ടാസ്ക് നൽകുക.'), ('V', 'V', 'പിന്നെ മുൻകാല റെഫറൻസുകൾ കൃത്യമായി പരിശോധിക്കുക.'), ('A', 'wide', 'ഇത് കൃത്യമായി ഇനി മുതൽ നടപ്പിലാക്കാം.')],
 'പ്രാക്ടിക്കൽ ടാസ്ക് നൽകുക\nറെഫറൻസുകൾ പരിശോധിക്കുക', topics.CTAS['hire'][0], theme='tip',
 cap_ml='കേരളത്തിലെ ബിസിനസ്സുകളിൽ തെറ്റായ നിയമനങ്ങൾ ഒഴിവാക്കാൻ 3 കാര്യങ്ങൾ. ഇത് നിങ്ങളുടെ സ്ഥാപനത്തിന് സഹായകരമാകും.',
 cap_en='3 ways to avoid wrong hires in your Kerala business. Practical tasks and reference checks.',
 cap_mg='Keralathile businessukalil thettaya niyamankal ozhivakkan 3 karyangal. Ith frindinu send cheyyuka.')

