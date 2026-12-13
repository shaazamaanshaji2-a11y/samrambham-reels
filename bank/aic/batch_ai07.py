# aic: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd033', 'agency', 'A', 'office', 'എഐ ഗ്രാഫിക്സ് ഓട്ടോമേറ്റഡ് ആക്കണം', [('A', 'wide', 'രാഹുലേ, എഐ ക്യാപ്ഷൻ മാത്രമല്ല, ഗ്രാഫിക്സും ഉണ്ടാക്കാം.'), ('V', 'V', 'നേഹേ, അത് എങ്ങനെ സിസ്റ്റത്തിൽ ചേർക്കും?'), ('A', 'A', 'ടെംപ്ലേറ്റുകൾ ഉപയോഗിച്ച് ഓട്ടോമേറ്റഡ് ഗ്രാഫിക്സ്.'), ('V', 'wide', 'കണ്ടന്റ് + ഗ്രാഫിക്സ് = പൂർണ്ണമായ സിസ്റ്റം.')],
 'കണ്ടന്റ് + ഗ്രാഫിക്സ്,\nപൂർണ്ണമായ സിസ്റ്റം.', topics.CTAS['aic'][0], theme='new',
 cap_ml='എഐ ഉപയോഗിച്ച് ക്യാപ്ഷനുകൾ മാത്രമല്ല, ലളിതമായ ഗ്രാഫിക്സും സൃഷ്ടിക്കാം. ഇത് സിസ്റ്റത്തിൽ ചേർത്ത് ഓട്ടോമേറ്റഡ് ആക്കാം. നിങ്ങളുടെ കണ്ടന്റ് സ്ട്രാറ്റജിയിൽ ഗ്രാഫിക്സ് എങ്ങനെ ഉപയോഗിക്കുന്നു?',
 cap_en='AI can create simple graphics along with captions. You can integrate this into an automated system. How do you use graphics in your content strategy?',
 cap_mg='AI upayogikkum caption-kal maatramalla, llithamaayam graphics-um srishtikkam. Idha system-il cherthu automated aakkam. Neengude content strategy-il graphics engane upayogikkunnu?')

