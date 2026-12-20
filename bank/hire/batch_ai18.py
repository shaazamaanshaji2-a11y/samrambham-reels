# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd045', 'shop_staff', 'B', 'shop', 'കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ്\nലെറ്റർ വേണോ?', [('A', 'wide', 'സുരേഷേ, കടയിലേക്ക് പുതിയ സ്റ്റാഫിനെ വെക്കുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നിർബന്ധമാണോ?'), ('V', 'V', 'ബിനൂ, അതെ, നിയമപ്രകാരം ഏത് ജീവനക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകിയിരിക്കണം.'), ('A', 'A', 'ഇത് ചെറിയ കടകൾക്കും ബാധകമാണോ?'), ('V', 'wide', 'തീർച്ചയായും, ഷോപ്സ് ആക്ട് പ്രകാരം ജോലിയുടെ വിവരങ്ങളും ശമ്പളവും എഴുതി നൽകണം.'), ('V', 'V', 'ഇത് പിന്നീട് ഉണ്ടാകുന്ന തൊഴിൽ തർക്കങ്ങൾ ഒഴിവാക്കാൻ ഏറെ സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ ഇന്ന് തന്നെ പുതിയ സ്റ്റാഫിന് നൽകാം.')],
 'ഓരോ സ്റ്റാഫിനും\nഅപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകുക.', topics.CTAS['hire'][0], theme='crm',
 cap_ml='കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകേണ്ടത് നിയമപരമായി എത്രത്തോളം പ്രധാനമാണെന്ന് നോക്കാം. പുതിയ ജീവനക്കാരെ എടുക്കുമ്പോൾ ലൈസൻസ്, ഷോപ്സ് ആക്ട് എന്നിവ പാലിക്കേണ്ടതുണ്ട്. കേരളത്തിലെ ബിസിനസ് ഉടമകൾ ഈ നിയമങ്ങൾ അറിയുക.',
 cap_en='Learn why appointment letters are mandatory for shop staff under Kerala labour laws. Essential business compliance for store owners.',
 cap_mg='Kadayile staffinu appointment letter nalkendathu engane ennu nokku. Kerala business owners ithu ariyanam.')

duo('hrd046', 'hiring_mistake', 'A', 'office', 'തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ എന്ത്\nചെയ്യും?', [('A', 'wide', 'രാഹുലേ, ജോലിക്കെടുത്ത ആൾ പിന്നീട് പണി തന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, അത് ഒഴിവാക്കാൻ നിയമനത്തിന് മുൻപ് കൃത്യമായ ചോദ്യങ്ങൾ ചോദിക്കണം.'), ('A', 'A', 'എന്ത് തരത്തിലുള്ള ചോദ്യങ്ങളാണ് ചോദിക്കേണ്ടത്?'), ('V', 'wide', 'അവർ മുൻപ് ചെയ്ത ജോലികളെക്കുറിച്ച് മാത്രം ചോദിക്കുക, ഭാവിയിൽ ചെയ്യുമെന്നല്ല.'), ('V', 'V', 'കൂടാതെ റെഫറൻസും എഴുതി വാങ്ങിയ സമ്മതത്തോടെ ബാക്ക്ഗ്രൗണ്ട് ചെക്കും നടത്താം.'), ('A', 'wide', 'ഇനി മുതൽ ഈ രീതി തന്നെ പിന്തുടരാം.')],
 'മുൻകാല അനുഭവങ്ങൾ ചോദിക്കുക,\nതെറ്റായ നിയമനങ്ങൾ ഒഴിവാക്കുക.', topics.CTAS['hire'][1], theme='faq',
 cap_ml='ബിസിനസ്സിലേക്ക് തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ ഇന്റർവ്യൂ സമയത്ത് എന്തൊക്കെ ശ്രദ്ധിക്കണം? കേരളത്തിലെ സംരംഭകർക്കായി ലളിതമായ നിയമന ടിപ്പുകൾ. ജിഎസ്ടി, ലൈസൻസ് പോലെ തന്നെ പ്രധാനമാണ് ശരിയായ സ്റ്റാഫിനെ കണ്ടെത്തുന്നത്.',
 cap_en='How to avoid wrong hires in your business with proper interview questions and background checks. Kerala business tips.',
 cap_mg='Businessilekku thettaya ale edukkathirikkan enthu cheyyanam? Kerala business tips for smart hiring.')

duo('hrt047', 'first_employee', 'B', 'teashop', 'ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'വിഷ്ണൂ, ബിസിനസ്സിൽ ആദ്യമായി ഒരാളെ ജോലിക്കെടുക്കുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'അനൂ, റോൾ, സമയം, ജോലി ചെയ്യുന്ന സ്ഥലം, ശമ്പളം എന്നിവ വ്യക്തമായി എഴുതി തയ്യാറാക്കണം.'), ('A', 'A', 'ഇത് എവിടെ നിന്നൊക്കെ ആളുകളെ കണ്ടെത്താൻ പറ്റും?'), ('V', 'wide', 'റെഫറൻസുകൾ വഴിയോ ജോബ് പോർട്ടലുകൾ വഴിയോ അനുയോജ്യരായവരെ കണ്ടെത്താം.'), ('V', 'V', 'തുടർന്ന് എഴുതി തയ്യാറാക്കിയ പ്രൊബേഷൻ കാലയളവും നിയമിക്കുക.'), ('A', 'wide', 'ഇനി മുതൽ ഈ കാര്യങ്ങൾ കൃത്യമായി പാലിക്കാം.')],
 'ആദ്യ സ്റ്റാഫ് നിയമനം\nകൃത്യമായ പ്ലാനോടെ ചെയ്യുക.', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ആദ്യമായി ഒരു സ്റ്റാഫിനെ ജോലിക്കെടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. കേരളത്തിൽ പുതിയ സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Key points to remember when hiring your first employee for your business in Kerala. Send this to a friend starting a shop.',
 cap_mg='adyamayi staffine edukkumbol ariyendathokke. Send this to your friend starting a new business.')

