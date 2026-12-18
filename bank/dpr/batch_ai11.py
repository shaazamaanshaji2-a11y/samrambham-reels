# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpt023', 'expansion', 'A', 'cafe', '3 കാര്യം: പ്രോജക്ട് റിപ്പോർട്ട്', [('A', 'wide', 'റോഷാ, പ്രോജക്ട് റിപ്പോർട്ട് റിജക്ട് ആകാതിരിക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യമായി, എല്ലാ കണക്കുകളും തമ്മിൽ പൊരുത്തമുണ്ടെന്ന് ഉറപ്പാക്കുക.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ടാമത്, തിരിച്ചടവ് ശേഷി കൃത്യമായി കണക്കാക്കി കാണിക്കണം.'), ('V', 'V', 'മൂന്നാമതായി, സിഎ സർട്ടിഫിക്കേഷനും ആവശ്യമായ രേഖകളും ചേർക്കുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ ഞാൻ ഇനി മുതൽ ശ്രദ്ധിക്കാം.')],
 'കണക്കുകൾ ഒത്തുപോകണം\nലോൺ നടപടികൾ എളുപ്പമാകും', topics.CTAS['dpr'][1], theme='tip',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ബിസിനസ് ലോണുകൾക്കും വിപുലീകരണങ്ങൾക്കും ഇത് എങ്ങനെ സഹായിക്കുന്നു എന്ന് നോക്കൂ. ഈ വീഡിയോ സ്വന്തമായി ബിസിനസ് നടത്തുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three important things to know when preparing a project report. See how this helps with business loans and expansions. Send this video to your friend who runs a business.',
 cap_mg='Project report thayarakkumbol arinjirikkenda moonnu pradhana karyangal. Business loanukalkkum vipulikarangalkkum ithu engane sahayıkkunnu ennu nokkoo. ee video swanthamayi business nadathunna suhruthinu ayachu kodukkoo.')

