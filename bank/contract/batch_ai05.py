# contract: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd008', 'vendor_deal', 'B', 'shop', 'വാട്സ്ആപ്പ് ചാറ്റ് മാത്രം വെച്ച്\nബിസിനസ് ഡീൽ ഉറപ്പിക്കാമോ?', [('A', 'wide', 'സുരേഷേ, സപ്ലയറുമായി എല്ലാ കാര്യങ്ങളും വാട്സ്ആപ്പിൽ സംസാരിച്ച് ഉറപ്പിച്ചു, വേറെ കരാർ വേണോ?'), ('V', 'V', 'ബിനൂ, ചാറ്റുകളും ഇമെയിലുകളും തെളിവായി ഉപയോഗിക്കാം, പക്ഷേ ഒരു കരാറിൻ്റെ ഗുണം കിട്ടില്ല.'), ('A', 'A', 'അതെന്താ അങ്ങനെ? ചാറ്റിൽ എല്ലാ കാര്യങ്ങളും വ്യക്തമായി പറഞ്ഞിട്ടുണ്ടല്ലോ?'), ('V', 'wide', 'പേയ്\u200cമെന്റ് രീതികളും സാധനം എത്തിക്കേണ്ട സമയവും ഒപ്പിട്ട കരാറിൽ ഉണ്ടാവുന്നത് തന്നെയാണ് സുരക്ഷിതം.'), ('V', 'V', 'തർക്കങ്ങൾ ഉണ്ടായാൽ വാട്സ്ആപ്പ് സ്ക്രീൻഷോട്ടുകളേക്കാൾ വേഗത്തിൽ പരിഗണിക്കപ്പെടുക ഒപ്പിട്ട കരാറാണ്.'), ('A', 'wide', 'ശരിയാണ്, വലിയ ഓർഡറുകൾ എടുക്കുമ്പോൾ ഇനി കൃത്യമായി പേപ്പറിൽ എഴുതി ഒപ്പിടാം.')],
 'ബിസിനസ് സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['contract'][1], theme='crm',
 cap_ml='വാട്സ്ആപ്പ് ചാറ്റുകൾ ബിസിനസ് ഇടപാടുകളിൽ സഹായകരമാണെങ്കിലും ഒരു ഒപ്പിട്ട കരാറിന് പകരമാവില്ല. വലിയ ഡീലുകൾ ചെയ്യുമ്പോൾ പേയ്\u200cമെന്റ് നിബന്ധനകളും സമയപരിധിയും വ്യക്തമാക്കുന്ന കരാർ നിർബന്ധമാണ്. ഇത് നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='While WhatsApp chats can serve as evidence, a signed written contract is much stronger for business deals. It clearly defines payment terms and delivery timelines. Send this to a business friend.',
 cap_mg='WhatsApp chatukal mathram vechu business deal urappikkunnathil riskundu. Signed contract undenkil tharkkangal niyamaparamayi neridan eluppamanu. Ithu ningalude koottukaranu ayachu kodukkoo.')

duo('ctt009', 'client_deal', 'B', 'cafe', '3 കാര്യം:\nബിസിനസ് കരാറിൽ ഉണ്ടാവേണ്ടത്', [('A', 'wide', 'റോഷാ, കസ്റ്റമറുമായി പുതിയൊരു പ്രോജക്ട് തുടങ്ങുകയാണ്, കരാറിൽ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം സ്കോപ്പ് ഓഫ് വർക്ക് കൃത്യമായി എഴുതണം, അതായത് നിങ്ങൾ എന്തൊക്കെ ചെയ്തു കൊടുക്കും എന്നത്.'), ('A', 'A', 'അത് കഴിഞ്ഞാൽ അടുത്ത പ്രധാന കാര്യം എന്താണ്?'), ('V', 'wide', 'രണ്ടാമത് പേയ്\u200cമെന്റ് രീതികളും സമയം തെറ്റിയാൽ എന്ത് സംഭവിക്കുമെന്നും കരാറിൽ വേണം.'), ('V', 'V', 'മൂന്നാമത് തർക്കങ്ങൾ ഉണ്ടായാൽ അത് എങ്ങനെ പരിഹരിക്കും എന്നതും ഇതിൽ വ്യക്തമാക്കണം.'), ('A', 'wide', 'ഇതൊക്കെ ഉണ്ടെങ്കിൽ കസ്റ്റമറുമായി പിന്നീട് പ്രശ്നങ്ങൾ വരുന്നത് ഒഴിവാക്കാം അല്ലേ?')],
 'വ്യക്തമായ കരാർ\nബിസിനസ് വളർത്തും', topics.CTAS['contract'][0], theme='tip',
 cap_ml='ബിസിനസ് കരാറുകൾ തയ്യാറാക്കുമ്പോൾ ജോലിയുടെ കൃത്യമായ വിവരങ്ങൾ, പണം നൽകേണ്ട രീതി, തർക്ക പരിഹാര മാർഗ്ഗങ്ങൾ എന്നിവ ഉൾപ്പെടുത്താൻ ശ്രദ്ധിക്കുക. ഇത് ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Key elements of a business contract include scope of work, payment terms, and dispute resolution. A well-drafted agreement protects both parties and ensures smooth operations. Comment for more details.',
 cap_mg='Business contract thayyarakkumpol scope of work, payment terms, tharkka pariharam enniva krithyamayi ezhuthanam. Ithu pinneedulla prashnangal ozhivakkan sahayikkum. Kooduthal ariyan comment cheyyu.')

