# staff: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sft030', 'training_bond', 'B', 'cafe', '3 കാര്യം: ട്രെയിനിംഗ് ബോണ്ട്\nവയ്ക്കുമ്പോൾ', [('A', 'wide', 'റോഷാ, ട്രെയിനിംഗ് കഴിഞ്ഞ ഉടൻ സ്റ്റാഫ് പോയാൽ ബോണ്ട് തുക മുഴുവൻ വാങ്ങാമോ?'), ('V', 'V', 'ആൽവിനേ, ഇല്ല, സെക്ഷൻ 74 പ്രകാരം ന്യായമായ ട്രെയിനിംഗ് ചിലവ് മാത്രമേ ഈടാക്കാൻ കഴിയൂ.'), ('A', 'A', 'അപ്പോ ബോണ്ട് വച്ചിട്ട് കാര്യമുണ്ടോ?'), ('V', 'wide', 'തീർച്ചയായും, മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കണം. ഒന്ന്, യഥാർത്ഥ ട്രെയിനിംഗ് ചിലവ് രേഖപ്പെടുത്തുക.'), ('V', 'V', 'രണ്ട്, ന്യായമായ കാലാവധി വയ്ക്കുക. മൂന്ന്, എഗ്രിമെന്റ് കൃത്യമായി സ്റ്റാമ്പ് ചെയ്യുക.'), ('A', 'wide', 'മനസ്സിലായി, ബോണ്ട് നിയമപരമായി ശരിയാക്കാം.')],
 'ട്രെയിനിംഗ് ബോണ്ടുകൾ\nവയ്ക്കുമ്പോൾ\nനിയമപരമായ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ', topics.CTAS['staff'][0], theme='tip',
 cap_ml='ജീവനക്കാർക്ക് ട്രെയിനിംഗ് നൽകുമ്പോൾ ട്രെയിനിംഗ് ബോണ്ടുകൾ എങ്ങനെ നിയമപരമായി ഉണ്ടാക്കാം എന്ന് അറിഞ്ഞിരിക്കണം. ശരിയായ കരാറുകൾ നിർമ്മിക്കുന്നത് നഷ്ടം ഒഴിവാക്കും. നിങ്ങളുടെ സംരംഭക സുഹൃത്തുക്കൾക്ക് ഇത് അയക്കുക.',
 cap_en='Learn how to legally enforce training bonds under Section 74 for employees in your Kerala business. Ensure you track actual training costs and stamp agreements. Send this to a business owner.',
 cap_mg='Jeevanakkarkku training nalkumpol training bond-ukal engane niyamaparamayi undakkam enn arinjirikkanam. Shariyaya kararukal nirmikkunnath nashtam ozhivakkum. Ningalude samrambhaka suhruthukkalkku ithu ayakkuka.')

