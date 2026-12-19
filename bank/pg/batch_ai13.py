# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgt033', 'new_company_pg', 'B', 'cafe', '3 കാര്യം: ഗേറ്റ് വേ KYC എങ്ങനെ?', [('A', 'wide', 'റോഷാ, 3 കാര്യം: ഗേറ്റ് വേ KYC എങ്ങനെ ചെയ്യണം?'), ('V', 'V', 'ആൽവിനേ, ഓൺലൈൻ പേയ്മെന്റിന് എല്ലാ കമ്പനികളും കെওয়ൈസി ചെയ്യണം.'), ('A', 'A', 'എന്തൊക്കെയാണ് ഇതിൽ പ്രധാനമായും പരിശോധിക്കുന്നത്?'), ('V', 'wide', 'കമ്പനിയുടെ രജിസ്ട്രേഷൻ രേഖകളും പാനും ബാങ്ക് വിവരങ്ങളും.'), ('V', 'V', 'സി കെ വൈ സി വിവരങ്ങൾ ഉണ്ടെങ്കിൽ നടപടികൾ വേഗത്തിലാകാം.'), ('A', 'wide', 'ഈ വിവരങ്ങൾ നേരത്തെ തന്നെ കരുതി വെക്കുന്നത് നല്ലാതാണ്.')],
 'കെওয়ൈസി നടപടികൾ പൂർത്തിയായാൽ\nപണമിടപാടുകൾ വേഗത്തിൽ നടക്കും.', topics.CTAS['pg'][1], theme='tip',
 cap_ml='കമ്പനികൾക്ക് പേയ്മെന്റ് ഗേറ്റ് വേ കെওয়ൈസി ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? ഈ വിവരം പുതിയ കമ്പനി തുടങ്ങിയ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What should companies watch out for during payment gateway KYC? Send this info to your friend who started a new company.',
 cap_mg='Companies-nu payment gateway KYC cheyyumbol entokke sraddhikkanam? EE vivaram puthiya company thudangiya kuttukaranu ayachu kodukku.')

