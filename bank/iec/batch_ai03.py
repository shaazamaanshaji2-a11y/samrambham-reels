# iec: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied007', 'spice_trade', 'B', 'teashop', 'വിദേശത്തേക്ക് സാധനങ്ങൾ അയക്കാൻ ഐഇസി\nനിർബന്ധമാണോ?', [('A', 'wide', 'വിഷ്ണൂ, ഗൾഫിലേക്ക് കുറച്ച് മസാലപ്പൊടികൾ എക്സ്പോർട്ട് ചെയ്യാൻ ഐഇസി നിർബന്ധമാണോ?'), ('V', 'V', 'അനൂ, അതെ, കസ്റ്റംസ് വഴിയും ബാങ്ക് വഴിയും വിദേശത്തേക്ക് സാധനങ്ങൾ അയക്കാൻ ഐഇസി വേണം.'), ('A', 'A', 'ഇത് എവിടെ നിന്നാണ് എടുക്കേണ്ടത്?'), ('V', 'wide', 'ഡിജിഎഫ്ടി പോർട്ടൽ വഴി പാൻ കാർഡ് ഉപയോഗിച്ച് പത്തു അക്ക നമ്പർ എടുക്കാം.'), ('V', 'V', 'ഇതിന് കാലാവധി ഇല്ലെങ്കിലും എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെ അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'wide', 'എന്നാൽ അയക്കുന്നതിന് മുൻപ് തന്നെ ഞാൻ ഇത് അപ്ഡേറ്റ് ചെയ്തു വെക്കാം.')],
 'ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന്\nഈ വിവരങ്ങൾ അയച്ചു കൊടുക്കൂ', topics.CTAS['iec'][1], theme='crm',
 cap_ml='ബിസിനസ് പാൻ കാർഡ് ഉപയോഗിച്ച് ഡിജിഎഫ്ടി പോർട്ടൽ വഴി പത്തക്ക ഐഇസി എടുക്കാം. എല്ലാ വർഷവും ഏപ്രിൽ-ജൂൺ മാസങ്ങളിൽ ഇത് അപ്ഡേറ്റ് ചെയ്യണം. ഇത് നിങ്ങളുടെ ബിസിനസ് ഗ്രൂപ്പിലേക്ക് അയക്കൂ.',
 cap_en='Learn how to get your 10-digit IEC from the DGFT portal using your business PAN. Remember to update it yearly between April and June. Send this to a friend starting a business.',
 cap_mg='Business PAN upayogichu DGFT portal vazhi 10-digit IEC edukkam. Ella varshavum April-June masangalil ithu update cheyyanam. Send this to a friend starting a business.')

