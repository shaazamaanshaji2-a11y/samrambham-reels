# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd022', 'service_pricing', 'A', 'shop', 'നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ?\nകണക്ക് നോക്കാറുണ്ടോ?', [('A', 'wide', 'സുരേഷേ, ഞാൻ പുതിയ സർവീസ് തുടങ്ങിയതേയുള്ളൂ, വില ഇടുന്നത് എങ്ങനെ എന്ന് സംശയം.'), ('V', 'V', 'ബിനൂ, ചിലവ് മാത്രം നോക്കി വിലയിട്ടാൽ നഷ്ടം വരാം.'), ('A', 'A', 'അതായത് എങ്ങനെയൊക്കെ കണക്കാക്കണം?'), ('V', 'wide', 'സ്റ്റോക്ക്, സ്വന്തം സമയം, വാടക, ബില്ലുകൾ എല്ലാം കൂട്ടണം.'), ('V', 'V', 'ജിഎസ്ടി കൂടെയുണ്ടോ എന്ന് ഉറപ്പുവരുത്തുക.'), ('A', 'wide', 'ശരി, ഇനി മുതൽ കൃത്യമായി കണക്ക് കൂട്ടാം.')],
 'കൃത്യമായ കണക്കുകൾ\nവളർച്ചയ്ക്ക് അത്യാവശ്യം', topics.CTAS['price'][0], theme='faq',
 cap_ml='കേരളത്തിൽ പുതിയ ബിസിനസ് ചെയ്യുന്നവർ വില നിശ്ചയിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ജിഎസ്ടി അടക്കം എല്ലാ ചിലവുകളും കണക്കിലെടുക്കണം.',
 cap_en='How to price your services correctly in Kerala business without making a loss. Include all costs and taxes.',
 cap_mg='Keralathil business cheyyunnavar vela nishchayikkumbol shraddikkenda karyangal. GST adakkam ella chilavukalum kanakkiledukkuka.')
