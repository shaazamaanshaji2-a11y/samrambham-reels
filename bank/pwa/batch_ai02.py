# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd007', 'small_shop', 'A', 'shop', 'പ്ലേ സ്റ്റോർ ഇല്ലാതെ ആപ്പ് പോലെയോ?', [('A', 'wide', 'സുരേഷേ, വെബ്സൈറ്റ് ഫോണിൽ ആപ്പ് പോലെ വെക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ബിനൂ, അതെ, ബ്രൗസറിൽ നിന്ന് തന്നെ ഹോം സ്ക്രീനിൽ ഇടാം.'), ('A', 'A', 'ഇതിനെ പിഡബ്ല്യുഎ എന്നാണ് വിളിക്കുന്നത്.'), ('V', 'wide', 'ആപ്പ് സ്റ്റോർ അനുമതിക്കായി കാത്തിരിക്കേണ്ടതില്ല.')],
 'ലളിതമായ ഈ വഴിയിൽ\nആപ്പ് അനുഭവം നൽകാം.', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='പ്ലേ സ്റ്റോർ ഇല്ലാതെ ആപ്പ് പോലെ വെബ്സൈറ്റ് ഇൻസ്റ്റാൾ ചെയ്യാം. നിങ്ങളുടെ കടയുടെ ഓൺലൈൻ സാന്നിധ്യം എങ്ങനെ എളുപ്പമാക്കാം?',
 cap_en="Install a website like an app without Play Store. How to make your shop's online presence easier?",
 cap_mg='Play Store illathe app pole website install cheyyaam. Ningalude kadayude online sannidhyam engane eluppamaakkam?')

duo('pwd009', 'restaurant', 'A', 'cafe', 'ഓഫ്\u200cലൈനിലും വർക്ക് ചെയ്യുമോ ഈ വഴി?', [('A', 'wide', 'റോഷാ, നെറ്റ്\u200cവർക്ക് ഇല്ലാത്തപ്പോഴും വെബ്സൈറ്റ് കിട്ടുമോ?'), ('V', 'V', 'ആൽവിനേ, ചില വിവരങ്ങൾ ഓഫ്\u200cലൈനിലും കാണിക്കാൻ പറ്റും.'), ('A', 'A', 'ഇന്റർനെറ്റ് കിട്ടുമ്പോൾ ഡാറ്റ അപ്ഡേറ്റ് ആകും.'), ('V', 'wide', 'ഹോട്ടലുകൾക്കും കടകൾക്കും ഇത് ഏറെ സഹായം.')],
 'നെറ്റ്\u200cവർക്ക് പോയാലും\nവിവരങ്ങൾ നഷ്ടപ്പെടില്ല.', topics.CTAS['pwa'][0], theme='crm',
 cap_ml='നെറ്റ്\u200cവർക്ക് ഇല്ലാത്തപ്പോഴും വിവരങ്ങൾ കാണിക്കാൻ സഹായിക്കുന്ന സാങ്കേതികവിദ്യ. നിങ്ങളുടെ ഓൺലൈൻ ഷോപ്പിനായി.',
 cap_en='Technology that helps show info even without network. For your online shop.',
 cap_mg='Network illathappozhum vivarangal kaanikkan sahajayakkunna saankethikavidya. Ningalude online shopkayi.')

