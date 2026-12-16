# pay: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyt007', 'salary_split', 'B', 'teashop', '3 കാര്യം: ശമ്പളം വിഭജിക്കുമ്പോൾ\nശ്രദ്ധിക്കുക', [('A', 'wide', 'വിഷ്ണൂ, ശമ്പളം പല അലവൻസുകളായി വിഭജിച്ചാൽ പിഎഫ് വിഹിതം കുറയ്ക്കാൻ പറ്റുമോ?'), ('V', 'V', 'അനൂ, ഇല്ല, പുതിയ ലേബർ കോഡ് അനുസരിച്ച് അലവൻസുകൾ 50 ശതമാനത്തിൽ കൂടരുത്.'), ('A', 'A', 'കൂടിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'wide', '50 ശതമാനത്തിൽ കൂടുതൽ വരുന്ന അലവൻസ് തുക അടിസ്ഥാന ശമ്പളമായി കൂട്ടി കണക്കാക്കും.'), ('V', 'V', 'ജീവനക്കാർക്ക് കൃത്യമായ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകാനും ശ്രദ്ധിക്കണം.'), ('A', 'wide', 'എന്നാൽ ശമ്പള ഘടന ഉടൻ തന്നെ പരിശോധിച്ച് മാറ്റാം.')],
 'ശരിയായ ശമ്പള ഘടനയിലൂടെ\nനിയമപരമായ പ്രശ്നങ്ങൾ ഒഴിവാക്കൂ', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ബിസിനസ് സ്ഥാപനങ്ങളിൽ ശമ്പളം വിഭജിക്കുമ്പോൾ അലവൻസുകൾ 50 ശതമാനത്തിൽ കൂടാൻ പാടില്ല. പുതിയ ലേബർ കോഡ് അനുസരിച്ച് നിയമങ്ങൾ പാലിക്കുക. നിങ്ങളുടെ സ്ഥാപനത്തിലെ ശമ്പള ഘടന കൃത്യമാണോ?',
 cap_en="As per the Labour Codes, allowances cannot exceed 50 percent of total pay. Review your payroll structure to stay compliant. Is your company's salary structure up to date?",
 cap_mg='Salary structure maatuvaan agrahikkunno? Allowances 50 percentil kooduthal aayaal PF calculation maarum. Ningalude doubt enthanu?')

