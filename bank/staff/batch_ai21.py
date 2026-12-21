# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd048', 'staff_left', 'A', 'office', 'സ്റ്റാഫ് ജോലി വിട്ട് കസ്റ്റമറെ\nകൊണ്ടുപോയാൽ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫ് ജോലി വിട്ട് കസ്റ്റമറെ കൊണ്ടുപോയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, എംപ്ലോയ്മെന്റ് അഗ്രിമെന്റിൽ നോൺ സോളിസിറ്റേഷൻ ക്ലോസ് വേണം.'), ('A', 'A', 'അത് വെച്ചാൽ കസ്റ്റമറെ കൊണ്ടുപോകാൻ പറ്റില്ലേ?'), ('V', 'wide', 'ജോലിയിൽ ഉള്ളപ്പോൾ കസ്റ്റമറെ അടർത്തിമാറ്റാൻ പാടില്ല.'), ('V', 'V', 'പിരിയുന്ന സമയത്ത് ഡാറ്റയും അക്കൗണ്ടും തിരികെ വാങ്ങണം.'), ('A', 'wide', 'ശരി, ഇനി മുതൽ അഗ്രിമെന്റ് കൃത്യമായി വെക്കാം.')],
 'കസ്റ്റമർ ലിസ്റ്റ് സേഫ്,\nബിസിനസ് സുരക്ഷിതം.', topics.CTAS['staff'][0], theme='crm',
 cap_ml='സ്റ്റാഫ് ജോലി വിട്ട് പോകുമ്പോൾ കസ്റ്റമർമാരെ കൂടെ കൊണ്ടുപോകുന്ന പ്രശ്നം പലർക്കും ഉണ്ട്. അഗ്രിമെന്റിൽ കൃത്യമായ വ്യവസ്ഥകൾ വെക്കുകയാണ് വേണ്ടത്. ഈ കാര്യം അറിയേണ്ട ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Handling staff exiting with clients needs proper clauses in employment agreements. Send this to a business friend who needs to know this.',
 cap_mg='Staff job vittu pokumbol customer-ne kondu pokunna prashnam undu. Agreementil kuthya vyavasthakal vekkanam. Ee karyam ariyaneda suhruthinu ayachu kodukku.')

duo('sfd049', 'training_bond', 'B', 'shop', 'ട്രെയിനിംഗ് ബോണ്ട് നടക്കുമോ?', [('A', 'wide', 'സുരേഷേ, ട്രെയിനിംഗ് ബോണ്ട് വെച്ചാൽ മുഴുവൻ തുകയും ഈടാക്കാനാകുമോ?'), ('V', 'V', 'ബിനൂ, കോടതികൾ മുഴുവൻ തുകയും അനുവദിക്കണമെന്നില്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് തുക കണക്കാക്കുന്നത്?'), ('V', 'wide', 'യഥാർത്ഥ ട്രെയിനിംഗ് ചെലവ് മാത്രമാണ് ഈടാക്കാൻ കഴിയുക.'), ('V', 'V', 'അല്ലാത്ത തുക കോടതി അംഗീകരിക്കില്ല.'), ('A', 'wide', 'മനസ്സിലായി, ഇനി ന്യായമായ തുക മാത്രം വെക്കാം.')],
 'ന്യായമായ തുക മാത്രം,\nകോടതി അംഗീകരിക്കും.', topics.CTAS['staff'][1], theme='faq',
 cap_ml='ട്രെയിനിംഗ് ബോണ്ട് വെക്കുമ്പോൾ മുഴുവൻ തുകയും കിട്ടുമോ എന്ന സംശയം പലർക്കുമുണ്ട്. യഥാർത്ഥ ചെലവ് മാത്രമേ നിയമപരമായി ഈടാക്കാൻ കഴിയൂ. ഈ വിവരം അറിയേണ്ട ബിസിനസ് സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Training bonds are only enforceable for reasonable actual costs. Send this to a business friend who needs to know this.',
 cap_mg='Training bond vekkumbol muzhuvan thukayum kittumo? Yatharthu selavu mathrame eedakkan padoo. Ee vivaram ariyaneda suhruthinu ayachu kodukku.')

duo('sft050', 'consultant_intern', 'A', 'teashop', 'കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nമതിയോ?', [('A', 'wide', 'വിഷ്ണൂ, കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുത്താൽ മതിയോ?'), ('V', 'V', 'അനൂ, അല്ല, കൺസൾട്ടന്റിന് പ്രത്യേക അഗ്രിമെന്റ് വേണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് അതിൽ പ്രധാനമായി വേണ്ടത്?'), ('V', 'wide', 'പ്രവൃത്തിയുടെ വ്യാപ്തിയും പ്രതിഫലവും വ്യക്തമാക്കണം.'), ('V', 'V', 'തയ്യാറാക്കുന്ന ആശയങ്ങളും ഡാറ്റയും കമ്പനിക്കായിരിക്കണം.'), ('A', 'wide', 'ശരി, കൺസൾട്ടന്റ് കരാർ മാറ്റി തയ്യാറാക്കാം.')],
 'കൺസൾട്ടന്റിന് പ്രത്യേക കരാർ,\nനിയമങ്ങൾ പാലിക്കുക.', topics.CTAS['staff'][0], theme='tip',
 cap_ml='കൺസൾട്ടന്റുകൾക്കും ഫ്രീലാർസർമാർക്കും സാധാരണ എംപ്ലോയ്മെന്റ് ലെറ്റർ അല്ല നൽകേണ്ടത്. പ്രത്യേക കൺസൾട്ടൻസി കരാർ വേണം. ബിസിനസ് ചെയ്യുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Consultants and freelancers need a separate agreement rather than standard appointment letters. Send this to your business friend.',
 cap_mg='Consultantsinu sadharana appointment letter alla, special agreement venam. Business cheyyunna suhruthinu ee reel ayachu kodukku.')

