# book: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bkd009', 'salon', 'A', 'shop', 'സലൂണിൽ റിമൈൻഡർ നൽകി നോ-ഷോ കുറക്കാം', [('A', 'wide', 'സുരേഷേ, സ്ലോട്ട് ബുക്ക് ചെയ്താലും ഓര്മ്മ വീഴാൻ സാധ്യത ഉണ്ട്.'), ('V', 'V', 'ബിനൂ, അത് നോ-ഷോ ആയി മാറില്ലേ?'), ('A', 'A', 'ബുക്കിംഗിന് മുമ്പ് ഓട്ടോമേറ്റഡ് റിമൈൻഡർ സന്ദേശം അയയ്ക്കണം.'), ('V', 'wide', 'കസ്റ്റമർ ബുക്കിംഗ് റദ്ദാക്കുന്നതിന് മുൻപ് വിവരം കിട്ടും.')],
 'നോ-ഷോ കുറയ്ക്കൂ\nബിസിനസ് സുരക്ഷിതം', topics.CTAS['book'][0], theme='crm',
 cap_ml='സലൂൺ ബിസിനസിൽ നോ-ഷോ പ്രശ്നം.\nറിമൈൻഡർ സിസ്റ്റം നിർബന്ധമാണ്.\nനിങ്ങൾ റിമൈൻഡർ അയയ്ക്കുന്നുണ്ടോ?',
 cap_en='No-show problem in salons.\nReminder system is essential.\nDo you send reminders?',
 cap_mg='Salon business-il no-show problem.\nReminder system essential.\nNingal reminder ayaykkundoo?')
