# qr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd012', 'cafe', 'B', 'cafe', 'ക്യൂആർ മെനുവിൽ നിന്ന് വാട്സ്ആപ്പ് ഓർഡർ', [('A', 'wide', 'റോഷാ, ക്യൂആർ മെനുവിൽ നിന്ന് വാട്സ്ആപ്പ് ഓർഡർ'), ('V', 'V', 'ആൽവിനേ, ഇത് എങ്ങനെയാണ് ചെയ്യുക?'), ('A', 'A', 'സ്കാൻ ചെയ്താൽ സാധനങ്ങൾ കാണാം.'), ('V', 'wide', 'നേരെ വാട്സ്ആപ്പിൽ ഓർഡർ അയക്കാം.')],
 'ഓർഡറുകൾ കൈകാര്യം ചെയ്യാൻ\nവളരെ എളുപ്പമാണ്.', topics.CTAS['qr'][0], theme='new',
 cap_ml='ക്യൂആർ മെനു വഴി വരുന്ന ഓർഡറുകൾ നേരെ വാട്സ്ആപ്പിൽ ലഭിക്കും. കടയിലെ തിരക്ക് കുറയ്ക്കാൻ ഇത് സഹായിക്കും. ഈ സൗകര്യം പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='Orders from QR menu come straight to WhatsApp. This helps reduce rush at the shop. Have you tried this feature?',
 cap_mg='QR menu vazhi varunna orderukal nere WhatsAppil labhikkum. Kadayile thirakku kuraykkan ithu sahayikkum. Ee saukaryam pareekshichittundo?')

duo('qrd013', 'boutique', 'B', 'shop', 'ഷോപ്പിൽ ക്യൂആർ കാറ്റലോഗ് എങ്ങനെ?', [('A', 'wide', 'സുരേഷേ, ഷോപ്പിൽ ക്യൂആർ കാറ്റലോഗ് എങ്ങനെ?'), ('V', 'V', 'ബിനൂ, പുതിയ സാധനങ്ങൾ കാണിക്കാൻ?'), ('A', 'A', 'ഒരു ക്യൂആർ കോഡ് മേശപ്പുറത്ത് വെയ്ക്കാം.'), ('V', 'wide', 'സ്കാൻ ചെയ്താൽ ഫോട്ടോകൾ കാണാം.')],
 'ഉൽപ്പന്നങ്ങൾ കാണിച്ചു കൊടുക്കാൻ\nകടലാസ് ആവശ്യമില്ല.', topics.CTAS['qr'][0], theme='crm',
 cap_ml='കടയിലെ ഉൽപ്പന്നങ്ങളുടെ ലിസ്റ്റ് ക്യൂആർ കോഡ് വഴി കസ്റ്റമേഴ്സിന് കാണിച്ചുകൊടുക്കാം. ബുക്കുകൾ നോക്കേണ്ട കാര്യമില്ല. ഇത് ഉപകാരപ്പെടുമോ?',
 cap_en='Show product lists to customers via QR code. No need to check books. Will this be useful for you?',
 cap_mg='Kadayile ulppannangalude list QR code vazhi customersinu kanichukodukkam. Bookukal nokkenda karyamilla. Ithu upakarappudo?')

duo('qrd015', 'restaurant', 'A', 'hotellobby', 'മേശപ്പുറത്തെ ആ ചെറിയ കോഡ്', [('A', 'wide', 'ജെയ്സൺ, മേശപ്പുറത്തെ ആ ചെറിയ കോഡ്'), ('V', 'V', 'നീതൂ, എങ്ങനെയാണ് കാര്യങ്ങൾ എളുപ്പമാക്കുന്നത്?'), ('A', 'A', 'ഫോൺ എടുത്ത് ഒന്ന് സ്കാൻ ചെയ്യുക.'), ('V', 'wide', 'മുഴുവൻ വിവരങ്ങളും മുന്നിൽ വരും.')],
 'സമയം ലാഭിക്കാൻ ഇത്\nവളരെ സഹായിക്കും.', topics.CTAS['qr'][0], theme='new',
 cap_ml='മേശപ്പുറത്തിരിക്കുന്ന ആ ചെറിയ കോഡ് വലിയ മാറ്റങ്ങളാണ് ഉണ്ടാക്കുന്നത്. കസ്റ്റമേഴ്സിന് കാത്തുനിൽക്കാതെ കാര്യങ്ങൾ നോക്കാം. ഇത് പരീക്ഷിക്കൂ.',
 cap_en='That small code on the table makes big changes. Customers can check things without waiting. Try this out.',
 cap_mg='Mesappurathirikkunna aa cheriya code valiya matangalangal undakkunnathu. Customersinu kathunilkkathe karyangal nokkam. Ithu pareekshikku.')

duo('qrd016', 'cafe', 'B', 'cafe', 'ആപ്പുകൾ ഇല്ലാതെ മെനു നോക്കാം', [('A', 'wide', 'റോഷാ, ആപ്പുകൾ ഇല്ലാതെ മെനു നോക്കാം'), ('V', 'V', 'ആൽവിനേ, ഫോണിൽ വേറെ ആപ്പ് ഡൗൺലോഡ് വേണോ?'), ('A', 'A', 'ഒരു ആപ്പും ഡൗൺലോഡ് ചെയ്യേണ്ടതില്ല.'), ('V', 'wide', 'ബ്രൗസറിൽ നേരിട്ട് തുറന്നുവരും.')],
 'ആളുകളുടെ ഫോണിൽ സ്പേസ്\nകളയാതെ ഇത് കാണിക്കാം.', topics.CTAS['qr'][0], theme='faq',
 cap_ml='ആപ്പുകൾ ഒന്നും ഡൗൺലോഡ് ചെയ്യാതെ തന്നെ ക്യൂആർ കോഡ് വഴി വിവരങ്ങൾ കാണാം. ഇത് നിങ്ങളുടെ സുഹൃത്തായ പുതിയ കട തുടങ്ങുന്ന ആൾക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='You can view info via QR code without downloading any apps. Send this to your friend who is starting a new shop.',
 cap_mg='Appukal onnum download cheyyathe thanne QR code vazhi vivarangal kanam. Ithu ningalude suhruthaya puthiya kada thudangunna alkku ayachukodukku.')

