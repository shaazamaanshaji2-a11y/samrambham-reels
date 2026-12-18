# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd028', 'vendor_deal', 'A', 'office', 'വെണ്ടർ കരാറിൽ നിർബന്ധമായി വേണ്ടത്', [('A', 'wide', 'രാഹുലേ, വെണ്ടർ കരാറിൽ നിർബന്ധമായി വേണ്ടത് എന്താണ്?'), ('V', 'V', 'നേഹേ, പണമിടപാട് വ്യവസ്ഥകൾ വ്യക്തമായിരിക്കണം.'), ('A', 'A', 'തീയതികൾ കൃത്യമായി ചേർക്കണോ?'), ('V', 'wide', 'ഡെലിവറി സമയവും ഇതിൽ ഉൾപ്പെടുത്തണം.'), ('V', 'V', 'കേരള സ്റ്റാമ്പ് ആക്ട് അനുസരിച്ച് ഒപ്പിടണം.'), ('A', 'wide', 'ഇനി മുതൽ ശ്രദ്ധയോടെ ചെയ്യാം.')],
 'വെണ്ടർ കരാർ\nനഷ്ടങ്ങൾ ഒഴിവാക്കും.', topics.CTAS['contract'][1], theme='new',
 cap_ml='വെണ്ടർ കരാറിൽ ഏതൊക്കെ കാര്യങ്ങൾ നിർബന്ധമായും ചേർക്കണം? ബിസിനസ് പങ്കാളികൾക്ക് ഇത് വളരെ ഉപകാരപ്പെടും. ഈ വീഡിയോ അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='What must be included in every vendor agreement? Share this important business tip with your friend who deals with suppliers.',
 cap_mg='Vendor contractil nirmandhamayi vende karyangal enthellam? Ee video business cheyyunna your friendinu ayachu kodukku.')
