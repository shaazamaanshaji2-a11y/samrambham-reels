# iec: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied001', 'spice_trade', 'A', 'shop', 'ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'സുരേഷേ, ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ബിനൂ, ഐഇസി, HS കോഡ്, ബിൽ ഓഫ് എന്റ്രി, ഇൻവോയ്സ്, പാക്കിംഗ് ലിസ്റ്റ്, ലേബൽ എല്ലാം വേണം.'), ('A', 'A', 'ഹെ, ഐഇസി കിട്ടിയാൽ തന്നെ എല്ലാം പൂർത്തിയാകുമോ?'), ('V', 'wide', 'ഇല്ല, കസ്റ്റംസ് ക്ലിയറൻസിന് കൂടുതൽ രേഖകൾ, വിലയും ഡ്യൂട്ടി കണക്കും വേണം.'), ('V', 'V', 'HS കോഡിൽ ഡ്യൂട്ടി, സുസൈസ്, IGST എന്നിവ മാറുന്നു; അതിനാൽ മുൻകൂട്ടി കണക്കാക്കണം.'), ('A', 'wide', 'ഇപ്പോള്\u200d ഐഇസി അപേക്ഷിക്കാം, പാക്കിംഗ് ലിസ്റ്റും HS കോഡും തയ്യാറാക്കാം.')],
 'ഐഇസി ഇല്ലാതെ\nകസ്റ്റംസ് തടസ്സം', topics.CTAS['iec'][0], theme='new',
 cap_ml='ഐഇസി ഇല്ലാതെ മസാല അയക്കാൻ ബുദ്ധിമുട്ട്. ലൈസൻസ്, GST, FSSAI എല്ലാം സജ്ജമാക്കണം. സുഹൃത്തിനോട് പങ്കിടൂ?',
 cap_en='Without IEC, exporting spice to Gulf is tough. Ensure licence, GST, FSSAI are in order. Share with a friend?',
 cap_mg='IEC illathe Gulfil spice export cheyyan kaaryam. Licence, GST, FSSAI ready aakkanam. Friend-ne share cheyyu?')

duo('ied002', 'service_export', 'B', 'office', 'സർവീസ് എക്സ്പോർട്ടിന് ഐഇസി വേണോ?', [('A', 'wide', 'രാഹുലേ, സർവീസ് എക്സ്പോർട്ടിന് ഐഇസി വേണോ?'), ('V', 'V', 'നേഹേ, കഴിയില്ല, പക്ഷേ ഫെറൻഡ് ട്രേഡ് പോളിസിയിൽ നിന്ന് നേട്ടം ലഭിക്കാനായി വേണം.'), ('A', 'A', 'അതായത്, എപ്പോള്\u200d ഐഇസി വേണം?'), ('V', 'wide', 'സേവനം നല്\u200dകുന്ന തീയതി തന്നെ, ബില്ലിംഗ് ചെയ്യുന്നതിന് മുമ്പ്.'), ('V', 'V', 'പഴയ SEIS നിർത്തി, ഇനി 7% കാഷ് പ്രോത്സാഹനം ഇല്ല.'), ('A', 'wide', 'അതുകൊണ്ട് ബില്ലിംഗ് തീയതി മുൻപ് IEC അപേക്ഷിക്കാം.')],
 'സേവനം നല്\u200dകുമ്പോള്\u200d\nIEC ആവശ്യമാണ്', topics.CTAS['iec'][0], theme='faq',
 cap_ml='സേവന എക്സ്പോർട്ടിന് IEC നിർബന്ധമാണ്. പോളിസി മാറ്റം ശ്രദ്ധിക്കണം. സുഹൃത്തിനെ അറിയിക്കൂ?',
 cap_en='IEC is required for service export. Keep up with policy changes. Tell a friend?',
 cap_mg='Service export-il IEC avashyappettu. Policy changes kurichu ariyichu. Friend-ne cheyyu?')

duo('iet003', 'first_exporter', 'A', 'home', 'ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി\nവേണോ?', [('A', 'wide', 'അരുണേ, ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി വേണോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, 10‑digit IEC ആണ് ആവശ്യമായത്, PAN‑നോട് ലിങ്ക് ചെയ്തിരിക്കുന്നു.'), ('A', 'A', 'ഒരു പെൻറ് മാത്രമോ?'), ('V', 'wide', 'ഒന്നേ ഒരു IEC, പക്ഷേ ഓരോ വർഷവും ഏപ്രിൽ‑ജൂൺ ഇടയിൽ അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'V', 'അപ്ഡേറ്റ് ചെയ്യാതെയെങ്കിൽ ഡീആക്റ്റിവേറ്റ് ആകും, ബാങ്കും കസ്റ്റംസും ചോദിക്കും.'), ('A', 'wide', 'അതിനാൽ ഏപ്രിൽ‑ജൂൺ വരെ അപ്ഡേറ്റ് ചെയ്യാൻ നോക്കാം.')],
 'IEC അപ്ഡേറ്റ് ഇല്ലാതെ\nബാങ്കും കസ്റ്റംസും ചോദിക്കും', topics.CTAS['iec'][0], theme='tip',
 cap_ml='ആദ്യ എക്സ്പോർട്ടിന് IEC അത്യാവശ്യമാണ്. ഓരോ വർഷവും അപ്ഡേറ്റ് ചെയ്യണം. സുഹൃത്തിനെ അറിയിക്കൂ?',
 cap_en='IEC is essential for first export. Update yearly. Let a friend know?',
 cap_mg='First export-il IEC avashyappettu. Varshathil update cheyyan. Friend-ne cheyyu?')

