# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrt020', 'hiring_mistake', 'A', 'office', '3 കാര്യം: തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ\nശ്രദ്ധിക്കേണ്ടത്!', [('A', 'wide', 'രാഹുലേ, തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ മതിയാകും.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'കൃത്യമായ ചോദ്യാവലി തയ്യാറാക്കുക, മുൻകാല ജോലിയെക്കുറിച്ച് ചോദിക്കുക.'), ('V', 'V', 'എഴുത്തുപൂർവ്വമായ സമ്മതത്തോടെ മുൻകാല വിവരങ്ങൾ പരിശോധിക്കുക.'), ('A', 'wide', 'ഇനി മുതൽ ഞാൻ ഇത് പാലിക്കാം.')],
 'ശരിയായ ആളെ\nതിരഞ്ഞെടുക്കാം', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ബിസിനസ്സിലേക്ക് ശരിയായ ആളെ തിരഞ്ഞെടുക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ സഹായിക്കും. പുതിയതായി കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three simple tips to avoid wrong hires in your business. Send this to someone starting a new venture.',
 cap_mg='Businessilekku sariyaya ale theredukkan ee moonu karyangal sahajikkum. Puthiyayi kada thudanguna friendinu ithu ayachu kodukku.')

