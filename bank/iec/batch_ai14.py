# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied028', 'first_exporter', 'A', 'office', 'ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി\nവേണോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി വേണോ?'), ('V', 'V', 'നേഹേ, സാധനങ്ങൾ കയറ്റി അയക്കാൻ ഐഇസി നിർബന്ധമാണ്.'), ('A', 'A', 'ഇത് എവിടെ നിന്നാണ് കിട്ടുന്നത്?'), ('V', 'wide', 'ഡിജിഎഫ്റ്റി പോർട്ടലിൽ ബിസിനസ് പാൻ നമ്പറുമായി ലിങ്ക് ചെയ്യാം.'), ('V', 'V', 'ഇത് പത്ത് അക്കമുള്ള ഇമ്പോർട്ട് എക്സ്പോർട്ട് കോഡ് ആണ്.'), ('A', 'A', 'ഇത് പിന്നീട് പുതുക്കണോ?'), ('V', 'wide', 'വർഷം തോറും ഏപ്രിൽ മുതൽ ജൂൺ വരെ ഓൺലൈൻ വഴി അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'wide', 'ശരി, ഞാൻ ഇത് ഉടൻ ചെയ്യാം.')],
 'ഐഇസി വർഷം തോറും\nഓൺലൈൻ വഴി അപ്ഡേറ്റ് ചെയ്യണം', topics.CTAS['iec'][0], theme='faq',
 cap_ml='ആദ്യമായി എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി ആവശ്യമാണോ? പത്ത് അക്കമുള്ള ഈ കോഡ് എങ്ങനെ എടുക്കാം എന്ന് നോക്കാം. ഈ വിവരം കയറ്റുമതി ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you need an IEC for your first export? Let us check how to get this ten-digit code. Send this useful information to your friend who is into exports.',
 cap_mg='Aadhyamayi export cheyyan IEC veno? Pathu akkamulla ee code engane edukkam ennu nokkam. Ee vivaram export cheyyunna koottukaranu ayachu kodukkoo.')

duo('ied029', 'spice_trade', 'B', 'shop', 'ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'സുരേഷേ, ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ബിനൂ, ഐഇസി കോഡ് ഉണ്ടെങ്കിൽ മാത്രമേ സാധനങ്ങൾ അയക്കാൻ സാധിക്കൂ.'), ('A', 'A', 'ഇതിന് വേറെ ലൈസൻസുകൾ വേണോ?'), ('V', 'wide', 'കയറ്റുമതി ചെയ്യുമ്പോൾ കസ്റ്റംസ് ബാങ്ക് രേഖകൾ ആവശ്യപ്പെടാം.'), ('V', 'V', 'ബിസിനസ് പാൻ ഉപയോഗിച്ചാണ് ഐഇസി രജിസ്റ്റർ ചെയ്യുന്നത്.'), ('A', 'A', 'വ്യക്തിഗത ആവശ്യങ്ങൾക്ക് ഇത് വേണോ?'), ('V', 'wide', 'സ്വന്തം ആവശ്യങ്ങൾക്ക് കൊണ്ടുപോകുന്നതിന് ഐഇസി ആവശ്യമില്ല.'), ('A', 'wide', 'വിവരങ്ങൾ മനസ്സിലായി, നന്ദി.')],
 'വ്യക്തിഗത ആവശ്യങ്ങൾക്ക്\nഐഇസി ആവശ്യമില്ല', topics.CTAS['iec'][1], theme='crm',
 cap_ml='ഗൾഫിലേക്ക് മസാല അയക്കാൻ എന്തൊക്കെ വേണം? കയറ്റുമതി ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാം. വിദേശത്തേക്ക് സാധനങ്ങൾ അയക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What do you need to send spices to the Gulf? Let us know the important things to keep in mind while exporting. Send this to a friend who sends goods abroad.',
 cap_mg='Gulfilote masala ayakkan entokke venam? Kayatumathi cheyyumbol shraddhikkenda pradhana karyangal entokkeyanennu ariyam. Videshatheku sadhanangal ayakkunna koottukaranu ithu ayachu kodukkoo.')

duo('iet030', 'first_import', 'B', 'hotellobby', 'ആദ്യ ഇംപോർട്ടിൽ ശ്രദ്ധിക്കേണ്ടത്\nഎന്ത്?', [('A', 'wide', 'ജെയ്സൺ, ആദ്യ ഇംപോർട്ടിൽ ശ്രദ്ധിക്കേണ്ടത് എന്ത്?'), ('V', 'V', 'നീതൂ, ഐഇസി എടുത്തതുകൊണ്ട് മാത്രം ജോലി തീരുന്നില്ല.'), ('A', 'A', 'പിന്നെ എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('V', 'wide', 'സാധനങ്ങൾ എത്തുന്നതിന് മുൻപ് എച്ച്എസ് കോഡ് കണ്ടെത്തണം.'), ('V', 'V', 'കസ്റ്റംസ് ക്ലിയറൻസിനായി ഐസ്ഗേറ്റ് പോർട്ടലിൽ ബില്ല് ഫയൽ ചെയ്യണം.'), ('A', 'A', 'ഇതിന് വൈകിയാൽ എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('V', 'wide', 'വൈകിയാൽ ഓരോ ദിവസവും അധിക സ്റ്റോറേജ് ചാർജ് നൽകേണ്ടി വരും.'), ('A', 'wide', 'ഞാൻ ഇത് മുൻകൂട്ടി നോക്കാം.')],
 'ഇറക്കുമതിക്ക് മുൻപ്\nഎച്ച്എസ് കോഡ് കണ്ടെത്തുക', topics.CTAS['iec'][0], theme='tip',
 cap_ml='ആദ്യമായി സാധനങ്ങൾ ഇറക്കുമതി ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം? കസ്റ്റംസ് ക്ലിയറൻസും മറ്റ് കാര്യങ്ങളും അറിയാം. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഈ വിവരം അയച്ചു കൊടുക്കൂ.',
 cap_en='What should you watch out for during your first import? Know about customs clearance and other things. Send this information to a friend starting a new business.',
 cap_mg='Aadhya importil shraddhikkendathu enthannu? Customs clearance matrum matru karyangalum ariyam. Puthiya business thudangunna koottukaranu ee vivaram ayachu kodukkoo.')

