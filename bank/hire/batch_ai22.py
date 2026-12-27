# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd057', 'shop_staff', 'B', 'shop', 'കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ്\nലെറ്റർ വേണോ?', [('A', 'wide', 'സുരേഷേ, കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണോ?'), ('V', 'V', 'ബിനൂ, അതെ, പുതിയ ലേബർ കോഡ് അനുസരിച്ച് നിയമന ഉത്തരവ് നിർബന്ധമാണ്.'), ('A', 'A', 'അതുകൊണ്ട് എന്താണ് പ്രധാന ഗുണം?'), ('V', 'wide', 'ജോലി സമയവും ശമ്പളവും വ്യക്തമായി എഴുതി വെക്കണം.'), ('V', 'V', 'ഇത് തൊഴിൽ തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ലെറ്റർ നൽകാം.')],
 'ഓരോ ജീവനക്കാരനും\nനിയമന ഉത്തരവ് നൽകുക.', topics.CTAS['hire'][0], theme='crm',
 cap_ml='കേരളത്തിൽ കടകളിലും സ്ഥാപനങ്ങളിലും ജോലി ചെയ്യുന്ന സ്റ്റാഫിന് നിയമന ഉത്തരവ് നൽകേണ്ടത് നിയമപരമായി ആവശ്യമാണ്. ശമ്പളവും സമയവും കൃത്യമായി രേഖപ്പെടുത്തുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് കൂട്ടുകാരുമായി പങ്കുവെക്കൂ.',
 cap_en='Appointment letters for shop staff in Kerala are important under current labour rules. Keep records clear to avoid issues. Send this to a friend starting a business.',
 cap_mg='Keralathil kadakalilum stapanangalum joli cheyyunna staffinu appointment letter nalkanathu niyamaparamayi avasyamanu. Send this to a friend starting a shop.')

duo('hrd058', 'hiring_mistake', 'B', 'office', 'തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ എന്ത്\nചെയ്യും?', [('A', 'wide', 'രാഹുലേ, തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹേ, എല്ലാവർക്കും ഒരേ ചോദ്യങ്ങൾ ചോദിക്കുക.'), ('A', 'A', 'അത് എങ്ങനെ സഹായിക്കും?'), ('V', 'wide', 'കഴിവുകൾ പരിശോധിക്കാൻ ചെറിയൊരു ടാസ്ക് നൽകുക.'), ('V', 'V', 'അവർ മുൻപ് ചെയ്ത കാര്യങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുക.'), ('A', 'wide', 'ഇനി മുതൽ ഇന്റർവ്യൂവിൽ ഇത് പാലിക്കാം.')],
 'മുൻപ് ചെയ്തത് ചോദിക്കുക,\nചെറിയ ടാസ്ക് നൽകുക.', topics.CTAS['hire'][1], theme='faq',
 cap_ml='ബിസിനസ്സിലേക്ക് ശരിയായ ആളെ തിരഞ്ഞെടുക്കാൻ ഒരേ ചോദ്യങ്ങളും ചെറിയൊരു ടാസ്കും ഉപയോഗിക്കുക. ഇത് തെറ്റായ നിയമനങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. ഈ വിവരം പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Choose the right candidate by asking standard questions and giving a practical task. Send this to a friend who is hiring for their team.',
 cap_mg='Businessesil sariyaya ale thiranj edukkan ore chodyangalum cheriya oru taskum upayogikkuka. Send this to a friend who is hiring.')

duo('hrt059', 'first_employee', 'A', 'cafe', '3 കാര്യം: ആദ്യത്തെ സ്റ്റാഫിനെ\nഎടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'റോഷാ, 3 കാര്യം: ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്'), ('V', 'V', 'ആൽവിനേ, ജോലിയുടെ ഉത്തരവാദിത്തങ്ങളും സമയവും കൃത്യമായി പറയുക.'), ('A', 'A', 'ശമ്പളത്തിന്റെ കാര്യം എങ്ങനെ തീരുമാനിക്കും?'), ('V', 'wide', 'ശമ്പള സ്കെയിലും മറ്റ് ആനുകൂല്യങ്ങളും മുൻകൂട്ടി നിശ്ചയിക്കണം.'), ('V', 'V', 'എഴുതപ്പെട്ട നിയമങ്ങളും പ്രൊബേഷൻ കാലയളവും വെക്കുക.'), ('A', 'wide', 'ഇനി ഇത് കൃത്യമായി പാലിക്കാം.')],
 'ഉത്തരവാദിത്തങ്ങൾ എഴുതി വെക്കുക,\nപ്രൊബേഷൻ കാലയളവ് വെക്കുക.', topics.CTAS['hire'][0], theme='tip',
 cap_ml='ആദ്യമായി ഒരു ജീവനക്കാരനെ നിയമിക്കുമ്പോൾ ജോലിയുടെ സ്വഭാവവും സമയവും ശമ്പളവും വ്യക്തമായി ധരിപ്പിക്കുക. കേരളത്തിലെ സംരംഭകർക്കായി ഈ വിവരം ഷെയർ ചെയ്യൂ.',
 cap_en='When hiring your first employee in Kerala, define roles, work hours, and pay bands clearly. Send this to a friend starting out.',
 cap_mg='First aayittu oralai legal aayi edukkumbol responsibilities vyaktamayi parayuka. Send this to a friend starting a new venture.')

