# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fst022', 'cloud_kitchen', 'B', 'canteen', '3 കാര്യം: ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ', [('A', 'wide', 'അമലേ, ക്ലൗഡ് കിച്ചൻ തുടങ്ങുമ്പോൾ ഫുഡ് ലൈസൻസ് എങ്ങനെ എടുക്കണം?'), ('V', 'V', 'ആതിരേ, ഓരോ യൂണിറ്റിനും പ്രത്യേകം എഫ്എസ്എസ്എഐ ലൈസൻസ് വേണം.'), ('A', 'A', 'മറ്റൊരു പ്രിമിസസിലേക്ക് മാറിയാൽ നമ്പർ മാറുമോ?'), ('V', 'wide', 'അഡ്രസ് മാറ്റിയാലും പഴയ നമ്പർ തന്നെ നിലനിർത്താം.'), ('V', 'V', 'എന്നാൽ പുതിയ ഉൽപ്പന്നങ്ങൾ വന്നാൽ മോഡിഫിക്കേഷൻ ചെയ്യണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ച് അപേക്ഷ നൽകാം.')],
 'വ്യത്യസ്ത യൂണിറ്റുകൾക്ക് വേണം,\nപ്രത്യേക ലൈസൻസ്.', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ലൈസൻസ്, മോഡിഫിക്കേഷൻ, പ്രിമിസസ് എന്നിവയെക്കുറിച്ച് മനസ്സിലാക്കൂ. ഈ വിവരം ഒരു ഫുഡ് സംരംഭകന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three things to know when starting a cloud kitchen in Kerala. Understand premises rules, modification and licences. Send this to someone planning to start a food business.',
 cap_mg='Cloud kitchen thudangan agrahikkunnavar arinjirikkenda moonu pradhana karyangal. Licence, modification, premises ennivayeക്കുറിച്ച് manassilakku. Ee vivaram oru food samrambhakanu ayachu kodukkoo.')

