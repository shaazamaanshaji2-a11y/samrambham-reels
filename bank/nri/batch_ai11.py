# nri: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrt029', 'returnee_loan', 'B', 'office', '3 കാര്യം: തിരിച്ചു വന്ന പ്രവാസിക്ക്\nസ്കീമുകൾ', [('A', 'wide', 'രാഹുലേ, 3 കാര്യം: തിരിച്ചു വന്ന പ്രവാസിക്ക് സ്കീമുകൾ'), ('V', 'V', 'നേഹേ, NORKA NDPREM ൽ ക്യാപിറ്റൽ സബ്സിഡി ലഭിക്കും.'), ('A', 'A', 'വായ്പ എത്രകാലം ലഭിക്കും?'), ('V', 'wide', 'മുതൽ 4 വർഷം പലിശ സബ്സിഡി.'), ('V', 'V', 'വായ്പയുടെ പലിശയും സബ്സിഡിയും ബാങ്ക് നൽകും.'), ('A', 'wide', 'ഇത് സഹപ്രവർത്തകനും പറയാം.')],
 'സ്കീമുകൾ ഉപയോഗിച്ച് ബിസിനസ്\nവളരാം.', topics.CTAS['nri'][0], theme='tip',
 cap_ml='തിരിച്ചു വന്നവർക്കുള്ള സ്കീമുകൾ. NORKA ക്യാപിറ്റൽ സബ്സിഡി, പലിശ സബ്സിഡി. ഇത് സഹപ്രവർത്തകനും അയക്കൂ?',
 cap_en='Schemes for returnees. NORKA capital subsidy, interest subsidy. Share with a colleague?',
 cap_mg='Schemes for returnees. NORKA capital subsidy, interest subsidy. Share with colleague?')

