# app: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apt030', 'delivery_business', 'A', 'shop', '3 കാര്യം: ആപ്പ് ചെയ്യുന്നതിന്\nമുൻപ് ചോദിക്കേണ്ട ചോദ്യങ്ങൾ', [('A', 'wide', 'സുരേഷേ, ഡെലിവറി ആപ്പ് തുടങ്ങാൻ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ബിനൂ, മൂന്ന് കാര്യങ്ങൾ കൃത്യമായി പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'മെയിന്റനൻസ് എങ്ങനെയാണെന്നും സ്റ്റോറേജ് എത്ര വേണമെന്നും ചോദിക്കണം.'), ('V', 'wide', 'ഇത് രണ്ടും കൃത്യമായി അറിഞ്ഞു മാത്രം മുന്നോട്ട് പോകുക.')],
 'കൃത്യമായ പ്ലാനിംഗ്\nവിജയത്തിന് പ്രധാനം', topics.CTAS['app'][0], theme='tip',
 cap_ml='പുതിയ മൊബൈൽ ആപ്പ് തുടങ്ങുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട സാങ്കേതിക കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഓരോ പ്രോജക്റ്റിനും അനുസരിച്ചാണ് ഇതിന്റെ പ്രവർത്തനങ്ങൾ മാറുന്നത്. ആപ്പ് നിർമ്മാണത്തെ കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Learn the technical aspects before starting a new mobile app. Requirements vary based on each project. Do you want to know more about app development?',
 cap_mg='Puthiya mobile app thudangunnathinu munpu arinjirikkenda sankethika karyangal shraddhikkuka. Oro projectinum anusarichanu ithinte pravarthanangal marunnathu. App nirmmanathe kurichu kooduthal ariyano?')

duo('apd034', 'startup_founder', 'B', 'cafe', 'ഐഫോൺ ആപ്പ് ചെയ്യാൻ\nകൂടുതൽ കാര്യങ്ങൾ വേണോ?', [('A', 'wide', 'റോഷാ, ആൻഡ്രോയിഡ് ആപ്പ് മാത്രം മതിയോ തുടക്കത്തിൽ?'), ('V', 'V', 'ആൽവിനേ, ഐഫോൺ യൂസേഴ്സ് ഉണ്ടെങ്കിൽ ആപ്പ് സ്റ്റോറിലും വേണം.'), ('A', 'A', 'അതിന് പ്രത്യേക ഫീച്ചറുകൾ ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'സ്റ്റോർ റിവ്യൂ പാസ്സാകാൻ ക്വാളിറ്റി നിർബന്ധമാണ്.')],
 'ഗുണനിലവാരം ഉണ്ടെങ്കിൽ\nമാത്രമേ അനുമതി ലഭിക്കൂ', topics.CTAS['app'][0], theme='new',
 cap_ml='ആപ്പിൾ സ്റ്റോറിൽ ആപ്പുകൾ പ്രസിദ്ധീകരിക്കുന്നതിന് മുൻപ് അവയുടെ ക്വാളിറ്റി പരിശോധിക്കപ്പെടും. ബിസിനസ്സ് ആവശ്യങ്ങൾക്കനുസരിച്ച് പ്ലാറ്റ്\u200cഫോമുകൾ തിരഞ്ഞെടുക്കുക. ഐഫോൺ ആപ്പ് പ്ലാനുണ്ടോ?',
 cap_en='Apple reviews apps for quality before publishing them on the App Store. Choose platforms based on business needs. Do you have plans for an iPhone app?',
 cap_mg='Apple Store-il appukal prasiddhikkarikkunnathinu munpu avayude quality parishodhikkappedum. Business aavashyangalkkanusarichu platforms thiranjedukkuka. iPhone app planundo?')

duo('apd035', 'delivery_business', 'A', 'teashop', 'ഷോപ്പ് തുടങ്ങുന്നവർക്ക്\nആപ്പ് നിർബന്ധമാണോ?', [('A', 'wide', 'വിഷ്ണൂ, പുതിയ ഷോപ്പിന് ഉടനെ ആപ്പ് ചെയ്യണോ?'), ('V', 'V', 'അനൂ, ആദ്യം കസ്റ്റമേഴ്സ് എങ്ങനെയാണ് ഓർഡർ ചെയ്യുന്നത് എന്ന് നോക്കൂ.'), ('A', 'A', 'വെബ്സൈറ്റ് വഴി ഓർഡർ എടുക്കുന്നത് എളുപ്പമാകുമോ?'), ('V', 'wide', 'അതെ, ഇൻസ്റ്റാൾ ചെയ്യാതെ തന്നെ വെബ്സൈറ്റ് വഴി ഓർഡർ എടുക്കാം.')],
 'ഷോപ്പ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['app'][0], theme='faq',
 cap_ml='പുതിയ ഷോപ്പ് തുടങ്ങുമ്പോൾ തന്നെ ആപ്പ് വേണമെന്ന് നിർബന്ധമില്ല. വെബ്സൈറ്റ് വഴിയും ഓർഡറുകൾ സ്വീകരിക്കാൻ സാധിക്കും. ഷോപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='An app is not mandatory when starting a new shop. You can accept orders through a website too. Send this to your friend starting a shop.',
 cap_mg='Puthiya shop thudangumpol thanne app venamennu nirbandhamilla. Website vazhiyum orderukal sweekarikkan sadhikkum. Shop thudangunna ningalude koottukaranu ithu ayachu kodukku.')

