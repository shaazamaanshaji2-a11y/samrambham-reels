# insta: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('igd018', 'shop_owner', 'B', 'shop', '24 മണിക്കൂർ ലിമിറ്റ് അറിയാമോ?', [('A', 'wide', 'സുരേഷേ, കസ്റ്റമർ മെസ്സേജ് അയച്ചു കഴിഞ്ഞാൽ'), ('V', 'V', 'ബിനൂ, റിപ്ലൈ ചെയ്യാൻ സമയ പരിധിയുണ്ട്'), ('A', 'A', 'ഒരു ദിവസത്തിനകം മറുപടി നൽകണം'), ('V', 'wide', 'അല്ലെങ്കിൽ മെസ്സേജ് പോവില്ല')],
 'കൃത്യസമയത്ത് റിപ്ലൈ ചെയ്താൽ\nബിസിനസ് വളർത്താം', topics.CTAS['insta'][0], theme='new',
 cap_ml='ഇൻസ്റ്റാഗ്രാം ഡിഎം ചാറ്റിൽ ഒരു ദിവസത്തെ ലിമിറ്റ് അറിയാമോ? കസ്റ്റമർ മെസ്സേജ് അയച്ച് ഇരുപത്തിനാല് മണിക്കൂറിനുള്ളിൽ മറുപടി നൽകുക. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know the 24 hour DM limit on Instagram? Reply within a day. Send this to a friend starting a business.',
 cap_mg='24 manikkoor DM limit ariyamo? Reply within a day. Business thudangunna frnd-nu ithu send cheyyu.')

duo('igt019', 'shop_owner', 'B', 'shop', '3 കാര്യം: ഇൻസ്റ്റാഗ്രാം ഓട്ടോമേഷൻ.', [('A', 'wide', 'സുരേഷേ, ഓട്ടോമേഷൻ ചെയ്യും മുൻപ്'), ('V', 'V', 'ബിനൂ, ഈ മൂന്ന് കാര്യങ്ങൾ അറിയണം'), ('A', 'A', 'ഒഫീഷ്യൽ എപിഐ ഉപയോഗിക്കുക'), ('V', 'wide', 'ലിമിറ്റുകൾ കൃത്യമായി പാലിക്കുക')],
 'നിയമങ്ങൾ പാലിച്ച് മുന്നോട്ട്\nസേഫ് ആയി ഗ്രോ ചെയ്യാം', topics.CTAS['insta'][0], theme='tip',
 cap_ml='ഇൻസ്റ്റാഗ്രാം ഓട്ടോമേഷൻ സെറ്റ് ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഒഫീഷ്യൽ ടൂളുകൾ മാത്രം ഉപയോഗിക്കുക. കട തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 things to know about Instagram automation. Use official tools and check limits. Send this to a friend starting a shop.',
 cap_mg='3 karyam: Instagram automation. Use official tools and check limits. Shop thudangunna frnd-nu ithu send cheyyu.')

