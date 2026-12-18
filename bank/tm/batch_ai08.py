# tm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd018', 'app_founder', 'B', 'office', 'കമ്പനി രജിസ്റ്റർ ചെയ്താൽ മാത്രം\nബ്രാൻഡ് സുരക്ഷിതമാകുമോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനി പേര് കിട്ടിയ സ്ഥിതിക്ക് ആ ബ്രാൻഡ് ഇനി എന്റേത് മാത്രമാണല്ലോ?'), ('V', 'V', 'നേഹേ, അല്ല, രജിസ്ട്രാർ ഓഫ് കമ്പനീസ് തരുന്ന പേരും ട്രേഡ്മാർക്കും രണ്ടാണ്.'), ('A', 'A', 'അത് എങ്ങനെയാണ് വരുന്നത്, കമ്പനി പേര് എടുത്താൽ പോരെ?'), ('V', 'wide', 'കമ്പനി പേര് കിട്ടുന്നത് ആ സ്ഥാപനം നടത്താനാണ്, ബ്രാൻഡ് പേര് സംരക്ഷിക്കാൻ ട്രേഡ്മാർക്ക് തന്നെ വേണം.'), ('V', 'V', 'ട്രേഡ് മാർക്സ് രജിസ്ട്രിയിൽ അപേക്ഷിച്ചില്ലെങ്കിൽ നിങ്ങളുടെ ലോഗോയോ പേരോ മറ്റൊരാൾക്ക് ഉപയോഗിക്കാം.'), ('A', 'wide', 'അപ്പോൾ പേരിന് സുരക്ഷ കിട്ടാൻ ഇത് രണ്ടും വേറെ തന്നെ ചെയ്യണം അല്ലെ?')],
 'കമ്പനി പേര് മാത്രമല്ല\nബ്രാൻഡ് പ്രൊട്ടക്ഷൻ പ്രധാനം', topics.CTAS['tm'][1], theme='new',
 cap_ml='കേരളത്തിലെ ബിസിനസ് ഉടമകൾ ശ്രദ്ധിക്കാൻ. കമ്പനി പേര് കിട്ടിയത് കൊണ്ട് മാത്രം നിങ്ങളുടെ ബ്രാൻഡ് പേര് സുരക്ഷിതമാകില്ല. ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ വഴി മാത്രമേ നിങ്ങളുടെ ലോഗോയും പേരും നിയമപരമായി സംരക്ഷിക്കാൻ കഴിയൂ.',
 cap_en='Company registration and trademark are different. To protect your brand name and logo in Kerala, you must file with the Trade Marks Registry. Company name approval alone does not prevent others from using your brand.',
 cap_mg='Company registration mathramayaal brand name safe aakilla. Brand logo-um perum protect cheyyan trademark registry-il file cheyyanam. Ee karyam ellavarum sradhikkanam.')

