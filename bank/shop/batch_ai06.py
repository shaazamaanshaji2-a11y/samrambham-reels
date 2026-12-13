# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd031', 'handmade_seller', 'B', 'teashop', 'Delivery engane manage cheyyum?', [('A', 'wide', 'വിഷ്ണൂ, ഓർഡർ വന്നാൽ ഡെലിവറി എങ്ങനെ ചെയ്യും?'), ('V', 'V', 'അനൂ, ഷിപ്പിങ് പങ്കാളികളെ കണ്ടെത്തേണ്ടതുണ്ട്.'), ('A', 'A', 'കൃത്യ സമയത്ത് സാധനം എത്തിക്കണം.'), ('V', 'wide', 'നല്ല സേവനം കസ്റ്റമേഴ്സിനെ നിലനിർത്തും.')],
 'ഡെലിവറി പ്ലാൻ മുൻകൂട്ടി\nതയ്യാറാക്കി വെക്കുക', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഡെലിവറി എങ്ങനെ മാനേജ് ചെയ്യണം എന്ന് നോക്കാം. ഷിപ്പിങ് പ്ലാൻ വളരെ പ്രധാനമാണ്. ഇത് അറിയേണ്ട സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en="Let's see how to manage delivery. Shipping plan is very important. Send this to the friend who needs to know.",
 cap_mg='Delivery engane manage cheyyanam ennu nokkaam. Shipping plan valare pradhaanam aanu. Ithu ariyunna koottukaariku ayachu kodukkoo.')

duo('spt034', 'home_baker', 'B', 'home', '3 കാര്യം: ഓൺലൈൻ ഷോപ്പ് തുടങ്ങും മുൻപ്', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ ഷോപ്പ് തുടങ്ങും മുൻപ് അറിയാൻ.'), ('V', 'V', 'സ്നേഹേ, ആദ്യം ഉൽപ്പന്നങ്ങളുടെ ലിസ്റ്റ് തയ്യാറാക്കുക.'), ('A', 'A', 'രണ്ടാമത് ഡെലിവറി പ്ലാൻ ഉറപ്പാക്കുക.'), ('V', 'wide', 'മൂന്നാമത് പേയ്മെന്റ് രീതികൾ തീരുമാനിക്കുക.')],
 'ഈ മൂന്ന് കാര്യങ്ങൾ\nശ്രദ്ധയോടെ ചെയ്യുക', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങും മുൻപ് അറിയേണ്ട 3 കാര്യങ്ങൾ. ഇത് നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരിക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 things to know before starting an online shop. Send this to your business girlfriend.',
 cap_mg='Online shop thudangum munpu ariyenda 3 karyangal. Ithu ningalude business koottukaariku ayachu kodukkoo.')

