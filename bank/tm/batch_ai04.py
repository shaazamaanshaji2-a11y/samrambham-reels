# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd010', 'copied_brand', 'B', 'shop', 'ബിസിനസ് പേര് വേറെ ആരോ\nഉപയോഗിക്കുന്നുണ്ടോ?', [('A', 'wide', 'സുരേഷേ, ബിസിനസ് പേര് വേറെ ആരോ ഉപയോഗിക്കുന്നുണ്ടോ?'), ('V', 'V', 'ബിനൂ, കമ്പനി പേര് കിട്ടിയാലും ട്രേഡ്മാർക്ക് വേണം.'), ('A', 'A', 'അത് എന്തുകൊണ്ടാണങ്ങനെ?'), ('V', 'wide', 'കമ്പനി രജിസ്ട്രേഷൻ അല്ല ബ്രാൻഡ് പേര്.'), ('V', 'V', 'ട്രേഡ് മാർക്ക് രജിസ്ട്രിയിലാണ് അപേക്ഷിക്കേണ്ടത്.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ അത് പരിശോധിക്കാം.')],
 'ബ്രാൻഡ് സുരക്ഷിതം\nവ്യാപാരം വളരും', topics.CTAS['tm'][0], theme='crm',
 cap_ml='ബ്രാൻഡ് പേര് സംരക്ഷിക്കാൻ ട്രേഡ്മാർക്ക് അനിവാര്യമാണ്. കമ്പനി പേര് മാത്രം പോരാ.',
 cap_en='Protect your brand name with trademark registration. Company name is not enough.',
 cap_mg='Brand peru rakshikkan trademark anivaryam aanu. Send this to your friend starting a business.')
