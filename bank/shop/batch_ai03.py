# shop: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spt020', 'spices_export', 'B', 'classroom', '3 കാര്യം: ഓൺലൈൻ ഷോപ്പ് ആരംഭിക്കാൻ', [('A', 'wide', 'ആദർശേ, 3 കാര്യം: ഓൺലൈൻ ഷോപ്പ് ആരംഭിക്കാൻ'), ('V', 'V', 'നിമ്മീ, 1. ഉൽപ്പന്നം സുതാര്യമായി ഫോട്ടോ ചെയ്യുക.'), ('A', 'A', '2. പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ കൈസി പൂർത്തിയാക്കുക.'), ('V', 'wide', '3. ഡെലിവറി പ്ലാൻ മുൻകൂട്ടി സജ്ജമാക്കുക.')],
 'മൂന്നു ഘട്ടം, വിജയത്തിന്റെ കീ\nഇപ്പൊൾ നടപ്പിലാക്കൂ', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് വിജയിക്കാൻ മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ഇവ ശ്രദ്ധിച്ച് നടപ്പിലാക്കൂ. നിങ്ങൾക്ക് ഇത് പ്രായോജനകരമെന്ന് തോന്നുന്നുവോ?',
 cap_en='Three key points for a successful online shop. Implement them. Does it seem beneficial?',
 cap_mg='Online shop successinu 3 key points. Implement cheyyuka. Useful aano?')

