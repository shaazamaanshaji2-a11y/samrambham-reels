# price: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd020', 'price_raise', 'B', 'office', 'നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ?\nഅപ്പൂപ്പന്റെ കട ഇപ്പോഴെ', [('A', 'wide', 'രാഹുലേ, നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ? അപ്പൂപ്പന്റെ കട ഇപ്പോഴെ'), ('V', 'V', 'നേഹേ, വിലയിൽ GST ഉൾപ്പെടുന്നുവോ എന്ന് ഉറപ്പാക്കുക, അല്ലെങ്കിൽ MRP-ൽ മറയില്ല.'), ('A', 'A', 'GST അടങ്ങിയില്ലെങ്കിൽ, എത്ര നഷ്ടം സംഭവിക്കാം?'), ('V', 'wide', 'GST 18% ചേർക്കാതെ വില നിശ്ചയിച്ചാൽ, ഓരോ വിൽപ്പനയിലും 18% കുറവാകും.'), ('V', 'V', 'MRP-ൽ എല്ലാ നികുതിയും ഉൾപ്പെടുത്തിയിരിക്കണം, അതിനുമുകളിലേക്ക് വിറ്റാൽ നിയമം തകർക്കും.'), ('A', 'wide', 'ഇപ്പോൾ MRP-ൽ GST ചേർത്ത് വില ക്രമീകരിക്കും.')],
 'GST ഉൾപ്പെടുത്തി വില\nനിശ്ചയിക്കുക.\nനിയമം പാലിക്കൂ.', topics.CTAS['price'][0], theme='faq',
 cap_ml='വില നിശ്ചയിക്കുമ്പോൾ GST, licence, trademark എന്നിവ കൂടി നോക്കണം. നിയമം പാലിച്ച് MRP-ൽ നികുതി ഉൾപ്പെടുത്തൂ. ഇത് അറിയാൻ ആഗ്രഹിക്കുന്നവരുണ്ടോ?',
 cap_en='When setting prices, include GST, licence, trademark. Keep MRP tax-included. Do you know this?',
 cap_mg='Price set cheyyumbo GST, licence, trademark kandupidikkanam. MRP-il tax include cheyyuka. Innathe info ariyamo?')

