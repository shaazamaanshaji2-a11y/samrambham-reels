# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd045', 'training_bond', 'B', 'office', 'ട്രെയിനിംഗ് ബോണ്ട് നടക്കുമോ? നിയമം\nഎന്താണ്?', [('A', 'wide', 'രാഹുലേ, ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിച്ചാൽ മുഴുവൻ തുകയും ഈടാക്കാനാകുമോ?'), ('V', 'V', 'നേഹേ, അങ്ങനെ മുഴുവൻ തുകയും കിട്ടണമെന്നില്ല. കോടികൾ ഈടാക്കാൻ നിയമം അനുവദിക്കില്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ഈ തുക കണക്കാക്കുന്നത്?'), ('V', 'wide', 'യഥാർത്ഥ ട്രെയിനിംഗ് ചിലവ് മാത്രമേ കോടതി അനുവദിക്കൂ.'), ('V', 'V', 'ന്യായമായ നഷ്ടപരിഹാരം മാത്രമേ ബോണ്ടിൽ ഈടാക്കാൻ നിയമപരമായി കഴിയൂ.'), ('A', 'wide', 'ശരി, ഇനിമുതൽ ബോണ്ട് വെക്കുമ്പോൾ ഇത് ശ്രദ്ധിക്കണം.')],
 'യഥാർത്ഥ ചിലവ് മാത്രം;\nനിയമപരമായ ബോണ്ട്.', topics.CTAS['staff'][0], theme='faq',
 cap_ml='കേരളത്തിൽ സ്റ്റാഫിന് ട്രെയിനിംഗ് ബോണ്ട് വെക്കുമ്പോൾ അറിയേണ്ട നിയമങ്ങൾ. വ്യാപാരികൾ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Important rules about training bonds for staff in Kerala businesses.',
 cap_mg='Kerala business staff training bond rules. Send this to a friend who is starting a shop.')

duo('sfd046', 'consultant_intern', 'A', 'shop', 'കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nമതിയോ?', [('A', 'wide', 'സുരേഷേ, നമ്മുടെ കടയിലെ കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുത്താൽ മതിയോ?'), ('V', 'V', 'ബിനൂ, പോര. കൺസൾട്ടന്റുകൾക്കും ഫ്രീലാർസർമാർക്കും പ്രത്യേക കരാർ വേണം.'), ('A', 'A', 'സ്റ്റാഫിന്റെ ലെറ്റർ നൽകിയാൽ എന്താണ് കുഴപ്പം?'), ('V', 'wide', 'ജോലിയുടെ വ്യാപ്തിയും പേയ്\u200cമെന്റും ഐപിയും വ്യക്തമാക്കുന്ന കരാറാണ് വേണ്ടത്.'), ('V', 'V', 'അല്ലാത്തപക്ഷം ബിസിനസ് രേഖകളിൽ വലിയ നിയമപ്രശ്നങ്ങൾ ഉണ്ടായേക്കാം.'), ('A', 'wide', 'മനസ്സിലായി, ഉടൻതന്നെ പ്രത്യേക കൺസൾട്ടന്റ് കരാർ തയ്യാറാക്കണം.')],
 'കൺസൾട്ടന്റിന് പ്രത്യേക കരാർ;\nവ്യക്തത ഉറപ്പാക്കുക.', topics.CTAS['staff'][1], theme='new',
 cap_ml='കേരളത്തിലെ ബിസിനസുകളിൽ കൺസൾട്ടന്റുകൾക്ക് നൽകേണ്ട കരാറുകളെക്കുറിച്ചുള്ള നിയമങ്ങൾ.',
 cap_en='Rules about consultant agreements for businesses in Kerala.',
 cap_mg='Kerala business consultant agreement rules. Send this to a friend who is starting a business.')

duo('sft047', 'staff_left', 'B', 'teashop', '3 കാര്യം: ജോലി വിട്ട സ്റ്റാഫ്\nമത്സരിച്ചാൽ', [('A', 'wide', 'വിഷ്ണൂ, ജോലി വിട്ടുപോകുന്ന സ്റ്റാഫ് മറ്റ് ബിസിനസ് തുടങ്ങിയാൽ തടയാൻ പറ്റുമോ?'), ('V', 'V', 'അനൂ, തൊഴിലിന് ശേഷമുള്ള നോൺ കോംപീറ്റ് ക്ലോസുകൾ കോടതികൾ സാധാരണയായി അംഗീകരിക്കാറില്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് നമ്മുടെ ബിസിനസ് ഡാറ്റയും കസ്റ്റമേഴ്സിനെയും സംരക്ഷിക്കുന്നത്?'), ('V', 'wide', 'രഹസ്യസ്വഭാവം കാത്തുസൂക്ഷിക്കാനുള്ള ക്ലോസുകളും ഐപി അസൈൻമെന്റും ഉപയോഗിക്കണം.'), ('V', 'V', 'ജോലിയിൽ ഇരിക്കുന്ന സമയത്തെ നിയന്ത്രണങ്ങളാണ് കൂടുതൽ ഫലപ്രദമായി നടപ്പിലാക്കാൻ കഴിയുക.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ കരാറിൽ ഉൾപ്പെടുത്താൻ ഞാൻ ശ്രദ്ധിക്കാം.')],
 'രഹസ്യസ്വഭാവം ഉറപ്പാക്കുക;\nനിയമപരമായ കരാർ.', topics.CTAS['staff'][0], theme='tip',
 cap_ml='കേരളത്തിൽ ബിസിനസ് നടത്തുമ്പോൾ സ്റ്റാഫുകളുമായി ഒപ്പിടേണ്ട കരാറിലെ പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Important clauses for staff agreements in Kerala businesses.',
 cap_mg='Kerala business staff agreement tips. Send this to a brother in the Gulf who runs a shop.')

