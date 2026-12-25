# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd051', 'staff_left', 'B', 'office', 'സ്റ്റാഫ് ജോലി വിട്ട് കസ്റ്റമറെ\nകൊണ്ടുപോയാൽ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫ് ജോലി വിട്ട് കസ്റ്റമറെ കൊണ്ടുപോയാൽ തടയാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, ജോലി സമയത്ത് കസ്റ്റമർമാരെ സ്വന്തം ആവശ്യത്തിന് ഉപയോഗിക്കുന്നത് തടയാം.'), ('A', 'A', 'അത് കരാറിൽ എഴുതി വെച്ചാൽ മതിയോ?'), ('V', 'wide', 'കോൺഫിഡൻഷ്യാലിറ്റി ക്ലോസും നോൺ സോളിസിറ്റേഷൻ ക്ലോസും ചേർക്കണം.'), ('V', 'V', 'ജോലിയിലുള്ളപ്പോൾ കസ്റ്റമറെ കൊണ്ടുപോകുന്നത് കരാർ ലംഘനമാണ്.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ അഗ്രിമെന്റ് ശരിയാക്കാം.')],
 'കസ്റ്റമർ ഡാറ്റ സുരക്ഷിതമാക്കൂ\nകരാർ കൃത്യമാക്കൂ', topics.CTAS['staff'][0], theme='faq',
 cap_ml='സ്റ്റാഫ് ജോലി വിട്ട് പോകുമ്പോൾ കസ്റ്റമർമാരെ കൊണ്ടുപോകുന്നത് തടയാൻ ബിസിനസ് കരാറുകൾ എങ്ങനെ സഹായിക്കും എന്ന് നോക്കാം. കോൺഫിഡൻഷ്യാലിറ്റി ക്ലോസ് കൃത്യമായി ചേർക്കണം. നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn how to protect your business clients when staff leave by using proper confidentiality clauses. Send this to a friend who runs a business.',
 cap_mg='Staff joli vittu pokumbol customers kondupokunnathu thadayan business agreements engane sahayamakkum ennu nokku. Ithu ningalude koottukaranu ayachu kodukku.')

duo('sfd052', 'training_bond', 'A', 'shop', 'ട്രെയിനിംഗ് ബോണ്ട് നടക്കുമോ?', [('A', 'wide', 'സുരേഷേ, ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിച്ചാൽ മുഴുവൻ തുകയും ഈടാക്കാനാകുമോ?'), ('V', 'V', 'ബിനൂ, മുഴുവൻ തുകയും ഈടാക്കാൻ നിയമപരമായി ചിലപ്പോൾ കഴിഞ്ഞെന്ന് വരില്ല.'), ('A', 'A', 'എന്തുകൊണ്ടാണ് അങ്ങനെ പറയുന്നത്?'), ('V', 'wide', 'കോടതികൾ ന്യായമായ പരിശീലന ചെലവ് മാത്രമേ അനുവദിക്കൂ.'), ('V', 'V', 'യഥാർത്ഥ ചെലവ് എത്രയാണോ അതുമാത്രമേ നിയമപരമായി ഈടാക്കാൻ പറ്റൂ.'), ('A', 'wide', 'ബോണ്ട് വെക്കുമ്പോൾ ഇത് ശ്രദ്ധിക്കണം അല്ലേ.')],
 'പരിശീലന ചെലവ് മാത്രം\nനിയമപരമായി ഈടാക്കാം', topics.CTAS['staff'][1], theme='new',
 cap_ml='ട്രെയിനിംഗ് ബോണ്ട് വെക്കുമ്പോൾ മുഴുവൻ തുകയും ഈടാക്കാൻ പറ്റുമോ എന്നറിയാമോ? കോടതികൾ ന്യായമായ തുക മാത്രമേ അനുവദിക്കൂ. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know if training bonds can be fully recovered? Courts only allow reasonable training costs. Send this to your business friend.',
 cap_mg='Training bond vekkumbol muzhuvan thukayum eedakkan pattumo? Courtgal nyayamaya training cost matre anuvadikkoo. Ithu koottukaranu ayachu kodukku.')

duo('sft053', 'consultant_intern', 'B', 'cafe', 'കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ\nമതിയോ?', [('A', 'wide', 'റോഷാ, കൺസൾട്ടന്റിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുത്താൽ മതിയോ?'), ('V', 'V', 'ആൽവിനേ, കൺസൾട്ടന്റുകൾക്ക് സാധാരണ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ അല്ല വേണ്ടത്.'), ('A', 'A', 'പിന്നെ എന്ത് രേഖയാണ് നൽകേണ്ടത്?'), ('V', 'wide', 'അവർക്കായി പ്രത്യേകം കൺസൾട്ടന്റ് അഗ്രിമെന്റ് ആണ് ഉണ്ടാക്കേണ്ടത്.'), ('V', 'V', 'ജോലിയുടെ വ്യാപ്തിയും പ്രതിഫലവും അതിൽ വ്യക്തമായി എഴുതണം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ പുതിയ കരാർ തയാറാക്കാം.')],
 'കൺസൾട്ടന്റുകൾക്ക് വേണം\nప్రత్యేక കരാർ', topics.CTAS['staff'][0], theme='tip',
 cap_ml='കൺസൾട്ടന്റുകൾക്കും ഫ്രീലാൻസർമാർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ പോര, പ്രത്യേക കൺസൾട്ടന്റ് അഗ്രിമെന്റ് വേണം. ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Consultants and freelancers need a separate agreement, not an appointment letter. Send this to someone starting a business.',
 cap_mg='Consultantsinu appointment letter pora, special consultant agreement venam. Business cheyyunna ningalude koottukaranu ithu ayachu kodukku.')

