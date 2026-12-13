# book: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd017', 'salon', 'B', 'shop', 'നോ-ഷോ കുറക്കാൻ റിമൈൻഡർ പോരാണോ?', [('A', 'wide', 'സുരേഷേ, റിമൈൻഡർ അയച്ചിട്ടും വരാത്തവർ കൂടുതൽ.'), ('V', 'V', 'ബിനൂ, എന്താണ് പരാജയം? സമയം മാത്രം.'), ('A', 'A', 'സ്ലോട്ട് നീളത്തിനനുസരിച്ച് റിമൈൻഡർ സമയം മാറ്റണം.'), ('V', 'wide', 'ശരിയായ സമയത്ത് റിമൈൻഡർ കൊടുക്കൂ.')],
 'ശരിയായ സമയം, ശരിയായ ആളിനെ.', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂൺ മലയാളം നോ-ഷോ പ്രശ്നം. \nറിമൈൻഡർ സമയം ശരിയായിരിക്കണം. \nനിങ്ങളുടെ സലൂണിൽ നോ-ഷോ എത്ര ഉണ്ട്?',
 cap_en='Salon no-show problem. \nReminder timing must be right. \nHow many no-shows does your salon have?',
 cap_mg='Salon no-show problem. \nReminder timing must be right. \nHow many no-shows does your salon have?')

duo('bkd019', 'homestay', 'A', 'hotellobby', 'ഹോംസ്റ്റേയിൽ അഡ്വാൻസ് പേമെന്റ് വേണോ?', [('A', 'wide', 'ജെയ്സൺ, ബുക്കിംഗ് റിസർവ് ചെയ്ത് വരാത്തവർ ഉണ്ട്.'), ('V', 'V', 'നീതൂ, അഡ്വാൻസ് എടുക്കണോ? ആലോചിക്കണം.'), ('A', 'A', 'സിൻസലേഷൻ റൂൾ നൽകി അഡ്വാൻസ് എടുക്കാം.'), ('V', 'wide', 'പണം കിട്ടിയാൽ മാത്രം സ്ലോട്ട് ലോക്ക് ചെയ്യൂ.')],
 'പണം കിട്ടിയാൽ മാത്രം ബുക്ക്.', topics.CTAS['book'][0], theme='new',
 cap_ml='ഹോംസ്റ്റേ മലയാളം അഡ്വാൻസ് പേമെന്റ്. \nസിൻസലേഷൻ റൂൾ നൽകി എടുക്കൂ. \nനിങ്ങളുടെ ഹോംസ്റ്റേയിൽ അഡ്വാൻസ് എടുക്കുന്നുണ്ടോ?',
 cap_en='Homestay advance payment. \nSet cancellation rule and take advance. \nDo you take advance in your homestay?',
 cap_mg='Homestay advance payment. \nSet cancellation rule and take advance. \nDo you take advance in your homestay?')
