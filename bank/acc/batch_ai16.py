# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd036', 'notice_holder', 'B', 'office', 'മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ\nചെയ്യാമോ?', [('A', 'wide', 'രാഹുലേ, മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, പറ്റും, പക്ഷെ മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും.'), ('A', 'A', 'അതായത് പഴയ കണക്കുകൾ നൽകാൻ സമയപരിധി ഉണ്ടോ?'), ('V', 'wide', 'അതെ, മൂന്ന് വർഷമാണ് പരിധി എന്ന് ഓർക്കുക.'), ('V', 'V', 'പെട്ടെന്ന് തന്നെ ബാക്കി വന്ന റിട്ടേണുകൾ തീർക്കണം.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ എൻറെ അക്കൗണ്ടന്റ് വഴി ശരിയാക്കാം.')],
 'മുടങ്ങിയ കണക്കുകൾ ഉടൻ\nതീർക്കുക സുഹൃത്തേ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='പഴയ ജിഎസ്ടി റിട്ടേണുകൾ മൂന്ന് വർഷത്തിനുള്ളിൽ ഫയൽ ചെയ്യണം.',
 cap_en='Old GST returns must be filed within three years.',
 cap_mg='Pazhaya GST returns moonu varshathinu ullil file cheyyanam.')

duo('act037', 'freelancer_itr', 'B', 'cafe', '3 കാര്യം: ഫ്രീലാൻസർ ഐടിആർ ഫയൽ ചെയ്യാൻ', [('A', 'wide', 'റോഷാ, ഫ്രീലാൻസർക്ക് ഐടിആർ ഫയൽ ചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ആൽവിനേ, മൂന്ന് പ്രധാന കാര്യങ്ങളാണ് ശ്രദ്ധിക്കേണ്ടത്.'), ('A', 'A', 'ആദ്യം എന്താണ് നോക്കേണ്ടത്?'), ('V', 'wide', 'ബാങ്ക് സ്റ്റേറ്റ്മെൻ്റും ഇൻകം പ്രൂഫും കരുതുക.'), ('V', 'V', 'പിന്നെ ടാക്സ് വർഷത്തിലെ കണക്കുകൾ കൃത്യമാക്കുക.'), ('A', 'wide', 'ഇത് എനിക്ക് വളരെ ഉപകാരപ്രദമായി.')],
 'ഫ്രീലാൻസർ ഐടിആർ\nകൃത്യമായി ഫയൽ ചെയ്യുക', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസർമാർ ഐടിആർ ഫയൽ ചെയ്യുമ്പോൾ ഈ കാര്യങ്ങൾ ഓർക്കുക.',
 cap_en='Keep these things in mind while filing freelancer ITR.',
 cap_mg='Freelancers ITR file cheyumbol ee karyangal orkkuka.')

