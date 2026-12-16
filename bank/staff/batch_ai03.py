# staff: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sft003', 'first_hire', 'B', 'office', 'സ്റ്റാഫ് ജോലി വിട്ട് കസ്റ്റമറെ\nകൊണ്ടുപോയാൽ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫ് ജോലി വിട്ട് കസ്റ്റമറെ കൊണ്ടുപോയാൽ?'), ('V', 'V', 'നേഹേ, അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ നോണ-സൊളിസിറ്റേഷൻ, IP ക്ലോസ് ഉൾപ്പെടുത്തണം.'), ('A', 'A', 'അത് എങ്ങനെയാണെന്ന്?'), ('V', 'wide', 'ലേഖനത്തിൽ ക്ലയന്റ് വിവരങ്ങൾ, ലാപ്\u200cടോപ്പ് മടക്കൽ, രഹസ്യം എന്നിവ ചേർക്കുക.'), ('V', 'V', 'ഇതില്ലെങ്കിൽ സ്റ്റാഫ് ക്ലയന്റ് എടുക്കാൻ എളുപ്പം.'), ('A', 'wide', 'ഞാൻ ഉടൻ ലെറ്റർ തയ്യാറാക്കും.')],
 'സുരക്ഷിതം\nനിയമം പാലിക്കുക', topics.CTAS['staff'][0], theme='tip',
 cap_ml='ലൈസൻസ്, GST, FSSAI, ട്രേഡ്\u200cമാർക്ക്, ലോൺ, കേരളം. നോണ-സൊളിസിറ്റേഷൻ ശ്രദ്ധിക്കണം. നിങ്ങളുടെ സ്റ്റാഫിനെ സംരക്ഷിക്കാൻ ഇത് ഉപകാരപ്രദം. ഈ വീഡിയോ സുഹൃത്തിന് അയക്കൂ',
 cap_en='License, GST, FSSAI, trademark, loan, Kerala. Protect staff with non-solicitation. Share with a friend starting a shop. Send to a friend.',
 cap_mg='ലൈസൻസ്, ജിഎസ്എസ്, എഫ്\u200cഎസ്എഐ, ട്രേഡ്\u200cമാർക്ക്, ലോൺ, കേരളം. സ്റ്റാഫ് സംരക്ഷിക്കുക. സുഹൃത്തിന് അയക്കൂ')

