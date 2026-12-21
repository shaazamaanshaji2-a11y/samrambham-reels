# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd041', 'client_deal', 'A', 'office', 'വാട്സ്ആപ്പ് ചാറ്റ് കരാറായി\nകണക്കാക്കുമോ?', [('A', 'wide', 'രാഹുലേ, വാട്സ്ആപ്പ് ചാറ്റ് മാത്രം വെച്ച് ഡീൽ ഉറപ്പിക്കാമോ?'), ('V', 'V', 'നേഹേ, മെസ്സേജുകൾ തെളിവായി എടുക്കാം.'), ('A', 'A', 'അപ്പോൾ പിന്നെ കരാർ എന്തിനാണ്?'), ('V', 'wide', 'ഒപ്പിട്ട രേഖയാണ് എപ്പോഴും ശക്തം.'), ('V', 'V', 'തർക്കം വന്നാൽ വ്യക്തത വേണം.'), ('A', 'wide', 'ഇനി മുതൽ കൃത്യമായ രേഖ വെക്കാം.')],
 'എഴുതി വെക്കുക\nഉറപ്പ് ലഭിക്കുക', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ബിസിനസ് ഡീലുകൾ വാട്സ്ആപ്പിൽ നടത്തുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യം എന്താണെന്ന് നോക്കൂ. ഈ വിവരം അറിയാൻ സുഹൃത്തുക്കൾക്ക് അയക്കൂ.',
 cap_en='Important points about business chats and agreements. Send this to your business friends.',
 cap_mg='Business dealkal whatsappil cheyyumbol ശ്രദ്ധിക്കേണ്ട ikaarhangal. Send this to your business friends.')

duo('ctt042', 'vendor_deal', 'B', 'shop', '3 കാര്യം: വെണ്ടർ കരാറിൽ\nനിർബന്ധമായുള്ളത്', [('A', 'wide', 'സുരേഷേ, വെണ്ടർ കരാർ ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ബിനൂ, വിലയും സമയവും വ്യക്തമായി പറയണം.'), ('A', 'A', 'മറ്റെന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ജോലിയുടെ ഉത്തരവാദിത്തം എഴുതി വെക്കണം.'), ('V', 'V', 'തർക്കങ്ങൾ എങ്ങനെ തീർക്കണം എന്നും വേണം.'), ('A', 'A', 'ഇത് കരാറിൽ ചേർക്കുന്നത് എങ്ങനെ?'), ('V', 'wide', 'നിയമപരമായ നിബന്ധനകൾ കൃത്യമാക്കണം.'), ('A', 'wide', 'ഇനി ഇത് പ്രത്യേകം ശ്രദ്ധിക്കാം.')],
 'വ്യക്തമായ കരാർ\nസുരക്ഷിതമായ ബിസിനസ്', topics.CTAS['contract'][1], theme='tip',
 cap_ml='വെണ്ടറുമായി കരാർ ഉണ്ടാക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Things to check in vendor agreements. Send this to a friend starting a shop.',
 cap_mg='Vendor aayitt agreenent undakkumbol ariyendathu. Send this to your friend starting a shop.')

duo('ctd043', 'unpaid_dues', 'B', 'teashop', 'സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റ്\nസാധുവാണോ?', [('A', 'wide', 'വിഷ്ണൂ, സ്റ്റാമ്പ് ഒട്ടിക്കാത്ത കരാറിന് നിയമസാധുത ഉണ്ടോ?'), ('V', 'V', 'അനൂ, സ്റ്റാമ്പ് ഇല്ലാെങ്കിൽ കോടതി സ്വീകരിക്കില്ല.'), ('A', 'A', 'പിന്നെ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'തുടർന്ന് തുക അടച്ച് ശരിയാക്കണം.'), ('V', 'V', 'കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരമാണ് ഇത്.'), ('A', 'wide', 'ഇത് നേരത്തെ അറിയുമായിരുന്നില്ല.')],
 'സ്റ്റാമ്പ് നിർബന്ധം\nനിയമം പാലിക്കുക', topics.CTAS['contract'][0], theme='crm',
 cap_ml='സ്റ്റാമ്പ് പേപ്പറിന്റെ പ്രാധാന്യത്തെക്കുറിച്ച് അറിയാൻ ഈ വീഡിയോ കാണുക. ഈ വിവരം അറിയാൻ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയക്കൂ.',
 cap_en='Know about stamp papers in agreements. Send this to someone who needs to see this.',
 cap_mg='Stamp paperinte importance kurichu arinjirikku. Send this to your business friends.')

