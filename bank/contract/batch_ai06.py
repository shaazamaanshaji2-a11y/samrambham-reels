# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd010', 'client_deal', 'A', 'shop', 'സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റ്\nസാധുവാണോ?', [('A', 'wide', 'സുരേഷേ, സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റ് കോടതിയിൽ സാധുവാണോ?'), ('V', 'V', 'ബിനൂ, കേരള സ്റ്റാമ്പ് ആക്ട് അനുസരിച്ച് കുറവുള്ള ഡ്യൂട്ടിയും പിഴയും അടച്ചാൽ മാത്രമേ സ്വീകരിക്കൂ.'), ('A', 'A', 'അതായത് സാധാരണ പേപ്പറിൽ എഴുതിയാൽ പ്രശ്നമാകുമോ?'), ('V', 'wide', 'തെളിവായി സ്വീകരിക്കാൻ തടസ്സങ്ങൾ ഉണ്ടായേക്കാം.'), ('V', 'V', 'സ്റ്റാമ്പിംഗ് നിയമങ്ങൾ കൃത്യമായി പാലിക്കുന്നത് ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'ഇനി മുതൽ കൃത്യമായ സ്റ്റാമ്പ് പേപ്പർ തന്നെ ഉപയോഗിക്കാം.')],
 'സ്റ്റാമ്പ് നിയമങ്ങൾ പാലിക്കുക\nഭാവി പ്രശ്നങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['contract'][0], theme='faq',
 cap_ml='കരാറുകളിൽ സ്റ്റാമ്പ് ചെയ്യുന്നത് എന്തിനാണ്? നിയമപരമായ കാര്യങ്ങൾ അറിയാൻ ഈ റീൽ സഹായിക്കും.',
 cap_en='Is an unstamped agreement valid? Learn the legal rules for business contracts in Kerala.',
 cap_mg='Stamp illatha agreement valid ano? Business contractsine kurichulla ariyendatha karyangal.')

duo('ctt011', 'vendor_deal', 'A', 'office', '3 കാര്യം: വെണ്ടർ കരാറിൽ ഉണ്ടാവേണ്ടത്', [('A', 'wide', 'രാഹുലേ, വെണ്ടർ കരാർ ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, മൂന്ന് കാര്യങ്ങൾ പ്രധാനമാണ്: സാധനങ്ങളുടെ വിവരങ്ങൾ, തുക നൽകേണ്ട രീതി, ഡെഡ്ലൈൻ.'), ('A', 'A', 'ഇവ കൃത്യമായാൽ എന്താണ് ഗുണം?'), ('V', 'wide', 'തർക്കങ്ങൾ ഒഴിവാക്കാനും കൃത്യസമയത്ത് സാധനങ്ങൾ ലഭിക്കാനും ഇത് സഹായിക്കും.'), ('V', 'V', 'നഷ്ടപരിഹാര വ്യവസ്ഥകളും ഇതിൽ വ്യക്തമായി ചേർക്കണം.'), ('A', 'wide', 'ഇനി എല്ലാ വെണ്ടർ ഡീലും രേഖാമൂലം ആക്കാം.')],
 'വെണ്ടർ കരാർ കൃത്യമാക്കുക\nബിസിനസ് സുരക്ഷിതമാക്കുക', topics.CTAS['contract'][1], theme='tip',
 cap_ml='വെണ്ടർ കരാറുകളിൽ നിർബന്ധമായും ഉണ്ടാവേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Important things to include in vendor and supplier agreements for your business.',
 cap_mg='Vendor contractil nirmandamayum undavenda karyangal enthanennu ariyo?')
