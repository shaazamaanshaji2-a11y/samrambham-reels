# price: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd004', 'service_pricing', 'A', 'shop', 'കുടുംബ കടയിൽ ഇപ്പോൾ നിങ്ങളുടെ വില\nനഷ്ടത്തിലാണോ?', [('A', 'wide', 'സുരേഷേ, കുടുംബ കടയിൽ ഇപ്പോൾ നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ?'), ('V', 'V', 'ബിനൂ, വില നഷ്ടം ആകുന്നത് ചെലവുകൾ കൂട്ടുമ്പോൾ. ചെലവ്, സമയം, വാടക, GST എല്ലാം കൂട്ടുക.'), ('A', 'A', 'എന്ത് ചെലവുകൾ കൂടുതലാണെന്ന് എങ്ങനെ കണ്ടുപിടിക്കും?'), ('V', 'wide', 'ബുക്ക്കീപ്പിംഗ് വഴി ചെലവുകൾ വേർതിരിക്കുക, ഓരോ ഇനത്തിനും വില ചേർക്കുക.'), ('V', 'V', 'കുറഞ്ഞ വിലയിൽ ലാഭം ഇല്ലെങ്കിൽ ബിസിനസ് നിലനിൽക്കില്ല.'), ('A', 'wide', 'ഇപ്പോൾ ചെലവ് പരിശോധിച്ച്, വില 10% ഉയർത്തും.')],
 'വില ഉയർത്താൻ ചെലവുകൾ\nവേർതിരിക്കണം\nലാഭം ഉറപ്പാക്കാൻ', topics.CTAS['price'][0], theme='faq',
 cap_ml='വില നിർണ്ണയം, GST, FSSAI, Kerala ബിസിനസ് വിജയത്തിന്. സുഹൃത്തിന് അയച്ചു തരൂ',
 cap_en='Business growth, GST, FSSAI, Kerala. Send to a friend',
 cap_mg='Business growth, GST, FSSAI, Kerala. Send to a friend')
