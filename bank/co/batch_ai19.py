# co: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kld038', 'new_shop', 'B', 'shop', 'കേരളത്തിൽ ഒരു കട തുടങ്ങാൻ ഏതൊക്കെ\nലൈസൻസ് വേണം?', [('A', 'wide', 'സുരേഷേ, കേരളത്തിൽ പുതിയൊരു കട തുടങ്ങാൻ എവിടെയൊക്കെ അപേക്ഷിക്കണം?'), ('V', 'V', 'ബിനൂ, പ്രാദേശിക തദ്ദേശ സ്ഥാപനത്തിൽ നിന്ന് ലൈസൻസ് നിർബന്ധമായും എടുക്കണം.'), ('A', 'A', 'ജിഎസ്ടി മാത്രം മതിയോ അതോ വേറെയും വേണോ?'), ('V', 'wide', 'അത് പോരാ, തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് വേണം.'), ('V', 'V', 'കൂടാതെ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷനും സമയത്ത് ചെയ്യേണ്ടതുണ്ട്.'), ('A', 'wide', 'ശരി, ഇത് ഉടൻ തന്നെ ശരിയാക്കാം.')],
 'ശരിയായ ലൈസൻസുകൾ\nബിസിനസിന് സുരക്ഷിതം', topics.CTAS['co'][0], theme='faq',
 cap_ml='കേരളത്തിൽ പുതിയ കട തുടങ്ങുമ്പോൾ വേണ്ട പ്രധാന ലൈസൻസുകൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Know the essential licences needed to start a new shop in Kerala. Send this to your business friend.',
 cap_mg='Keralathil puthiya kad thudangunna licenceukal enthokkeyanu enn nokku. ee vivaram koottukaran ayach kodukku.')

duo('kld039', 'town_business', 'A', 'office', 'കെ-സ്മാർട്ടിൽ ട്രേഡ് ലൈസൻസ് എങ്ങനെ\nഎടുക്കാം?', [('A', 'wide', 'രാഹുലേ, നഗരങ്ങളിൽ ട്രേഡ് ലൈസൻസ് എടുക്കാൻ കെ-സ്മാർട്ട് ഉപയോഗിക്കേണ്ടത് എങ്ങനെയ십?'), ('V', 'V', 'നേഹേ, കെ-സ്മാർട്ട് പോർട്ടൽ വഴി ഓൺലൈനായി അപേക്ഷ സമർപ്പിക്കാം.'), ('A', 'A', 'ഇതിന് എന്തൊക്കെ രേഖകൾ വേണം?'), ('V', 'wide', 'സ്ഥലത്തിന്റെ രേഖകളും മറ്റ് ആവശ്യമായ സർട്ടിഫിക്കറ്റുകളും അറ്റാച്ച് ചെയ്യണം.'), ('V', 'V', 'കൃത്യമായ വിവരങ്ങൾ നൽകിയാൽ നടപടികൾ എളുപ്പമാകും.'), ('A', 'wide', 'ഞാൻ ഇത് ഇന്ന് തന്നെ നോക്കാം.')],
 'കെ-സ്മാർട്ട് വഴി\nലൈസൻസ് എളുപ്പത്തിൽ', topics.CTAS['co'][1], theme='crm',
 cap_ml='കെ-സ്മാർട്ട് പോർട്ടൽ വഴി എങ്ങനെ ട്രേഡ് ലൈസൻസ് എടുക്കാമെന്ന് അറിയാമോ? ഈ വിവരം പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How to get a trade license through K-SMART portal? Send this to a friend starting a business.',
 cap_mg='K-Smart portal vazhi engane trade licence edukam ennu ariyamo? ee vivaram koottukaran ayach kodukku.')

duo('klt040', 'no_staff_shop', 'A', 'teashop', '3 കാര്യം: സ്റ്റാഫ് ഇല്ലാത്ത കടയ്ക്ക്\nഷോപ്സ് ആക്ട് വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, ആളുകൾ ഇല്ലാത്ത ചെറിയ കടകൾക്കും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ വേണോ?'), ('V', 'V', 'അനൂ, തീർച്ചയായും, ജീവനക്കാർ ഇല്ലെങ്കിലും ഇത് നിർബന്ധമാണ്.'), ('A', 'A', 'ഇത് എപ്പോഴാണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ബിസിനസ് തുടങ്ങി അറുപത് ദിവസത്തിനകം ഓൺലൈനായി ചെയ്യണം.'), ('V', 'V', 'തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് കോപ്പി ഇതിനായി ആവശ്യമാണ്.'), ('A', 'wide', 'ഇക്കാര്യം ഞാൻ ശ്രദ്ധിക്കാം.')],
 'ജീവനക്കാർ ഇല്ലെങ്കിലും\nരജിസ്ട്രേഷൻ വേണം', topics.CTAS['co'][0], theme='tip',
 cap_ml='ജീവനക്കാർ ഇല്ലാത്ത കടകൾക്കും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ ആവശ്യമുണ്ടോ? ഈ വിവരം ഒരു സംരംഭകന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Do shops without staff need Shops Act registration? Send this to an entrepreneur friend.',
 cap_mg='Jeevanakkar illatha kadakkum Shops Act registration ആവശ്യമുണ്ടോ? Send this to a business friend.')

