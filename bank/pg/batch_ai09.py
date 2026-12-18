# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgt022', 'new_company_pg', 'B', 'teashop', '3 കാര്യം: ഗേറ്റ്\u200cവേ അപേക്ഷ നൽകാൻ', [('A', 'wide', 'വിഷ്ണൂ, പുതിയ കമ്പനിക്ക് ഗേറ്റ്\u200cവേ എടുക്കുമ്പോൾ പ്രധാനമായും എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അനൂ, ആദ്യം കമ്പനിയുടെ പാൻ കാർഡും ഇൻകോർപ്പറേഷൻ രേഖകളും റെഡിയാക്കണം.'), ('A', 'A', 'രണ്ടാമതായി എന്ത് വേണം?'), ('V', 'wide', 'ഡയറക്ടർമാരുടെ വിവരങ്ങളും ഓതറൈസേഷനും കൃത്യമായി നൽകുക.'), ('V', 'V', 'മൂന്നാമത്, കമ്പനിയുടെ പേരിൽ തന്നെ സെറ്റിൽമെന്റ് ബാങ്ക് അക്കൗണ്ട് ഉണ്ടായിരിക്കണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഞാൻ ശ്രദ്ധിക്കാം.')],
 'രേഖകൾ എല്ലാം\nകൃത്യമായി സൂക്ഷിക്കുക', topics.CTAS['pg'][0], theme='tip',
 cap_ml='കമ്പനി രജിസ്റ്റർ ചെയ്തവർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കാൻ മൂന്ന് പ്രധാന കാര്യങ്ങൾ അറിയാം. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things to know for registered companies getting a payment gateway. Send this to a business friend.',
 cap_mg='Company register cheythavarkku payment gateway edukkan moonnu pradhana karyangal ariyam. Ithu ningalude business koottukarkku ayachukodukku.')

