# crm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crt035', 'service_business', 'B', 'cafe', '3 കാര്യം: പുതിയ സിആർഎം നോക്കുമ്പോൾ', [('A', 'wide', 'റോഷാ, ആദ്യം നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾ എന്തെന്ന് നോക്കൂ.'), ('V', 'V', 'ആൽവിനേ, പിന്നെ സ്റ്റാഫുകൾക്ക് ഇത് ഉപയോഗിക്കാൻ എളുപ്പമാണോ?'), ('A', 'A', 'ഫീച്ചറുകളും കോസ്റ്റും നിങ്ങളുടെ പ്രൊജക്റ്റിനെ ആശ്രയിച്ചിരിക്കും.'), ('V', 'wide', 'ആവശ്യമുള്ള ഫീച്ചറുകൾ മാത്രം തിരഞ്ഞെടുക്കുക.')],
 'ശരിയായ സിആർഎം കണ്ടെത്താൻ\nഈ കാര്യങ്ങൾ നോക്കൂ.', topics.CTAS['crm'][0], theme='tip',
 cap_ml='ഒരു സിആർഎം തിരഞ്ഞെടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങളുടെ സംശയങ്ങൾ താഴെ പറയൂ.',
 cap_en='What factors should you consider when choosing a CRM? Share your thoughts below.',
 cap_mg='Oru CRM theredukkumbol ശ്രദ്ധikkenda karyangal enthennanu? Ningalude samshyangal thazhe parayu.')
