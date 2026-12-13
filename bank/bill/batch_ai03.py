# bill: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld014', 'shop_owner', 'A', 'shop', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ഫീസ് എന്തിനാണ്?', [('A', 'wide', 'സുരേഷേ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ഫീസ് എന്തിനാണ് എന്ന് ചോദിക്കുന്നവർ കൂടിയിട്ടുണ്ട്.'), ('V', 'V', 'ബിനൂ, അത് എങ്ങനെ നിശ്ചയിച്ചു? എങ്ങനെ ചോദിക്കണം?'), ('A', 'A', 'ലിംഗ്ക് വെന്ന് കോമീഷൻ നിശ്ചയിക്കുന്നത് പേയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്കാണ്.'), ('V', 'wide', 'ഫീസ് ഘടന ചോദിക്കുമ്പോൾ കൃത്യമായ എന്റ്രി അറിയണം.')],
 'ഫീസ് ചോദിക്കുമ്പോൾ\nകൃത്യമായ എന്റ്രി അറിയണം', topics.CTAS['bill'][0], theme='faq',
 cap_ml='ബില്ലിംഗ് സിസ്റ്റം സെറ്റപ്പ് ചെയ്യുമ്പോൾ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ഫീസ് പ്രധാനം. ഫീസ് ഘടന എങ്ങനെ നിശ്ചയിച്ചു എന്ന് കൃത്യമായി അറിയണം. നിങ്ങളുടെ ബിസിനസിലേക്ക് ഏത് ഫീസ് ഘടന ചേരും?',
 cap_en='When setting up billing, payment gateway fees matter. Understand how the fee structure is decided. Which fee structure suits your business?',
 cap_mg='Billing setup-il payment gateway fee pradhana. Fee structure engane nischayichu ennu krithiyaariyu. Ningu-bi business-ilayak eka fee structure cherum?')

duo('bld015', 'freelancer', 'B', 'home', 'GST ഇൻവോയ്സ് ഓൺലൈൻ എങ്ങനെ?', [('A', 'wide', 'അരുണേ, GST ഇൻവോയ്സ് ഓൺലൈൻ എങ്ങനെ? എന്നത് സ്വയം ചെയ്യാനാകില്ല.'), ('V', 'V', 'സ്നേഹേ, എന്തൊക്കെ കൂടെ ചേർക്കണം? എങ്ങനെ ചെയ്യണം?'), ('A', 'A', 'GST ഡീറ്റെയ്ൽസ് ഉള്ള ഓൺലൈൻ ഇൻവോയ്സ് സിസ്റ്റം വേണം.'), ('V', 'wide', 'ഇൻവോയ്സ് ഫോർമാറ്റ് കൃത്യമാണെന്ന് ഉറപ്പു വരുത്തണം.')],
 'GST ഡീറ്റെയിൽസ്\nഇൻവോയ്സിൽ ഉണ്ടായിരിക്കണം', topics.CTAS['bill'][0], theme='new',
 cap_ml='GST ഇൻവോയ്സ് ഓൺലൈൻ ചെയ്യുമ്പോൾ ഡീറ്റെയ്ൽസ് കൃത്യമായിരിക്കണം. ഓൺലൈൻ സിസ്റ്റം ഉപയോഗിക്കുന്നത് എളുപ്പമാണ്. നിങ്ങളുടെ ഇൻവോയ്സിൽ GST ഡീറ്റെയ്ൽസ് ഉണ്ടോ?',
 cap_en='When making GST invoices online, details must be accurate. Using an online system is easier. Do your invoices have GST details?',
 cap_mg='GST invoice online cheyyumbol details krithiyairikkunna. Online system upayogikkuthu eluppama. Ningu-invoice-il GST details undo?')
