# nri: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrd038', 'returnee_loan', 'A', 'home', 'നോർക്ക ലോൺ എങ്ങനെ?', [('A', 'wide', 'അരുണേ, നോർക്ക ലോൺ എങ്ങനെ കിട്ടും എന്ന് അറിയാമോ?'), ('V', 'V', 'സ്നേഹേ, ഒരു ലക്ഷം മുതൽ മുപ്പത് ലക്ഷം രൂപ വരെ ബാങ്ക് വഴി ലോൺ ലഭിക്കും.'), ('A', 'A', 'ആരെല്ലാം ഇതിന് അർഹരാണ്?'), ('V', 'wide', 'രണ്ട് വർഷത്തിൽ കൂടുതൽ വിദേശത്ത് ജോലി ചെയ്ത് തിരിച്ചെത്തിയവർക്ക് അപേക്ഷിക്കാം.'), ('V', 'V', 'ബാങ്കാണ് ലോൺ തുക അനുവദിക്കുന്നത്, കൃത്യമായ രേഖകൾ വേണം.'), ('A', 'wide', 'ഞാൻ ഇത് നാട്ടിൽ ബിസിനസ് നോക്കുന്ന കൂട്ടുകാരന് അയക്കാം.')],
 'ബിസിനസ് തുടങ്ങാൻ\nനോർക്ക വഴി നോക്കാം', topics.CTAS['nri'][1], theme='crm',
 cap_ml='വിദേശത്ത് നിന്ന് തിരിച്ചെത്തിയ പ്രവാസികൾക്ക് നോർക്ക വഴി ബാങ്ക് ലോണും സബ്സിഡിയും ലഭിക്കുന്നതെങ്ങനെയെന്ന് അറിയാം.',
 cap_en='How to apply for NORKA loans for returnees starting businesses in Kerala.',
 cap_mg='Vidheshathu ninnu thirichu ethiya pravasikalkku NORKA vazhi bank loanum subsidy-yum labhyamanu. Send this to your friend.')

