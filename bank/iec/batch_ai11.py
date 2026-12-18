# iec: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied020', 'first_exporter', 'B', 'office', 'ആദ്യമായി വിദേശത്തേക്ക് എക്സ്പോർട്ട്\nചെയ്യാൻ ഐഇസി വേണോ?', [('A', 'wide', 'രാഹുലേ, വിദേശത്തേക്ക് സാധനങ്ങൾ എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി നിർബന്ധമാണോ?'), ('V', 'V', 'നേഹേ, അതെ, ബിസിനസ്സ് ആവശ്യത്തിന് എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി നിർബന്ധമാണ്.'), ('A', 'A', 'ഇത് എവിടെ നിന്നാണ് എടുക്കേണ്ടത്?'), ('V', 'wide', 'ഡിജിഎഫ്ടി പോർട്ടൽ വഴി പാൻ കാർഡ് ഉപയോഗിച്ച് ഐഇസി എടുക്കാം.'), ('V', 'V', 'വർഷത്തിൽ ഒരിക്കൽ ഏപ്രിൽ-ജൂൺ മാസങ്ങളിൽ ഇത് സൗജന്യമായി അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'A', 'അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ എന്തെങ്കിലും പ്രശ്നം വരുമോ?'), ('V', 'wide', 'അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ ഐഇസി താൽക്കാലികമായി റദ്ദാകും.'), ('A', 'wide', 'എന്നാൽ വേഗം തന്നെ ഐഇസി എടുക്കാൻ അപേക്ഷിക്കാം.')],
 'എക്സ്പോർട്ട് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['iec'][1], theme='faq',
 cap_ml='ബിസിനസ്സ് ആവശ്യത്തിന് എക്സ്പോർട്ട് ചെയ്യുമ്പോൾ ഐഇസി നിർബന്ധമാണ്. ഡിജിഎഫ്ടി പോർട്ടൽ വഴി ഇത് സ്വന്തമാക്കാം. ഇത് നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='IEC is mandatory for commercial exports from India. Obtain it via the DGFT portal using your business PAN. Send this to a friend.',
 cap_mg='Business aavasyathinnu export cheyyumbol IEC nirbandhamaanu. DGFT portal vazhi ithu edukkam. Send this to a friend.')

duo('ied021', 'handicraft_export', 'B', 'shop', 'ഗൾഫിലേക്ക് കരകൗശല വസ്തുക്കൾ അയക്കാൻ\nഐഇസി വേണോ?', [('A', 'wide', 'സുരേഷേ, ഗൾഫിലേക്ക് കച്ചവടത്തിനായി സാധനങ്ങൾ അയക്കുമ്പോൾ ഐഇസി വേണോ?'), ('V', 'V', 'ബിനൂ, അതെ, കസ്റ്റംസ് വഴിയുള്ള കമേഴ്സ്യൽ എക്സ്പോർട്ടിന് ഐഇസി വേണം.'), ('A', 'A', 'വ്യക്തിഗത ആവശ്യത്തിന് അയക്കുമ്പോഴും വേണമെന്നുണ്ടോ?'), ('V', 'wide', 'ഇല്ല, വ്യക്തിഗത ആവശ്യങ്ങൾക്കുള്ള സാധനങ്ങൾക്ക് ഐഇസി വേണ്ട.'), ('V', 'V', 'പക്ഷെ കച്ചവടത്തിന് ബാങ്ക് വഴിയും കസ്റ്റംസ് വഴിയും ഐഇസി വേണം.'), ('A', 'A', 'ഒരു പാൻ കാർഡിൽ എത്ര ഐഇസി എടുക്കാൻ സാധിക്കും?'), ('V', 'wide', 'ഒരു പാൻ കാർഡിൽ ഒരു ഐഇസി കോഡ് മാത്രമേ ലഭിക്കൂ.'), ('A', 'wide', 'ശരിയാണ്, എന്നെനിക്ക് പോർട്ടൽ വഴി അപേക്ഷിക്കാം.')],
 'ഐഇസി കൃത്യമായി\nഅപ്ഡേറ്റ് ചെയ്യൂ', topics.CTAS['iec'][1], theme='crm',
 cap_ml='വിദേശത്തേക്ക് കച്ചവട ആവശ്യത്തിന് ഉൽപ്പന്നങ്ങൾ അയക്കാൻ ഐഇസി കോഡ് വേണം. വ്യക്തിഗത ആവശ്യങ്ങൾക്ക് ഇതിന്റെ ആവശ്യമില്ല. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Learn about IEC requirements for exporting goods from Kerala. Personal shipments are exempt. What questions do you have about IEC?',
 cap_mg='Videshathekku kachavada aavasyathinnu goods ayakkan IEC venam. Ningalude doubts comment cheyyu.')
