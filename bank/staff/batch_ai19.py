# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd042', 'training_bond', 'B', 'office', 'ട്രെയിനിംഗ് ബോണ്ട് വച്ചാൽ മുഴുവൻ\nതുകയും കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിച്ചാൽ സ്റ്റാഫ് പോയാൽ പണം കിട്ടുമോ?'), ('V', 'V', 'നേഹേ, മുഴുവൻ തുകയും കോർട്ടിൽ കിട്ടണമെന്നില്ല, ന്യായമായ തുക മാത്രേ കിട്ടൂ.'), ('A', 'A', 'എന്തുകൊണ്ടാണ് മുഴുവൻ തുക കിട്ടാത്തത്?'), ('V', 'wide', 'കോടതി യഥാർത്ഥ പരിശീലന ചെലവ് മാത്രമാണ് അനുവദിക്കുകയുള്ളൂ.'), ('V', 'V', 'ബോണ്ട് തുക ന്യായമായിരിക്കണം, അല്ലാത്തപക്ഷം മുഴുവൻ ഈടാക്കാനാവില്ല.'), ('A', 'wide', 'ശരി, ഇനിമുതൽ ഇത് ശ്രദ്ധിക്കാമല്ലോ.')],
 'യഥാർത്ഥ ചെലവ് മാത്രം\nബോണ്ടിൽ ഉൾപ്പെടുത്തുക', topics.CTAS['staff'][0], theme='faq',
 cap_ml='കേരളത്തിൽ ബിസിനസ് നടത്തുമ്പോൾ സ്റ്റാഫിന്റെ ട്രെയിനിംഗ് ബോണ്ട് നിയമങ്ങൾ അറിയാമോ? മുഴുവൻ തുകയും ഈടാക്കാൻ പറ്റുമോ എന്ന് നോക്കാം.',
 cap_en='Know how training bonds work for your business staff in Kerala and what amounts are actually enforceable by law.',
 cap_mg='Keralathil business nadathumbol staffinte training bond niyamangal ariyamo? Muzhuvan thuhayum eedakkan pattumo ennu nokkam.')

duo('sfd043', 'consultant_intern', 'A', 'shop', 'കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nമതിയോ?', [('A', 'wide', 'സുരേഷേ, നമ്മുടെ കടയിൽ പുതിയ കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുത്താൽ മതിയോ?'), ('V', 'V', 'ബിനൂ, അല്ല, കൺസൾട്ടന്റിനും ഫ്രീലാൻസർക്കും പ്രത്യേക കൺസൾട്ടന്റ് അഗ്രിമെന്റ് വേണം.'), ('A', 'A', 'അത് എന്തുകൊണ്ടാണ് സ്റ്റാഫ് കോൺട്രാക്റ്റിൽ നിന്ന് മാറുന്നത്?'), ('V', 'wide', 'അതിൽ ജോലിയുടെ വ്യാപ്തി, പണം നൽകൽ, ഐപി കാര്യങ്ങൾ എന്നിവ വ്യക്തമാക്കണം.'), ('V', 'V', 'തെറ്റായ കത്ത് നൽകിയാൽ പിന്നീട് നിയമപരമായ പ്രശ്നങ്ങൾ വരാം.'), ('A', 'wide', 'മനസ്സിലായി, ഉടൻ തന്നെ പ്രൊഫഷണൽ കരാർ തയ്യാറാക്കാം.')],
 'കൺസൾട്ടന്റിന് പ്രത്യേക കരാർ\nതീർച്ചയായും നൽകുക', topics.CTAS['staff'][1], theme='new',
 cap_ml='കേരളത്തിലെ ബിസിനസുകളിൽ കൺസൾട്ടന്റുകളെ നിയമിക്കുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്ററിന് പകരം എന്ത് നൽകണം എന്ന് അറിയാം.',
 cap_en='Understand the difference between staff appointment letters and consultant agreements for your Kerala business.',
 cap_mg='Keralathile businessukalil consultantsine niyamikkumbol appointment letterinu pakaram enthu nalkanam ennu ariyam.')

duo('sft044', 'staff_left', 'B', 'teashop', '3 കാര്യം: ജോലി വിട്ട സ്റ്റാഫ്\nമത്സരിച്ചാൽ', [('A', 'wide', 'വിഷ്ണൂ, ജോലി വിട്ടുപോകുന്ന സ്റ്റാഫ് നമ്മുടെ ബിസിനസ് തന്നെ തുടങ്ങിയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'അനൂ, പിന്നീട് മത്സരിക്കരുത് എന്ന ക്ലോസ് സാധാരണയായി നിലനിൽക്കില്ല.'), ('A', 'A', 'അപ്പോൾ നമ്മുടെ വിവരങ്ങളും കസ്റ്റമേഴ്സും സുരക്ഷിതമായിരിക്കാൻ എന്ത് വേണം?'), ('V', 'wide', 'കരാറിൽ രഹസ്യസ്വഭാവം നിലനിർത്തലും ഐപി അസൈൻമെന്റും ഉൾപ്പെടുത്തുക.'), ('V', 'V', 'ജോലി ചെയ്യുന്ന സമയത്തുള്ള വിലക്കുകൾ കർശനമായി പാലിക്കുകയും വേണം.'), ('A', 'wide', 'ഇത് ബിസിനസ് തുടങ്ങുന്ന എന്റെ കൂട്ടുകാരന് അയച്ചുകൊടുക്കാം.')],
 'ബിസിനസ് രഹസ്യങ്ങൾ സൂക്ഷിക്കാൻ\nഈ കൂട്ടുകാരന് അയക്കൂ', topics.CTAS['staff'][0], theme='tip',
 cap_ml='കേരളത്തിൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഈ വിവരം ഉടൻ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this important business tip to your friend who is starting a new venture in Kerala.',
 cap_mg='Keralathil puthiya business thudangunna ningalude kottukaranu ee vivaram udan ayachu kodukkoo.')

