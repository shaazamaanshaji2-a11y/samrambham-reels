# book: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd013', 'homestay', 'B', 'hotellobby', 'ഹോംസ്റ്റേയിൽ ഓൺലൈൻ ബുക്കിംഗ് നേയ്?', [('A', 'wide', 'ജെയ്സൺ, ഇൻസ്റ്റാഗ്രാം വാട്സാപ്പിൽ വരുന്നവർ മാത്രം ബുക്ക് ചെയ്യുന്നു.'), ('V', 'V', 'നീതൂ, ദിവസം ഉള്ള ബുക്കിംഗുകൾ ഒരിടത്ത് കാണാൻ കഴിയുമോ?'), ('A', 'A', 'യൂണിറ്റ് ഏവിലബിലിറ്റി അനുസരിച്ച് ഓൺലൈൻ ബുക്കിംഗ് പോർട്ടൽ സെറ്റപ്പ് ചെയ്യുക.'), ('V', 'wide', 'കെൻസലേഷൻ പലിശ നിയമം സ്പഷ്ടമായി രേഖപ്പെടുത്തുക.')],
 'ഒരിടത്ത് ബുക്കിംഗ്\nവ്യവസ്ഥിതി ഉണ്ടാകും', topics.CTAS['book'][0], theme='new',
 cap_ml='ഹോംസ്റ്റേയിൽ ഓൺലൈൻ ബുക്കിംഗ് പോർട്ടൽ വേണോ? ദിവസം ഉള്ള ബുക്കിംഗുകൾ ഒരിടത്ത് കാണാം. നിങ്ങളുടെ ഹോംസ്റ്റേയിൽ ബുക്കിംഗ് മാനേജ്മെന്റ് എങ്ങനെയാണ്?',
 cap_en='Need an online booking portal for your homestay? See daily bookings in one place. How do you manage bookings at your homestay?',
 cap_mg='Homestay-il online booking portal veyno? Divasam ullu booking-okuri one place-ile kanam. Ningalude homestay-il booking management engane?')

duo('bkd014', 'consultant', 'A', 'cafe', 'കൺസൾട്ടന്റിന് ഓൺലൈൻ ബുക്കിംഗ് വേണോ?', [('A', 'wide', 'റോഷാ, ക്ലയന്റുകൾ ഫോൺ ചെയ്ത് സമയം ചോദിക്കുന്നത് തളർച്ചയുണ്ടാക്കുന്നു.'), ('V', 'V', 'ആൽവിനേ, സ്ലോട്ട് ലെങ്ത് എത്രമാണെന്ന് ഓരോ ക്ലയന്റിനും വ്യത്യസ്തമാണോ?'), ('A', 'A', 'കൺസൾട്ടേഷൻ ടൈപ്പ് അനുസരിച്ച് സ്ലോട്ട് ലെങ്ത് കസ്റ്റമൈസ് ചെയ്യുക.'), ('V', 'wide', 'അഡ്വാൻസ് പേയ്മെന്റ് ആപ്പ്ലിക്കേഷൻ ഓപ്ഷനായി നൽകുക.')],
 'സ്ലോട്ട് ലെങ്ത് കസ്റ്റമൈസ്\nസ്ഥിരത കിട്ടും', topics.CTAS['book'][0], theme='faq',
 cap_ml='കൺസൾട്ടന്റിന് ഓൺലൈൻ ബുക്കിംഗ് സിസ്റ്റം പ്രയോഗിക്കുമ്പോൾ എന്ത് ചോദിക്കണം? സ്ലോട്ട് ലെങ്ത്, അഡ്വാൻസ് പേയ്മെന്റ് എന്നിവ നിർണ്ണയിക്കുക. നിങ്ങളുടെ കൺസൾട്ടേഷൻ ബിസിനസ്സിന് ഇത് ആവശ്യമാണോ?',
 cap_en='What to ask for an online booking system for consultants? Decide slot length and advance payment. Do you need this for your consulting business?',
 cap_mg='Consultan-tin online booking system prayogikkumbol entha chodikkanam? Slot length, advance payment nirndhikkuka. Ningalude consulting business-ku ithu avasyamaan?')

duo('bkd015', 'salon', 'B', 'shop', 'സലൂണിൽ ഫോൺ ബുക്കിംഗ് മടുത്തോ?', [('A', 'wide', 'സുരേഷേ, ക്ലയന്റുകൾ ഡെറ്റേഴ്സ് ചോദിക്കുന്നത് ഫോണിൽ തന്നെ.'), ('V', 'V', 'ബിനൂ, ഓൺലൈൻ ഫോം ഉപയോഗിച്ച് ഡിറ്റേഴ്സ് എടുക്കാൻ കഴിയുമോ?'), ('A', 'A', 'സ്ലോട്ട്, സർവീസ്, സമയം എന്നിവ ഓൺലൈൻ ഫോമിൽ ചോദിക്കുക.'), ('V', 'wide', 'ഒരുത്തരിലും ഫോൺ ചെയ്യാതെ ബുക്കിംഗ് കഴിയും.')],
 'ഓൺലൈൻ ഫോം\nഫോൺ ബുക്കിംഗ് ഇല്ല', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂണിൽ ഫോൺ ബുക്കിംഗ് മടുത്തോ? ഓൺലൈൻ ഫോം ഉപയോഗിച്ച് ക്ലയന്റ് ഡിറ്റേഴ്സ് എടുക്കാം. നിങ്ങളുടെ സലൂണിൽ ഫോൺ ബുക്കിംഗ് കൂടുതലാണോ? ഇത് ഒരു സലൂൺ മധ്യസ്ഥനുള്ളതിന് അയയ്ക്കുക.',
 cap_en='Tired of phone bookings at your salon? Use an online form to collect client details. Are phone bookings too frequent at your salon? Send this to a salon owner you know.',
 cap_mg='Salon-il phone booking madutto? Online form upayogich client details edukanam. Ningalude salon-il phone booking kuttheelano? Eevum salon madhyasthanullethi ayaykkuk.')
