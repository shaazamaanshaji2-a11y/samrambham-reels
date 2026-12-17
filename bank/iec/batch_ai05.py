# iec: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied011', 'spice_trade', 'B', 'shop', 'ഗൾഫിലേക്ക് എക്സ്പോർട്ട് തുടങ്ങാൻ ഐഇസി\nവേണോ?', [('A', 'wide', 'സുരേഷേ, ഗൾഫിലേക്ക് മസാലപ്പൊടികൾ എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി നിർബന്ധമാണോ?'), ('V', 'V', 'ബിനൂ, അതെ, വിദേശത്തേക്ക് സാധനങ്ങൾ എക്സ്പോർട്ട് ചെയ്യാൻ ഡിജിഎഫ്ടി നൽകുന്ന ഐഇസി വേണം.'), ('A', 'A', 'പാൻ കാർഡ് മാത്രം പോരേ, എന്താണ് ഇതിന്റെ പ്രത്യേകത?'), ('V', 'wide', 'ബിസിനസ് പാനുമായി ബന്ധിപ്പിച്ച പത്തക്ക കോഡാണ് ഇത്. കസ്റ്റംസിലും ബാങ്കിലും ഇത് വേണം.'), ('V', 'V', 'എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെ ഇത് ഓൺലൈനായി പുതുക്കിയില്ലെങ്കിൽ ഡിആക്റ്റീവാകും.'), ('A', 'wide', 'എന്നാൽ എക്സ്പോർട്ട് തുടങ്ങുന്നതിന് മുൻപ് തന്നെ ഞാൻ ഐഇസി എടുക്കാം.')],
 'എക്സ്പോർട്ട് തുടങ്ങും മുൻപ്\nഐഇസി കോഡ് എടുക്കുക', topics.CTAS['iec'][1], theme='crm',
 cap_ml='കേരളത്തിൽ നിന്ന് വിദേശത്തേക്ക് സാധനങ്ങൾ എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി നിർബന്ധമാണ്. ഡിജിഎഫ്ടി നൽകുന്ന ഈ കോഡ് എല്ലാ വർഷവും പുതുക്കണം. എക്സ്പോർട്ട് ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='IEC is mandatory for exporting goods from Kerala. Learn about DGFT rules and annual updates. Send this to a friend starting export business.',
 cap_mg='Kerala yil ninnu videshathekku export cheyyan IEC nirbandham aanu. Complete business guide. Send this to a friend starting export business.')
