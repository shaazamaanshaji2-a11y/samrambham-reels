# aic: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd017', 'agency', 'A', 'cafe', 'എഐ പോസ്റ്റ് സിസ്റ്റം എങ്ങനെ?', [('A', 'wide', 'റോഷാ, എഐ ക്യാപ്ഷൻ, സ്ക്രിപ്റ്റ്, ഗ്രാഫിക്സ് ഡ്രാഫ്റ്റ് ചെയ്യാം.'), ('V', 'V', 'ആൽവിനേ, എല്ലാ ദിവസവും സെഡ്ജൂൾ ചെയ്യാം?'), ('A', 'A', 'സെഡ്ജൂളിംഗ് സിസ്റ്റം ഉപയോഗിച്ച് മൂന്ന് ദിവസം മുൻപേ പോസ്റ്റ് ചെയ്യാം.'), ('V', 'wide', 'സമയം ലഭ്യമാകുന്നു, ഗുണനീതി നിലനിൽക്കുന്നു.')],
 'സമയം ലഭ്യം\nഗുണനീതി നിലനിൽക്കുന്നു', topics.CTAS['aic'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ഷോപ് ഉള്ളവർക്ക് എഐ സെഡ്ജൂളിംഗ് സിസ്റ്റം സഹായിക്കും. ക്യാപ്ഷൻ, സ്ക്രിപ്റ്റ്, ഗ്രാഫിക്സ് ഓട്ടോമേറ്റ് ചെയ്യാം. എന്നാൽ ഹ്യൂമൻ ചെക്ക് പ്രധാനം. നിങ്ങളുടെ സെഡ്ജൂളിംഗ് ഹ്യൂമൻ പരിശോധിക്കുന്നുണ്ടോ?',
 cap_en='Online shop owners can use AI scheduling systems. Captions, scripts, graphics can be automated. But human check is important. Do you check your scheduling manually?',
 cap_mg='Online shop owners can use AI scheduling systems. Captions, scripts, graphics can be automated. But human check is important. Do you check your scheduling manually?')

duo('acd020', 'busy_owner', 'A', 'hotellobby', 'എഐ കണ്ടന്റ് സിസ്റ്റം സുരക്ഷിതമോ?', [('A', 'wide', 'ജെയ്സൺ, എഐ കണ്ടന്റ് ഓട്ടോമേറ്റ് ചെയ്യാൻ കഴിയും.'), ('V', 'V', 'നീതൂ, സുരക്ഷിതമെന്ന് എങ്ങനെ ഉറപ്പ്?'), ('A', 'A', 'റൂൾസ് നൽകി, ഓരോ പോസ്റ്റും ചെക്ക് ചെയ്യാൻ.'), ('V', 'wide', 'റൂൾസും ചെക്കും സുരക്ഷിതം.')],
 'റൂൾസും ചെക്കും\nസുരക്ഷിതം', topics.CTAS['aic'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ഷോപ് ഉള്ളവർക്ക് എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ സുരക്ഷിതമാണ്. എന്നാൽ റൂൾസ് നൽകി, ഓരോ പോസ്റ്റും ചെക്ക് ചെയ്യാൻ. നിങ്ങളുടെ കണ്ടന്റ് സിസ്റ്റം ഹ്യൂമൻ ചെക്ക് ചെയ്യുന്നുണ്ടോ?',
 cap_en='Online shop owners can use AI content automation safely. But you must give rules and check each post. Do you check your content system manually?',
 cap_mg='Online shop owners can use AI content automation safely. But you must give rules and check each post. Do you check your content system manually?')

duo('act021', 'agency', 'B', 'classroom', '3 കാര്യം: എഐ കണ്ടന്റ്', [('A', 'wide', 'ആദർശേ, റൂൾസ് നൽകി, ഗുണനീതി ചെക്ക് ചെയ്യാൻ.'), ('V', 'V', 'നിമ്മീ, ബ്രാൻഡ് ഗൈഡ് നൽകി, ടോൺ കൃത്യമാക്കാൻ.'), ('A', 'A', 'സെഡ്ജൂളിംഗ് സിസ്റ്റം ഉപയോഗിച്ച്, സമയം ലഭ്യമാക്കാനും.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ചെയ്താൽ സുരക്ഷിതം.')],
 'ഈ മൂന്ന് കാര്യങ്ങൾ\nസുരക്ഷിതം', topics.CTAS['aic'][0], theme='tip',
 cap_ml='വെബ്സൈറ്റ് അല്ലെങ്കിൽ ഓൺലൈൻ ഷോപ് ഉള്ളവർക്ക് എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ സഹായിക്കും. എന്നാൽ റൂൾസ്, ബ്രാൻഡ് ഗൈഡ്, ചെക്ക് പ്രധാനം. അല്ലെങ്കിൽ പോസ്റ്റുകൾ തെറ്റായ വഴിയിലാകും. നിങ്ങളുടെ കണ്ടന്റ് സിസ്റ്റം സുരക്ഷിതമാണോ?',
 cap_en='Website or online shop owners can use AI content automation. But rules, brand guide, check are important. Otherwise, posts may go wrong. Is your content system safe?',
 cap_mg='Website or online shop owners can use AI content automation. But rules, brand guide, check are important. Otherwise, posts may go wrong. Is your content system safe?')