duo('tmd019', 'food_brand', 'A', 'shop', 'എന്റെ ബ്രാൻഡ് പേര്\nവേറെ ആരോ ഉപയോഗിക്കുന്നു!', [('A', 'wide', 'സുരേഷേ, നമ്മുടെ കടയുടെ അതേ പേരിൽ അടുത്ത ജില്ലയിൽ ഒരാൾ ഫുഡ് ഐറ്റംസ് വിൽക്കുന്നു.'), ('V', 'V', 'ബിനൂ, നിങ്ങൾ ട്രേഡ്മാർക്ക് എടുത്തിട്ടുണ്ടോ അതോ വെറും ലൈസൻസ് മാത്രമാണോ?'), ('A', 'A', 'എഫ് എസ് എസ് എ ഐ ലൈസൻസ് ഒക്കെ ഉണ്ട്, ട്രേഡ്മാർക്ക് ചെയ്തിട്ടില്ല.'), ('V', 'wide', 'എങ്കിൽ അവർക്കെതിരെ നടപടി എടുക്കാൻ പ്രയാസമായിരിക്കും.'), ('V', 'V', 'ട്രേഡ് മാർക്സ് രജിസ്ട്രിയിൽ നാല്പത്തിയഞ്ച് ക്ലാസുകൾ ഉണ്ട്, നിങ്ങളുടെ പ്രൊഡക്റ്റ് വരുന്ന ക്ലാസിൽ ഫയൽ ചെയ്യണം.'), ('A', 'wide', 'അപ്പോൾ ഇത് മുൻകൂട്ടി ചെയ്യേണ്ട ഒരു കാര്യമാണല്ലേ?')],
 'ബ്രാൻഡ് തുടങ്ങുന്നതിന് മുൻപേ\nപേര് ലോക്ക് ചെയ്യുക', topics.CTAS['tm'][1], theme='faq',
 cap_ml='നിങ്ങളുടെ ഫുഡ് ബ്രാൻഡ് പേര് മറ്റാരെങ്കിലും ഉപയോഗിക്കുന്നുണ്ടോ? ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ മാത്രമേ നിങ്ങൾക്ക് നിയമപരമായി അവകാശപ്പെടാൻ കഴിയൂ. പുതിയ ബിസിനസ് തുടങ്ങുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Is someone else using your food brand name? Without trademark registration in the specific class, it's hard to take action. Protect your brand identity early. Send this to a friend starting a shop.",
 cap_mg='Ningalude brand name vere arengilum upayogikkunnundo? Trademark registration undenkil mathrame legal action edukkan kazhiyu. Puthiya business thudangunna koottukarkku ithu ayachu kodukkoo.')

duo('tmt020', 'd2c_brand', 'B', 'cafe', '3 കാര്യം: ട്രേഡ്മാർക്ക്\nഅപേക്ഷിച്ചാൽ മാത്രം പോരാ', [('A', 'wide', 'റോഷാ, ട്രേഡ്മാർക്ക് അപേക്ഷ കൊടുത്തു, ഇനി പത്ത് വർഷത്തേക്ക് നോക്കണ്ടല്ലോ?'), ('V', 'V', 'ആൽവിനേ, അല്ല, ഫയൽ ചെയ്ത ശേഷം ശ്രദ്ധിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ ഉണ്ട്.'), ('V', 'V', 'ഒന്ന്, ഒബ്ജക്ഷൻ വന്നാൽ മുപ്പത് ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം.'), ('V', 'wide', 'രണ്ട്, ജേണലിൽ പബ്ലിഷ് ചെയ്താൽ നാല് മാസത്തിനുള്ളിൽ ആരെങ്കിലും എതിർക്കുന്നുണ്ടോ എന്ന് നോക്കണം.'), ('V', 'V', 'മൂന്ന്, പത്ത് വർഷം കൂടുമ്പോൾ ഇത് റിന്യൂവൽ ചെയ്യണം.'), ('A', 'wide', 'അപ്പോൾ ഓരോ ഘട്ടത്തിലും പോർട്ടൽ ചെക്ക് ചെയ്യുന്നത് നല്ലതാണ് അല്ലെ?')],
 'ട്രേഡ്മാർക്ക് അപേക്ഷിച്ചാൽ\nഅപ്ഡേറ്റുകൾ ശ്രദ്ധിക്കുക', topics.CTAS['tm'][0], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്തത് കൊണ്ട് മാത്രം കാര്യമായില്ല. ഒബ്ജക്ഷൻ മറുപടിയും ജേണൽ പബ്ലിക്കേഷനും കൃത്യമായി ശ്രദ്ധിക്കണം. പത്ത് വർഷം കൂടുമ്പോൾ റിന്യൂവൽ ചെയ്യാനും മറക്കരുത്.',
 cap_en='Filing a trademark is just the first step. You must track objection replies within 30 days and watch for opposition for 4 months after publication. It needs renewal every 10 years.',
 cap_mg='Trademark file cheythaal mathram pora. Objection reply, journal publication, renewal enniva krithyamayi sradhikkanam. Business owners ee karyangal arinjirikkunth nallathaanu.')

