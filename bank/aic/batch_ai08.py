# aic: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd034', 'agency', 'A', 'teashop', 'ഗ്രാഫിക്സ് തനിയെ വരാൻ എന്ത് ചെയ്യണം?', [('A', 'wide', 'വിഷ്ണൂ, പോസ്റ്റുകൾക്കായി ഗ്രാഫിക്സ്'), ('V', 'V', 'അനൂ, എഐ വഴി തയാറാക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ലളിതമായ ഡിസൈനുകൾ ഉണ്ടാക്കാനും'), ('V', 'wide', 'അത് ക്രമീകരിക്കാനും സാധിക്കും.')],
 'സമയം കുറയ്ക്കാം.\nജോലി എളുപ്പമാക്കാം.', topics.CTAS['aic'][0], theme='new',
 cap_ml='എഐ ഉപയോഗിച്ച് ഗ്രാഫിക്സ് എളുപ്പമാക്കാം. ഈ രീതി നിങ്ങൾ നോക്കിയിട്ടുണ്ടോ?',
 cap_en='Make graphics easy using AI. Have you checked out this method?',
 cap_mg='AI upayogichu graphics eluppamakkam. Ee reethi ningal nokkichittundo?')

duo('acd035', 'shop_owner', 'B', 'shop', 'പോസ്റ്റുകൾ ഷെഡ്യൂൾ ചെയ്യാൻ എന്ത് വേണം?', [('A', 'wide', 'സുരേഷേ, മുൻകൂട്ടി പോസ്റ്റുകൾ തയാറാക്കി'), ('V', 'V', 'ബിനൂ, വെക്കാൻ എന്താണ് വഴി?'), ('A', 'A', 'ഓട്ടോമേറ്റഡ് സംവിധാനം വഴി'), ('V', 'wide', 'കൃത്യസമയത്ത് പോസ്റ്റ് ചെയ്യാം.')],
 'പണികൾ എളുപ്പം.\nസമയം ലാഭം.', topics.CTAS['aic'][0], theme='faq',
 cap_ml='പോസ്റ്റുകൾ മുൻകൂട്ടി ഷെഡ്യൂൾ ചെയ്യുന്നതെങ്ങനെ? നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='How to schedule posts in advance? Ask your doubts.',
 cap_mg='Posts munkooti schedule cheyyunnatheganna? Ningalude samshayangal chodikko?')

duo('acd036', 'creator_business', 'A', 'home', 'കണ്ടന്റ് പ്ലാൻ ചെയ്യുമ്പോൾ ഇത് നോക്കണം', [('A', 'wide', 'അരുണേ, എല്ലാ ദിവസവും എന്ത് ഇടണം'), ('V', 'V', 'സ്നേഹേ, എന്ന് ആശയങ്ങൾ കിട്ടുന്നില്ലേ?'), ('A', 'A', 'ആശയങ്ങൾ കണ്ടെത്താൻ എഐ'), ('V', 'wide', 'ടൂളുകൾ ഉപയോഗിച്ച് നോക്കൂ.')],
 'ഇത് അയച്ചു കൊടുക്കൂ\nകൂട്ടുകാരന്.', topics.CTAS['aic'][0], theme='crm',
 cap_ml='കണ്ടന്റ് ആശയങ്ങൾ കണ്ടെത്താൻ എഐ സഹായിക്കും. ഈ റീൽ നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='AI helps find content ideas. Send this reel to your friend.',
 cap_mg='Content ashayangal kandethan AI sahajikum. Ee reel ningalude kootukaranu ayachu kodukku.')

