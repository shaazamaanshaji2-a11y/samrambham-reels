# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctt034', 'client_deal', 'A', 'teashop', '3 കാര്യം: ക്ലയന്റ് എഗ്രിമെന്റിൽ\nവേണ്ടത്', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: ക്ലയന്റ് എഗ്രിമെന്റിൽ വേണ്ടത്'), ('V', 'V', 'അനൂ, ജോലിയുടെ വ്യാപ്തി വ്യക്തമായി എഴുതുക.'), ('A', 'A', 'മറ്റൊരു പ്രധാന കാര്യം എന്താണ്?'), ('V', 'wide', 'പണം നൽകുന്നതിനുള്ള വ്യവസ്ഥകൾ വെക്കുക.'), ('V', 'V', 'ഡെലിവറി സമയവും ഇതിൽ ഉൾപ്പെടുത്തണം.'), ('A', 'wide', 'ഞാൻ ഈ വിവരങ്ങൾ കരാറിൽ ചേർക്കാം.')],
 'വ്യക്തമായ കരാർ\nസുരക്ഷിതമായ ബിസിനസ്', topics.CTAS['contract'][0], theme='tip',
 cap_ml='ക്ലയന്റ് കരാർ തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What points to note while making client agreements? Send this reel to that friend who is starting a business.',
 cap_mg='Client contract thayaarakkumbol shraddhikkenda karyangal entokkeyaanu? Ee reel puthiya business thudanguna aa suhruthinu ayachu kodukku.')

