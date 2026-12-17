# staff: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd012', 'consultant_intern', 'A', 'office', 'കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nകൊടുക്കാമോ?', [('A', 'wide', 'രാഹുലേ, ഫ്രീലാൻസായി ചെയ്യുന്ന ആൾക്ക് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ മതിയോ?'), ('V', 'V', 'നേഹേ, പോര. കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്ററല്ല കൊടുക്കേണ്ടത്.'), ('A', 'A', 'അതെന്താ അങ്ങനെ?'), ('V', 'wide', 'അപ്പോയിന്റ്മെന്റ് ലെറ്റർ ജീവനക്കാർക്കാണ്. ഫ്രീലാൻസർമാർക്ക് കൺസൾട്ടന്റ് എഗ്രിമെന്റ് വേണം.'), ('V', 'V', 'ജോലിയുടെ വ്യാപ്തിയും ഡാറ്റ സുരക്ഷയും അതിൽ വ്യക്തമായി എഴുതണം.'), ('A', 'wide', 'എന്നാൽ ഉടൻ തന്നെ ശരിയായ എഗ്രിമെന്റ് ഉണ്ടാക്കാം.')],
 'ഫ്രീലാൻസർമാർക്ക് വേണം\nകൺസൾട്ടന്റ് എഗ്രിമെന്റ്', topics.CTAS['staff'][1], theme='faq',
 cap_ml='കേരളത്തിലെ ബിസിനസ് ഉടമകൾ ഫ്രീലാൻസർമാരെ വെക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. അപ്പോയിന്റ്മെന്റ് ലെറ്ററിന് പകരം കൺസൾട്ടന്റ് എഗ്രിമെന്റ് ഉണ്ടാക്കുക. പുതിയ വിവരങ്ങൾക്ക് ഫോളോ ചെയ്യൂ.',
 cap_en='Kerala business owners hiring consultants should use a proper agreement instead of an appointment letter. Save this for your business.',
 cap_mg='Kerala business owners hiring consultants should use consultant agreement instead of appointment letter. Save this for your business.')

duo('sft014', 'training_bond', 'B', 'cafe', '3 കാര്യം: ട്രെയിനിംഗ് ബോണ്ട്\nവയ്ക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'റോഷാ, സ്റ്റാഫിന് ട്രെയിനിംഗ് ബോണ്ട് വച്ചാൽ ആ തുക മുഴുവൻ ഈടാക്കാനാകുമോ?'), ('V', 'V', 'ആൽവിനേ, ഇല്ല. തോന്നിയ തുക എഗ്രിമെന്റിൽ എഴുതിയാൽ അത് കോടതി അംഗീകരിക്കില്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് തുക കണക്കാക്കുക?'), ('V', 'wide', 'സെക്ഷൻ 74 പ്രകാരം ട്രെയിനിംഗിനായി ശരിക്കും ചെലവായ തുക മാത്രമേ ഈടാക്കാൻ സാധിക്കൂ.'), ('V', 'V', 'അതും കൃത്യമായ ബില്ലുകളും തെളിവുകളും ഉണ്ടായിരിക്കണം.'), ('A', 'wide', 'ഇനി മുതൽ കണക്കുകൾ വ്യക്തമായി സൂക്ഷിക്കാം.')],
 'ട്രെയിനിംഗ് ബോണ്ടുകളിൽ\nയഥാർത്ഥ ചെലവ് മാത്രം', topics.CTAS['staff'][0], theme='tip',
 cap_ml='കേരളത്തിൽ ബിസിനസ്സ് ചെയ്യുന്നവർ സ്റ്റാഫ് ട്രെയിനിംഗ് ബോണ്ട് വയ്ക്കുമ്പോൾ അറിയേണ്ട കാര്യങ്ങൾ. വ്യക്തമായ എഗ്രിമെന്റ് ഉണ്ടാക്കുക. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn the legal rules regarding employee training bonds for businesses in Kerala. Comment your doubts.',
 cap_mg='Learn the legal rules regarding employee training bonds for businesses in Kerala. Comment your doubts.')

