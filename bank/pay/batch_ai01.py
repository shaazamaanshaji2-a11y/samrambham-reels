# pay: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd001', 'first_hire', 'B', 'shop', 'ഇപ്പോളേ PF നിർബന്ധമാണോ?', [('A', 'wide', 'സുരേഷേ, ഒരാൾക്കേയുള്ളൂ, PF ചോദിക്കേണ്ട ആവശ്യമില്ലേ?'), ('V', 'V', 'ബിനൂ, ഇപ്പോൾ 20 പേർ വിളക്കാണ് PF നിർബന്ധം.'), ('A', 'A', 'എസ്സീസിക്കി?'), ('V', 'wide', '10 പേർ വിളക്കാണ് എസ്സീസി. വേതനം 21000 വരെയാണെങ്കിൽ.'), ('V', 'V', '10 പേർ താണ്ടുമ്പോൾ മാത്രം അത് ബാധകമാകും.'), ('A', 'wide', '10 പേർ വരുന്നതിനുമുമ്പ് ഫോം പൂരിപ്പിക്കാം.')],
 '10 പേർ വിളക്കാണ്\nഎസ്സീസി ബാധകം', topics.CTAS['pay'][1], theme='faq',
 cap_ml='പിഎഫ് നിർബന്ധം എപ്പോഴാണ്? 2026 നവംബർ മുതൽ നിയമം മാറി. 20 പേർ വിളക്കാണ് പിഎഫ്, 10 പേർ വിളക്കാണ് എസ്സീസി. നിങ്ങളുടെ സ്റ്റാഫ് എത്ര ഇപ്പോൾ?',
 cap_en='When is PF mandatory? Law changed from Nov 2026. PF for 20+ staff, ESIC for 10+. How many staff do you have now?',
 cap_mg='PF nirbandham eppol? Nov 2026 law changed. 20+ staff PF, 10+ ESIC. Ninge staff ethra ippole?')

duo('pyd004', 'twenty_staff', 'B', 'gulfoffice', '20 പേർ വിളക്കുമ്പോൾ പിഎഫ് ലിമിറ്റ്', [('A', 'wide', 'ആസിഫേ, 20 പേർ വിളക്കുമ്പോൾ പിഎഫ് ലിമിറ്റ് എത്ര?'), ('V', 'V', 'ഷഹാനേ, 2026 സെപ്റ്റംബർ മുതൽ 25000 ആണ്.'), ('A', 'A', 'മുമ്പ് 15000 അല്ലേ?'), ('V', 'wide', 'അതെ, ഇപ്പോൾ 25000 വരെ പിഎഫ് ബാധകം.'), ('V', 'V', '20 പേർ വിളക്കുമ്പോൾ നിർബന്ധമാണ്.'), ('A', 'wide', 'പഴയ അക്കം മറന്നുപോകരുത്.')],
 '25000 വരെ\nപിഎഫ് ബാധകം', topics.CTAS['pay'][1], theme='new',
 cap_ml='പിഎഫ് ലിമിറ്റ് മാറിയിട്ടുണ്ട്. 2026 സെപ്റ്റംബർ മുതൽ 25000 ആണ്. 20 എംപ്ലോയീസ് വിളക്കുമ്പോൾ നിർബന്ധം. നിങ്ങൾ അറിഞ്ഞിരുന്നുണ്ടോ?',
 cap_en='PF limit changed. From Sep 2026 it is 25000. Mandatory for 20+ employees. Did you know this?',
 cap_mg='PF limit maariyittundo. Sep 2026 muthal 25000. 20+ employees vilakkum polum nirbandham. Ningal ariyirunthundo?')

duo('pyt007', 'first_hire', 'B', 'home', '3 കാര്യം: ആപോയിന്റ്മെന്റ് ലെറ്റർ', [('A', 'wide', 'അരുണേ, ആപോയിന്റ്മെന്റ് ലെറ്റർ എന്തിന്?'), ('V', 'V', 'സ്നേഹേ, പിഎഫ്, എസ്സീസി രജിസ്ട്രേഷൻ ഇതിനാണ്.'), ('A', 'A', 'എന്തൊക്കെ എഴുതണം?'), ('V', 'wide', 'വേതനം, ചുമതല, തീയതി, ഒപ്പം.'), ('V', 'V', 'ഇല്ലെങ്കിൽ അഡ്മിനിസ്ട്രേറ്റീവ് പ്രശ്നങ്ങൾ ഉണ്ടാകും.'), ('A', 'wide', 'എല്ലാവർക്കും ലെറ്റർ നൽകാം.')],
 'വേതനം\nതീയതി പെട്ടി', topics.CTAS['pay'][1], theme='tip',
 cap_ml='ആപോയിന്റ്മെന്റ് ലെറ്റർ പ്രധാനമാണ്. പിഎഫ്, എസ്സീസി രജിസ്ട്രേഷന് വേണം. നിങ്ങളുടെ സ്റ്റാഫിന് ലെറ്റർ നൽകിയിട്ടുണ്ടോ?',
 cap_en='Appointment letter is key. Needed for PF, ESIC registration. Did you issue letters to your staff?',
 cap_mg='Appointment letter key. Needed for PF, ESIC registration. Ninge staff-il letter nalakkirunthundo?')

