# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd019', 'ten_staff', 'B', 'shop', 'ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം എന്ന് അറിയാമോ?', [('A', 'wide', 'സുരേഷേ, ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം എന്ന് അറിയാമോ?'), ('V', 'V', 'ബിനൂ, പത്തോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉണ്ടായാൽ ഇഎസ്ഐ വേണം.'), ('A', 'A', 'ഇതിൽ വിഹിതം എത്രയാണ് നൽകേണ്ടത്?'), ('V', 'wide', 'തൊഴിലാളി പൂജ്യം ദശാംശം എഴുപത്തഞ്ചും ഉടമ മൂന്ന് ദശാംശം ഇരുപത്തഞ്ചും.'), ('V', 'V', 'മാസാവസാനം പതിനഞ്ച് ദിവസത്തിനകം അടയ്ക്കണം.'), ('A', 'wide', 'ഇത് ഞാൻ കൃത്യമായി ശ്രദ്ധിക്കാം.')],
 'കൃത്യസമയത്ത് തുക അടയ്ക്കുക\nനടപടിക്രമങ്ങൾ പാലിക്കുക', topics.CTAS['pay'][0], theme='new',
 cap_ml='പത്ത് സ്റ്റാഫുകൾ ഉള്ള സ്ഥാപനങ്ങളിൽ ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം എന്ന് നോക്കാം. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Understand when to start ESIC for your shop or business. This is very crucial. Send this to a friend who runs a business.',
 cap_mg='Pathu staf-ukalulla stapanathil ESIC eppozhanu start cheyyendathu ennariyuka. Send this to a friend who runs a business.')
