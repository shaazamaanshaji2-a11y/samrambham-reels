# bill: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('blt013', 'shop_owner', 'B', 'shop', '3 കാര്യങ്ങൾ: ബില്ലിംഗ് ലളിതമാക്കാൻ', [('A', 'wide', 'സുരേഷേ, 3 കാര്യങ്ങൾ: ബില്ലിംഗ് ലളിതമാക്കാൻ'), ('V', 'V', 'ബിനൂ, 1. UPI QR ഉപയോഗിച്ച് തത്സമയ പേയ്\u200cമെന്റ്.'), ('A', 'A', '2. ഓൺലൈൻ ഇൻവോയ്സ്\u200cയിൽ GST വിശദാംശം ചേർക്കുക.'), ('V', 'wide', '3. ഓരോ ഇടപാടും ലോഗിൽ രേഖപ്പെടുത്തുക.')],
 'ലളിതം, വേഗം, കൃത്യത\nബില്ലിംഗ് മികവോടെ', topics.CTAS['bill'][0], theme='tip',
 cap_ml='UPI QR, GST ഇൻവോയ്സ്, ട്രാൻസാക്ഷൻ ലോഗ് – ഈ മൂന്ന് കാര്യങ്ങൾ ബില്ലിംഗ് ലളിതമാക്കും. നിങ്ങൾ ഇവയിൽ ഏതാണ് ആദ്യം ചെയ്യാൻ ആഗ്രഹിക്കുന്നത്?',
 cap_en='UPI QR, GST invoice, transaction log – these three simplify billing. Which will you start with?',
 cap_mg='UPI QR, GST invoice, transaction log – ivide moonnu billing simplify cheyyum. Evide start cheyyan?')
