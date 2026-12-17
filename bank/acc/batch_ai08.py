# acc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act017', 'small_trader_acc', 'B', 'teashop', '3 കാര്യം: കണക്കുകൾ സ്വയം സൂക്ഷിക്കാം', [('A', 'wide', 'വിഷ്ണൂ, അക്കൗണ്ടന്റ് ഇല്ലാതെ ചെറു ബിസിനസിലെ കണക്ക് എങ്ങനെ നോക്കാം?'), ('V', 'V', 'അനൂ, മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ എളുപ്പത്തിൽ കണക്കുകൾ സൂക്ഷിക്കാം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'എല്ലാ വരവും ചെലവും ദിവസവും ബുക്കിലോ ആപ്പിലോ കുറിക്കുക.'), ('V', 'V', 'ബിസിനസ് ബാങ്ക് അക്കൗണ്ടും ബില്ലുകളും കൃത്യമായി സൂക്ഷിക്കുക.'), ('A', 'wide', 'ഇത് ഞാൻ ഇന്ന് മുതൽ തന്നെ ചെയ്തു തുടങ്ങാം.')],
 'കണക്കുകൾ കൃത്യമാക്കാം\nബിസിനസ് വളർത്താം', topics.CTAS['acc'][1], theme='tip',
 cap_ml='അക്കൗണ്ടന്റ് ഇല്ലാതെ ചെറിയ ബിസിനസ് കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കാൻ ഈ 3 വഴികൾ സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Keep your business accounts accurate even without a full-time accountant with these simple steps. Comment below to know more.',
 cap_mg='Accountant illathe chiriya business kanakukal karthyamaakkan ee 3 vazhikal sahayam. Comment cheyyoo.')

