# co: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('klt034', 'new_shop', 'A', 'teashop', '3 കാര്യം: ഷോപ്സ് ആക്ട് പുതുക്കുമ്പോൾ\nഅറിയാൻ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: ഷോപ്സ് ആക്ട് പുതുക്കുമ്പോൾ അറിയാൻ?'), ('V', 'V', 'അനൂ, ആദ്യമായി നിശ്ചിത സമയത്തിനകം തന്നെ ഓൺലൈൻ വഴി അപേക്ഷിക്കണം.'), ('A', 'A', 'എപ്പോഴാണ് അപേക്ഷിക്കേണ്ടത്?'), ('V', 'wide', 'സർട്ടിഫിക്കറ്റ് തീരുന്നതിന് മുമ്പ് തന്നെ അപേക്ഷ നൽകുന്നത് നല്ലതാണ്.'), ('V', 'V', 'കൃത്യ സമയത്ത് നൽകിയാൽ നടപടികൾ എളുപ്പമാകും.'), ('A', 'A', 'ഫീസ് വിവരങ്ങൾ എങ്ങനെ അറിയാം?'), ('V', 'wide', 'പോർട്ടലിൽ നൽകിയിരിക്കുന്ന വിവരങ്ങൾ നോക്കി തുക അടയ്ക്കാം.'), ('A', 'wide', 'ഇത് ബിസിനസ് നടത്തുന്ന ആ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.')],
 'ഷോപ്സ് ആക്ട് പുതുക്കൽ\nകൃത്യമായി ചെയ്യുക', topics.CTAS['co'][1], theme='tip',
 cap_ml='ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ പുതുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things to know while renewing Shops Act registration. Send this useful information to your friend.',
 cap_mg='Shops Act registration puthukkumbol arinjirikkenda pradhana karyangal enthanennu nokku. Ee vivaram ningalude koottukaran ayachu kodukku.')

