# iec: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied046', 'first_exporter', 'B', 'office', 'നിങ്ങളുടെ ബിസിനസിന് സ്വന്തമായി ഐഇസി\nകോഡ് ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, കേരളത്തിൽ നിന്ന് വിദേശത്തേക്ക് ഉൽപ്പന്നങ്ങൾ എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി വേണോ?'), ('V', 'V', 'നേഹേ, അതെ, ഡിജിഎഫ്ടി നൽകുന്ന പത്തക്ക ഐഇസി കോഡ് കസ്റ്റംസിനും ബാങ്കിനും നിർബന്ധമാണ്.'), ('A', 'A', 'ഇതിന് കാലാവധി ഉണ്ടാകുമോ?'), ('V', 'wide', 'കാലാവധി കഴിയില്ല, പക്ഷേ എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെ അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'V', 'അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ ഐഇസി കോഡ് ഡീആക്റ്റിവേറ്റ് ആകാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'എങ്കിൽ ഡീആക്റ്റിവേറ്റ് ആകാതെ കൃത്യമായി ഇക്കൊല്ലം തന്നെ അപ്ഡേറ്റ് ചെയ്യാം.')],
 'എക്സ്പോർട്ട് ചെയ്യും മുൻപ്\nഐഇസി അപ്ഡേറ്റ് ചെയ്യൂ', topics.CTAS['iec'][1], theme='faq',
 cap_ml='കേരളത്തിൽ നിന്ന് എക്സ്പോർട്ട് ബിസിനസ് തുടങ്ങാൻ ഡിജിഎഫ്ടി നൽകുന്ന പത്തക്ക ഐഇസി നിർബന്ധമാണ്. നിങ്ങളുടെ പാൻ കാർഡുമായി ബന്ധിപ്പിച്ചാണ് ഇത് ലഭിക്കുന്നത്. വിദേശത്തേക്ക് അയക്കാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Import Export Code is required for exporting goods. Ensure your IEC is updated annually between April and June on DGFT portal. Share this video with a friend starting export business.',
 cap_mg='Kerala-il ninnu export thudangan IEC code nirbandham aanu. Ennaal ithu ellavarshavum update cheyyanam. Export thudangan agrahikkunna suhruthinithu ayachu kodukku.')

duo('ied047', 'first_import', 'A', 'shop', 'വിദേശത്ത് നിന്ന് ബിസിനസിന് ഇംപോർട്ട്\nചെയ്യാൻ പ്ലാനുണ്ടോ?', [('A', 'wide', 'സുരേഷേ, ആദ്യമായി തുണിത്തരങ്ങൾ ഇംപോർട്ട് ചെയ്യുമ്പോൾ കസ്റ്റംസിൽ തടസ്സം വരാൻ സാധ്യതയുണ്ടോ?'), ('V', 'V', 'ബിനൂ, എച്ച്എസ് കോഡ്, ബിസിഡി, ഐജിഎസ്ടി, ബിഐഎസ് നിയമങ്ങൾ എന്നിവ ആദ്യം പരിശോധിക്കണം.'), ('A', 'A', 'തുറമുഖത്ത് സാധനം എത്തുന്നതിന് മുൻപ് തന്നെ ബിൽ ഓഫ് എൻട്രി നൽകണോ?'), ('V', 'wide', 'അതെ, കപ്പൽ എത്തുന്നതിന് മുൻപ് ഐസ്ഗേറ്റ് വഴി ബിൽ ഓഫ് എൻട്രി ഫയൽ ചെയ്യണം.'), ('V', 'V', 'വൈകിയാൽ തുറമുഖത്ത് ഡെമറേജ് ചാർജുകളും മറ്റ് ചെലവുകളും വർദ്ധിക്കും.'), ('A', 'wide', 'എന്നാൽ ഓർഡർ കൊടുക്കുന്നതിന് മുൻപ് തന്നെ എല്ലാ വിവരങ്ങളും പരിശോധിക്കാം.')],
 'ഇംപോർട്ട് തുടങ്ങും മുൻപ്\nനിയമങ്ങൾ മനസ്സിലാക്കൂ', topics.CTAS['iec'][0], theme='crm',
 cap_ml='ഇംപോർട്ട് ചെയ്യുമ്പോൾ ഐഇസി മാത്രം പോരാ. ഉൽപ്പന്നത്തിന്റെ എച്ച്എസ് കോഡ്, ബിഐഎസ് മാനദണ്ഡങ്ങൾ, ഐസ്ഗേറ്റ് വഴി ബിൽ ഓഫ് എൻട്രി എന്നിവ കൃത്യമായി ശ്രദ്ധിക്കണം. ഇംപോർട്ട് ചെയ്യാൻ ആഗ്രഹിക്കുന്ന പ്രവാസി സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Import clearance requires proper HS code check, BCD, IGST calculation and timely Bill of Entry filing on ICEGATE. Send this to a friend in the Gulf planning to import.',
 cap_mg='Import cheyyumpol IEC mathram pora. HS code, duty, ICEGATE Bill of Entry ellam nokkanam. Gulf-il ulla suhruthinithu ayachu kodukku.')

duo('iet048', 'service_export', 'A', 'office', '3 കാര്യം: സർവീസ് എക്സ്പോർട്ട്\nചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്!', [('A', 'wide', 'രാഹുലേ, വിദേശ ക്ലയന്റുകൾക്ക് സോഫ്റ്റ്\u200cവെയർ സേവനങ്ങൾ നൽകുമ്പോൾ ഐഇസി ആവശ്യമുണ്ടോ?'), ('V', 'V', 'നേഹേ, വിദേശ വ്യാപാര നയപ്രകാരമുള്ള ആനുകൂല്യങ്ങൾ വേണമെങ്കിൽ ഐഇസി നിർബന്ധമാണ്.'), ('A', 'A', 'ഐഇസി എന്ന് എടുക്കണം?'), ('V', 'wide', 'സേവനം നൽകുന്ന തീയതിക്ക് മുൻപ് തന്നെ ഐഇസി എടുത്തിരിക്കണം.'), ('V', 'V', 'ബില്ലിംഗ് കഴിഞ്ഞ ശേഷമാണ് ഐഇസി എടുക്കുന്നതെങ്കിൽ ആ ആനുകൂല്യം ലഭിക്കില്ല.'), ('A', 'wide', 'ശരിയാണ്, ക്ലയന്റിന് ബില്ല് നൽകുന്നതിന് മുൻപ് തന്നെ ഐഇസി എടുക്കാം.')],
 'സേവനം നൽകുന്നതിന് മുൻപ്\nഐഇസി കൈവശം കരുതൂ', topics.CTAS['iec'][1], theme='tip',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ അല്ലെങ്കിൽ മറ്റ് സർവീസുകൾ വിദേശത്തേക്ക് നൽകുമ്പോൾ ഡിജിഎഫ്ടി ആനുകൂല്യങ്ങൾക്കായി ഐഇസി വേണം. ബില്ലിംഗ് നടത്തുന്ന തീയതിയിൽ തന്നെ ഐഇസി ഉണ്ടായിരിക്കണം. ഫ്രീലാൻസ് ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Service exporters need an IEC before rendering services to claim Foreign Trade Policy benefits. Make sure it is active before billing foreign clients. Share this with your friends.',
 cap_mg='Foreign clients-nu service kodukkumpol FTP benefits kittan IEC vendivarum. Service nalkunna datil thanne IEC undayirikkanam. Ithu ninkalude suhruthin ayachu kodukku.')

