# pay: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd026', 'twenty_staff', 'A', 'office', 'എത്ര ജീവനക്കാരായാൽ പിഎഫ് രജിസ്ട്രേഷൻ\nഎടുക്കണം?', [('A', 'wide', 'രാഹുലേ, എന്റെ സ്ഥാപനത്തിൽ സ്റ്റാഫുകളുടെ എണ്ണം കൂടുന്നു, പിഎഫ് എടുക്കേണ്ടത് എപ്പോഴാണ്?'), ('V', 'V', 'നേഹേ, ഇരുപത് ജീവനക്കാരായാൽ സ്ഥാപനം പിഎഫ് പരിധിയിൽ വരും.'), ('A', 'A', 'ഇരുപതിൽ താഴെയാണെങ്കിൽ പേടിക്കേണ്ടതില്ലേ?'), ('V', 'wide', 'അതെ, എന്നാൽ ഇരുപത് പേരായാൽ നിയമപരമായി രജിസ്റ്റർ ചെയ്യണം.'), ('V', 'V', 'ജീവനക്കാരുടെ ശമ്പള പരിധിയും നിയമത്തിൽ കൃത്യമായി പറയുന്നുണ്ട്.'), ('A', 'wide', 'എന്നാൽ ഉടൻ തന്നെ കണക്കുകൾ പരിശോധിച്ച് നടപടി എടുക്കാം.')],
 'ഇരുപത് സ്റ്റാഫുള്ള സുഹൃത്തിന്\nഈ വിവരങ്ങൾ അയച്ചു കൊടുക്കൂ', topics.CTAS['pay'][1], theme='faq',
 cap_ml='നിങ്ങളുടെ സ്ഥാപനത്തിൽ ജീവനക്കാർ കൂടുകയാണോ? പിഎഫ് നിയമങ്ങൾ കൃത്യമായി മനസ്സിലാക്കുക. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Are your employees increasing in Kerala business? Understand EPF rules. Send this to a business owner.',
 cap_mg='Ningalude sthapanathil staff koodukayanu engil PF niyamangal ariyakaye theeru. Ee video business nadathunna suhruthin ayachu kodukkoo.')
