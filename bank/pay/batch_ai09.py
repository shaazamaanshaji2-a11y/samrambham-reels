# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd021', 'salary_split', 'B', 'shop', 'ശമ്പളം വിഭജിച്ചാൽ പിഎഫ് കുറയ്ക്കാമോ?', [('A', 'wide', 'സുരേഷേ, ശമ്പളം പല ഘടകങ്ങളായി വിഭജിച്ചാൽ പിഎഫ് തുക കുറയ്ക്കാൻ സാധിക്കുമോ?'), ('V', 'V', 'ബിനൂ, ഇല്ല, അലവൻസുകൾ അമ്പത് ശതമാനത്തിൽ കൂടിയാൽ അത് വേജസിൽ കൂട്ടും.'), ('A', 'A', 'അത് എങ്ങനെയാണ് കണക്കാക്കുന്നത്?'), ('V', 'wide', 'നിയമപ്രകാരം അടിസ്ഥാന ശമ്പളവും മറ്റ് അലവൻസുകളും കൃത്യമായി പാലിക്കണം.'), ('V', 'V', 'അല്ലാത്തപക്ഷം പരിശോധനകളിൽ പ്രശ്നങ്ങൾ വരാം.'), ('A', 'wide', 'മനസ്സിലായി, കണക്കുകൾ ഉടൻ ശരിയാക്കാം.')],
 'ശമ്പള വിഭജനം ചെയ്യുമ്പോൾ\nനിയമങ്ങൾ ശ്രദ്ധിക്കുക', topics.CTAS['pay'][1], theme='crm',
 cap_ml='ശമ്പളം വിഭജിച്ച് നൽകിയാൽ പിഎഫ് കുറയ്ക്കാൻ സാധിക്കുമോ? നിയമങ്ങൾ എന്താണെന്ന് അറിയൂ. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can you reduce PF by splitting salary? Learn the regulations. Send this to a business owner friend.',
 cap_mg='ശമ്പളം വിഭജിച്ച് നൽകിയാൽ പിഎഫ് കുറയ്ക്കാൻ സാധിക്കുമോ? നിയമങ്ങൾ എന്താണെന്ന് അറിയൂ. Send this to a friend starting a shop.')

duo('pyt022', 'ten_staff', 'A', 'teashop', '3 കാര്യം: ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?', [('A', 'wide', 'വിഷ്ണൂ, എൻ്റെ കടയിൽ പത്ത് സ്റ്റാഫ് ആയി, ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?'), ('V', 'V', 'അനൂ, പത്തോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉള്ള സ്ഥാപനങ്ങളിൽ ഇത് നിർബന്ധമാണ്.'), ('A', 'A', 'ഇതിന്റെ വിഹിതം എങ്ങനെയാണ് അടക്കേണ്ടത്?'), ('V', 'wide', 'ജീവനക്കാരും തൊഴിലുടമയും നിശ്ചിത ശതമാനം അടയ്ക്കണം.'), ('V', 'V', 'മാസം തോറും കൃത്യമായി ഇത് അടച്ചു തീർക്കണം.'), ('A', 'wide', 'തീർച്ചയായും, ഇത് ഉടൻ ചെയ്യാം.')],
 'പത്ത് സ്റ്റാഫ് ആയാൽ\nഇഎസ്ഐ എടുത്തു തുടങ്ങാം', topics.CTAS['pay'][0], theme='tip',
 cap_ml='പത്ത് ജീവനക്കാർ ആയാൽ ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം എന്ന് അറിയാമോ? പ്രധാനപ്പെട്ട കാര്യങ്ങൾ അറിയൂ. ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='When should you start ESIC for ten staff? Learn the key points. Send this to a friend starting a shop.',
 cap_mg='പത്ത് ജീവനക്കാർ ആയാൽ ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം എന്ന് അറിയാമോ? പ്രധാനപ്പെട്ട കാര്യങ്ങൾ അറിയൂ. Send this to a friend starting a shop.')

