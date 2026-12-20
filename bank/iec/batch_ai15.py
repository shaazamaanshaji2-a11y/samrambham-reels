# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied031', 'first_exporter', 'A', 'office', 'ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി\nവേണോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി വേണോ?'), ('V', 'V', 'നേഹേ, അതെ, സാധനങ്ങൾ പുറത്തേക്ക് അയക്കാൻ ഐഇസി വേണം.'), ('A', 'A', 'ഇത് എന്തിനാണ് ചോദിക്കുന്നത്?'), ('V', 'wide', 'കസ്റ്റംസും ബാങ്കുകളും ഇത് ചോദിക്കും.'), ('V', 'V', 'ഇത് ബിസിനസ് പാനുമായി ബന്ധിപ്പിച്ച പത്ത് അക്ക കോഡാണ്.'), ('A', 'wide', 'ഞാൻ ഇത് ഉടൻ തന്നെ എടുക്കാം.')],
 'ഐഇസി ഇല്ലാതെ\nഎക്സ്പോർട്ട് നടക്കില്ല', topics.CTAS['iec'][1], theme='crm',
 cap_ml='ബിസിനസ് ചെയ്യുമ്പോൾ ലൈസൻസും ജിഎസ്ടിയും വളരെ പ്രധാനമാണ്. ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യുമ്പോൾ ഐഇസി എടുക്കുന്നത് എങ്ങനെയെന്ന് നോക്കൂ. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Licence and GST are important for business. Check how to get IEC for exporting. Send this to a friend.',
 cap_mg='Bisines cheyyumbol licenceum GSTum valare pradhanamam. Aadyamayi export cheyyumbol IEC edukunnathu enganeyennu nookku. Ee vivaram koottukarkku ayachu kodukku.')

duo('ied032', 'spice_trade', 'B', 'teashop', 'ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'വിഷ്ണൂ, ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'അനൂ, ആദ്യം ഐഇസി കോഡ് നിർബന്ധമായും എടുക്കണം.'), ('A', 'A', 'ഇത് എവിടെ നിന്നാണ് കിട്ടുന്നത്?'), ('V', 'wide', 'ഡിജിഎഫ്ടി പോർട്ടലിൽ അപേക്ഷിച്ചാൽ പത്ത് അക്ക കോഡ് കിട്ടും.'), ('V', 'V', 'കസ്റ്റംസ് ക്ലിയറൻസിന് ഇത് തീർച്ചയായും ആവശ്യമാണ്.'), ('A', 'wide', 'ശരി, ഞാൻ ഇത് ഉടൻ ശരിയാക്കാം.')],
 'കസ്റ്റംസിനായി ഐഇസി\nകൈവശം കരുതുക', topics.CTAS['iec'][0], theme='faq',
 cap_ml='ഗൾഫിലേക്ക് സാധനങ്ങൾ അയക്കാൻ ലൈസൻസും ജിഎസ്ടിയും വേണം. മസാല കയറ്റി അയക്കാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം? ഈ വിവരം അറിയേണ്ട സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Exporting to the Gulf needs licence and GST. What to note for sending spices? Send this to the friend who needs it.',
 cap_mg='Gulfilleku sadhanam ayakkan licenceum GSTum venam. Masala kayati ayakkan entokke shraddikkanam? Ee vivaram ariyenda suhruthinu ayachu kodukku.')

duo('iet033', 'first_import', 'A', 'shop', '3 കാര്യം: ആദ്യ ഇംപോർട്ടിൽ\nശ്രദ്ധിക്കേണ്ടത്!', [('A', 'wide', 'സുരേഷേ, ആദ്യ ഇംപോർട്ടിൽ ശ്രദ്ധിക്കേണ്ടത് എന്ത്?'), ('V', 'V', 'ബിനൂ, ആദ്യമായി ഇംപോർട്ട് ചെയ്യുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ അറിയണം.'), ('A', 'A', 'ഏതൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('V', 'wide', 'ഐഇസി എടുത്ത ശേഷം എച്ച് എസ് കോഡ് കണ്ടെത്തണം.'), ('V', 'V', 'പിന്നെ ലാൻഡഡ് കോസ്റ്റും കസ്റ്റംസ് ക്ലിയറൻസും നോക്കണം.'), ('A', 'wide', 'ഇത് മനസ്സിലാക്കാൻ വളരെ എളുപ്പമാണ്.')],
 'ഇംപോർട്ട് ചെയ്യുമ്പോൾ\nശ്രദ്ധയോടെ നീങ്ങുക', topics.CTAS['iec'][1], theme='tip',
 cap_ml='ഇംപോർട്ട് ചെയ്യുമ്പോൾ ജിഎസ്ടിയും ലൈസൻസും പ്രധാനമാണ്. ആദ്യ ഇംപോർട്ടിൽ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെ? ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='GST and licence are important when importing. What are the key things in first import? Send this to your business friend.',
 cap_mg='Import cheyyumbol GSTum licenceum pradhanamam. Aadyam importil shraddikkenda pradhana karyangal entokke? Ee vivaram bisines cheyyunna suhruthinu ayachu kodukku.')

