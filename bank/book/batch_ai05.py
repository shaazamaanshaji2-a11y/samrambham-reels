# book: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd022', 'tuition', 'A', 'classroom', 'ട്യൂഷനിൽ സ്ലോട്ട് ബുക്കിംഗ് എങ്ങനെ?', [('A', 'wide', 'ആദർശേ, പിതാക്കൾ കോൾ ചെയ്ത് സമയം ചോദിക്കും.'), ('V', 'V', 'നിമ്മീ, കുട്ടികൾ കാത്തിരിക്കണം?'), ('A', 'A', 'സ്ലോട്ട് നീളം തീരുമാനിക്കണം.'), ('V', 'wide', 'ഓൺലൈൻ ബുക്ക് ചെയ്യാം.')],
 'ലോഡ് കൃത്യം,\nകാലം ലാഭം.', topics.CTAS['book'][0], theme='new',
 cap_ml='ട്യൂഷൻ കേന്ദ്രങ്ങളിൽ സ്ലോട്ട് ബുക്കിംഗ് ഓൺലൈനായി എടുക്കാം. സ്ലോട്ട് നീളം നിങ്ങൾ തീരുമാനിക്കണം. ഇത് നിങ്ങളുടെ ട്യൂഷനിൽ പ്രയോജനപ്പെടുത്താം. നിങ്ങളുടെ ട്യൂഷനിൽ ഫോൺ കോൾസ് കൂടുതലാണോ?',
 cap_en='Take slot bookings online for tuitions. You decide the slot length. You can benefit from this at your tuition. Are phone calls high at your tuition?',
 cap_mg='Tuition-kendranjil slot booking online-ayi edukkam. Slot nilang ninge theerumanikkayam. Ithu ninge tuition-il prayojanapetthattam. Ninge tuition-il phone calls kuduthalaano?')

duo('bkt026', 'salon', 'A', 'teashop', '3 കാര്യം: സലൂൺ ബുക്കിംഗിൽ ശ്രദ്ധിക്കണം', [('A', 'wide', 'വിഷ്ണൂ, സ്ലോട്ട് നീളം, സ്റ്റാഫ്, നിയമം.'), ('V', 'V', 'അനൂ, എന്താണ് പ്രധാനം?'), ('A', 'A', 'ലിങ്കായ്ക്കൽ വഴക്കം ഒഴിവാക്കണം.'), ('V', 'wide', 'ബുക്കിംഗ് ഓട്ടോമാറ്റിക് ആകും.')],
 'ലിങ്കായ്ക്കൽ വഴക്കം,\nബുക്കിംഗ് ഓട്ടോമാറ്റിക്.', topics.CTAS['book'][0], theme='tip',
 cap_ml='സലൂൺ ബുക്കിംഗിൽ സ്ലോട്ട് നീളം, സ്റ്റാഫ് കലണ്ടർ, നിയമങ്ങൾ എന്നിവ ശ്രദ്ധിക്കണം. ലിങ്കായ്ക്കൽ വഴക്കം ഒഴിവാക്കുന്നതിന് ഇത് സഹായിക്കുന്നു. നിങ്ങളുടെ സലൂണിൽ ഇത് പ്രയോജനപ്പെടുത്താം. നിങ്ങളുടെ സലൂണിൽ ബുക്കിംഗ് കോൺഫ്യൂഷനാണോ?',
 cap_en='In salon booking, pay attention to slot length, staff calendar, and rules. This helps avoid linking confusion. You can benefit from this at your salon. Is booking confusing at your salon?',
 cap_mg='Salon booking-il slot nilang, staff calendar, niyamangalu ennuvar shradhikkayam. Lingaykkal vazhakam ozivakkunathinu ithu sahayikkunnu. Ninge salon-il ithu prayojanapetthattam. Ninge salon-il booking confusionaano?')