duo('pwt011', 'institute', 'B', 'classroom', '3 കാര്യം: പിഡബ്ല്യുഎ തുടങ്ങും മുൻപ്', [('A', 'wide', 'ആദർശേ, ആപ്പ് പോലുള്ള വെബ്സൈറ്റ് ഉണ്ടാക്കുമ്പോൾ എന്തെല്ലാം വേണം?'), ('V', 'V', 'നിമ്മീ, ആവശ്യമായ ഫീച്ചറുകളും ഹോസ്റ്റിംഗും നോക്കണം.'), ('A', 'A', 'നിങ്ങളുടെ ബിസിനസ് ലക്ഷ്യം എന്താണെന്ന് വ്യക്തമാക്കുക.'), ('V', 'wide', 'ചെലവും സമയവും പ്രൊജക്റ്റിന്റെ സ്വഭാവം അനുസരിച്ചാണ്.')],
 'ചെലവും സമയവും\nപദ്ധതി അനുസരിച്ച് മാറും.', topics.CTAS['pwa'][0], theme='tip',
 cap_ml='പിഡബ്ല്യുഎ തുടങ്ങും മുൻപ് അറിഞ്ഞിരിക്കേണ്ട 3 കാര്യം. കേരളത്തിലെ സംരംഭകർക്കായി.',
 cap_en='3 things to know before starting PWA. For entrepreneurs in Kerala.',
 cap_mg='PWA thangun munpu arinjirikkenda 3 kaaryam. Keralathile samrambharkarkayi.')

duo('pwd012', 'small_shop', 'A', 'teashop', 'ഒരു കോഡ് മതി എല്ലായിടത്തും കിട്ടാൻ?', [('A', 'wide', 'വിഷ്ണൂ, ഫോണിലും കമ്പ്യൂട്ടറിലും വെവ്വേറെ ആപ്പ് വേണമോ?'), ('V', 'V', 'അനൂ, ഒരൊറ്റ ബിൽഡ് കൊണ്ട് രണ്ടിടത്തും കിട്ടും.'), ('A', 'A', 'പിഡബ്ല്യുഎ വഴി ഈ എളുപ്പം സാധ്യമാണ്.'), ('V', 'wide', 'പ്രത്യേകം കോഡിംഗ് ചെയ്യേണ്ട ബുദ്ധിമുട്ടില്ല.')],
 'ഒരൊറ്റ കോഡ് മതി\nഎല്ലാ ഉപകരണങ്ങളിലും.', topics.CTAS['pwa'][0], theme='new',
 cap_ml='ഫോണിലും കമ്പ്യൂട്ടറിലും ഒരേപോലെ പ്രവർത്തിക്കുന്ന വെബ്സൈറ്റ് എങ്ങനെ ഉണ്ടാക്കാം? നിങ്ങളുടെ ബിസിനസിനായി.',
 cap_en='How to make a website that works on both phones and computers? For your business.',
 cap_mg='Phonilum computarilum orepole pravarthikkunna website engane undakkaam? Ningalude businesskayi.')

duo('pwd013', 'service_business', 'B', 'office', 'അപ്ഡേഷൻ എളുപ്പമാക്കാൻ ഈ വഴി നോക്കൂ', [('A', 'wide', 'രാഹുലേ, ആപ്പ് അപ്ഡേറ്റ് ചെയ്യാൻ ഓരോ തവണയും ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'നേഹേ, വെബ്സൈറ്റ് പോലെ ബാക്ക്ഗ്രൗണ്ടിൽ അപ്ഡേറ്റ് നടക്കും.'), ('A', 'A', 'യൂസർ പുതിയ വേർഷൻ ഡൗൺലോഡ് ചെയ്യേണ്ടതില്ല.'), ('V', 'wide', 'എല്ലാവർക്കും ഒരേസമയം പുതിയ മാറ്റങ്ങൾ കിട്ടും.')],
 'അപ്ഡേറ്റുകൾക്കായി ആരും\nകാത്തിരിക്കേണ്ടി വരില്ല.', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='ആപ്പുകൾ അപ്ഡേറ്റ് ചെയ്യുന്നതിന്റെ ബുദ്ധിമുട്ട് ഒഴിവാക്കാം. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Avoid the hassle of updating apps. Send this to a friend starting a business.',
 cap_mg='Appukal update cheyyunnathinte budhimuttu ozhivakkaam. Puthiya business thudangunna suhruthinu ithu ayachu kodukkoo.')

