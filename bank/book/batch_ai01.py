# book: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkt007', 'consultant', 'A', 'office', '3 കാര്യം: ബുക്കിംഗ് സിസ്റ്റം', [('A', 'wide', 'രാഹുലേ, ബുക്കിംഗ് സിസ്റ്റം ആരംഭിക്കാൻ എന്താണ് വേണ്ടത്?'), ('V', 'V', 'നേഹേ, സ്റ്റാഫ് സമയം, സ്ലോട്ട് ദൈർഘ്യം, റദ്ദാക്കൽ നയം തീരുമാനിക്കൂ.'), ('A', 'A', 'ഈ മൂന്ന് കാര്യങ്ങൾ മുൻകൂട്ടി പ്ലാൻ ചെയ്താൽ സജ്ജീകരണം എളുപ്പം.'), ('V', 'wide', 'ഒരു ലിസ്റ്റ്\u200c മാത്രം, എല്ലാം നിയന്ത്രിക്കാൻ കഴിയും.')],
 'പ്ലാൻ ചെയ്യുക\nസ്മൂത്ത് ബുക്കിംഗ്', topics.CTAS['book'][0], theme='tip',
 cap_ml='website, online shop, app, Instagram automation, Kerala എന്നിവയെക്കുറിച്ച് ചിന്തിക്കൂ. ബുക്കിംഗ് സിസ്റ്റം തുടങ്ങാൻ മൂന്ന് പ്രധാന കാര്യങ്ങൾ എന്തെന്ന് അറിയൂ. നിങ്ങൾക്ക് ഇതു ഉപകാരപ്രദമെന്ന് തോന്നുന്നുണ്ടോ?',
 cap_en='Think about website, online shop, app, Instagram automation, Kerala. Learn the three key things to start a booking system. Do you find this helpful?',
 cap_mg='website, online shop, app, Instagram automation, Kerala think cheyyu. Booking system start cheyyan 3 main points ariyuka. Ith useful ano?')

