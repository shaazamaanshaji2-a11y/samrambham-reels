# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prt025', 'discount_trap', 'A', 'teashop', '3 കാര്യം:\nഡിസ്കൗണ്ട് നൽകുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത് എന്താണ്?'), ('V', 'V', 'അനൂ, ഒന്നാമത്, ചിലവുകൾ\nഎപ്പോഴും കുറവായിരിക്കണം.'), ('V', 'V', 'രണ്ടാമത്, വിൽപന വില\nചിലവിലും താഴെ പോകരുത്.'), ('V', 'wide', 'മൂന്നാമത്, കടത്തിന്റെ\nലാഭം കണക്കാക്കണം.'), ('A', 'A', 'ഇത് അറിയാതെയാണ്\nപലരും ഓഫർ തരുന്നത്.'), ('A', 'wide', 'ഇനി ഇത് സുഹൃത്തുക്കൾക്ക്\nഅച്ചടിച്ച് നൽകാം.')],
 'ഡിസ്കൗണ്ട് നൽകുമ്പോൾ\nഈ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['price'][0], theme='tip',
 cap_ml='ഡിസ്കൗണ്ട് നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ. കട നടത്തുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three things to keep in mind when offering discounts in your shop.',
 cap_mg='Discount nalkumbol shraddhikkenda moonu karyangal. Kada nadathunna suhruthinu ayachu kodukkoo.')