duo('ied008', 'first_import', 'B', 'office', 'ആദ്യമായി സാധനങ്ങൾ ഇംപോർട്ട്\nചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?', [('A', 'wide', 'രാഹുലേ, ചൈനയിൽ നിന്ന് തുണിത്തരങ്ങൾ ഇംപോർട്ട് ചെയ്യുമ്പോൾ ഐഇസി മാത്രം മതിയോ?'), ('V', 'V', 'നേഹേ, പോരാ, സാധനങ്ങളുടെ കൃത്യമായ എച്ച്എസ് കോഡും ബിസിഡി, ഐജിഎസ്ടി നികുതികളും അറിയണം.'), ('A', 'A', 'തുറമുഖത്ത് വെച്ച് അധിക ചെലവുകൾ വരാൻ സാധ്യതയുണ്ടോ?'), ('V', 'wide', 'കസ്റ്റംസ് ബിൽ ഓഫ് എൻട്രി വൈകിയാൽ ഓരോ ദിവസവും പിഴയും പോർട്ട് ചാർജും വരും.'), ('V', 'V', 'ചില തുണിത്തരങ്ങൾക്ക് ബിഐഎസ് ക്വാളിറ്റി ഉത്തരവുകൾ ബാധകമാണോ എന്ന് പരിശോധിക്കണം.'), ('A', 'wide', 'ഓർഡർ നൽകുന്നതിന് മുൻപ് തന്നെ എച്ച്എസ് കോഡും ബിഐഎസ് നിയമങ്ങളും നോക്കാം.')],
 'ഇംപോർട്ട് ചെയ്യുന്നവർക്ക്\nഈ വിവരങ്ങൾ ഷെയർ ചെയ്യൂ', topics.CTAS['iec'][0], theme='faq',
 cap_ml='സാധനങ്ങൾ ഇംപോർട്ട് ചെയ്യുന്നതിന് മുൻപ് എച്ച്എസ് കോഡ്, ബിസിഡി, ഐജിഎസ്ടി നികുതികൾ, ബിഐഎസ് നിയമങ്ങൾ എന്നിവ കൃത്യമായി മനസിലാക്കുക. ഇത് ഇംപോർട്ട് ചെയ്യാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Before importing, understand the correct HS code, BCD, IGST duties, and BIS Quality Control Orders to avoid port delays. Send this to a friend planning to import.',
 cap_mg='Sadhanangal import cheyyunnathinu munpu HS code, BCD, IGST nikuthikal, BIS niyamangal enniva krithyamayi manassilakkuka. Send this to a friend planning to import.')

duo('iet009', 'service_export', 'B', 'home', '3 കാര്യം: സർവീസ് എക്സ്പോർട്ടും ഐഇസി\nനിയമങ്ങളും!', [('A', 'wide', 'അരുണേ, വിദേശ ക്ലയന്റുകൾക്ക് സോഫ്റ്റ്\u200cവെയർ സേവനം നൽകുമ്പോൾ ഐഇസി വേണോ?'), ('V', 'V', 'സ്നേഹേ, ഫോറിൻ ട്രേഡ് പോളിസി ആനുകൂല്യങ്ങൾ എടുക്കണമെങ്കിൽ സർവീസ് നൽകുന്ന തിയ്യതിയിൽ ഐഇസി വേണം.'), ('A', 'A', 'ബില്ല് നൽകിയ ശേഷം ഐഇസി എടുത്താൽ പോരേ?'), ('V', 'wide', 'പോരാ, സേവനം നൽകിയ അതേ തിയ്യതിയിൽ തന്നെ കൈവശം ഐഇസി ഉണ്ടായിരിക്കണം.'), ('V', 'V', 'പഴയ എസ്ഇഐഎസ് ആനുകൂല്യങ്ങൾ ഇപ്പോൾ ലഭ്യമല്ല എന്ന കാര്യവും ഓർക്കുക.'), ('A', 'wide', 'എന്നാൽ വിദേശ ക്ലയന്റിന് ബില്ല് നൽകുന്നതിന് മുൻപ് തന്നെ ഐഇസി എടുക്കാം.')],
 'സർവീസ് എക്സ്പോർട്ടിന്\nകൃത്യസമയത്ത് ഐഇസി എടുക്കൂ', topics.CTAS['iec'][1], theme='tip',
 cap_ml='ഫോറിൻ ട്രേഡ് പോളിസി ആനുകൂല്യങ്ങൾ ലഭിക്കാൻ സേവനം നൽകുന്ന തിയ്യതിയിൽ തന്നെ ഐഇസി ഉണ്ടായിരിക്കണം. നിങ്ങൾ സർവീസ് എക്സ്പോർട്ട് ചെയ്യാൻ ആഗ്രഹിക്കുന്നുണ്ടോ?',
 cap_en='Under FTP 2023, service exporters must hold an IEC on the date the service is rendered to claim policy benefits. Are you planning for service export?',
 cap_mg='FTP 2023 aanukulyangal labhikkan service nalkunna thiyyathiyil thanne IEC undayirikkanam. Ningal service export cheyyan agrahikkunnundo?')

