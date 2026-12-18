# nri: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrd026', 'nri_investing', 'A', 'cafe', 'നാട്ടിലെ ബിസിനസിൽ വിദേശത്തിരുന്ന് പണം\nമുടക്കാൻ നിയമപരമായ തടസ്സമുണ്ടോ?', [('A', 'wide', 'റോഷാ, ഗൾഫിലിരുന്ന് നാട്ടിലെ കമ്പനിയിൽ ഷെയർ വാങ്ങിയാൽ ഫെമ നിയമങ്ങൾ ബാധകമാണോ?'), ('V', 'V', 'ആൽവിനേ, അതെ, ഫെമ ചട്ടപ്രകാരം റിസർവ് ബാങ്ക് പോർട്ടലിൽ കൃത്യമായ ഫോമുകൾ നൽകണം.'), ('A', 'A', 'റിപ്പോർട്ടിംഗ് വൈകിയാൽ പ്രശ്നമാകുമോ?'), ('V', 'wide', 'ഷെയർ നൽകിയാൽ 30 ദിവസത്തിനകം എഫ്സിജിപിആർ ഫോം ബാങ്ക് വഴി അയക്കണം.'), ('V', 'V', 'അതുപോലെ എഫ്എൽഎ റിട്ടേൺ ജൂലൈ 15-നകം സമർപ്പിക്കേണ്ടതുണ്ട്.'), ('A', 'wide', 'എന്നാൽ ഇപ്പോൾ തന്നെ ഓഡിറ്ററുമായി സംസാരിക്കാം.')],
 'നാട്ടിൽ പണം മുടക്കുന്ന\nപ്രവാസിക്ക് ഇത് അയക്കൂ', topics.CTAS['nri'][0], theme='crm',
 cap_ml='പ്രവാസികൾ നാട്ടിലെ കമ്പനികളിൽ ഇൻവെസ്റ്റ് ചെയ്യുമ്പോൾ ഫെമ ചട്ടങ്ങളും എഫ്സിജിപിആർ റിപ്പോർട്ടിംഗും നിർബന്ധമാണ്. കേരളത്തിൽ കമ്പനി ഇൻവെസ്റ്റ്മെന്റ് പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാർക്ക് അയക്കൂ.',
 cap_en='NRIs investing in Indian companies must ensure FEMA compliance and timely FC-GPR filing through banks. Share this with your NRI friends investing in Kerala.',
 cap_mg='Pravaasikal naattile companykallil invest cheyyumbol FEMA chattangal paalikkanam. Ee visadhaarambham share cheyyoo.')
