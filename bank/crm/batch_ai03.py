# crm: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd018', 'real_estate', 'B', 'hotellobby', 'ടീം അംഗങ്ങൾ ലീഡ്സ് പങ്കിട്ടാലോ?', [('A', 'wide', 'ജെയ്സൺ, എല്ലാവരും ഒരേ ലീഡിന് ഫോൺ ചെയ്തു.'), ('V', 'V', 'നീതൂ, അതെങ്കിൽ കസ്റ്റമർ ഇറങ്ങി പോകും.'), ('A', 'A', 'CRM-ൽ ലൈൻ അസ്ൈൻ മെന്റ് ഉണ്ട്.'), ('V', 'wide', 'ആരാണ് ഞാൻ വിളിക്കേണ്ടതെന്ന് ക്ലിയർ ആകും.')],
 'ലീഡ് കോൺഫ്യൂഷൻ മതിയാകണോ?\nCRM ഉപയോഗിക്കൂ.', topics.CTAS['crm'][0], theme='faq',
 cap_ml='ടീം അംഗങ്ങൾ ഒരേ കസ്റ്റമർ വിളിക്കുന്നത് സമയം വൈനം.\nCRM-ൽ ലൈൻ അസ്ൈൻ മെന്റ് സിസ്റ്റം ഉണ്ട്.\nആരാണ് ഞാൻ വിളിക്കേണ്ടതെന്ന് ക്ലിയർ ആകും.\nനിങ്ങളുടെ ടീം ഇങ്ങനെ ചെയ്യുന്നുണ്ടോ?',
 cap_en='Team members calling the same customer wastes time.\nA CRM has lead assignment systems.\nIt becomes clear who should call.\nDoes your team do this?',
 cap_mg='Team members oru customer viliikkuthu samayam vainam.\nCRM-il lead assignment system undo.\nAran nan vilikkendathe clear aakum.\nNingesu team ingane cheyyundo?')
