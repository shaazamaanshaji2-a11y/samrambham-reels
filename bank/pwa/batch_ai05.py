# pwa: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pwd025', 'startup', 'B', 'teashop', 'പിഡബ്ല്യുഎ എന്നാൽ എന്താന്നറിയാമോ?', [('A', 'wide', 'വിഷ്ണൂ, വെബ്സൈറ്റും ആപ്പും ചേർന്ന പോലെയുള്ള ഒരു സംവിധാനമാണിത്.'), ('V', 'V', 'അനൂ, ഇത് ഡൗൺലോഡ് ചെയ്യാൻ സ്റ്റോർ വേണോ?'), ('A', 'A', 'ബ്രൗസർ വഴി നേരിട്ട് ഫോണിലേക്ക് എടുക്കാൻ സാധിക്കും.'), ('V', 'wide', 'ഫോണിലും കമ്പ്യൂട്ടറിലും ഒരേ പോലെ ഇത് പ്രവർത്തിക്കും.')],
 'ബ്രൗസർ വഴി എടുക്കാം\nഎളുപ്പമുള്ള മാർഗ്ഗം', topics.CTAS['pwa'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റും ആപ്പും പോലെ പ്രവർത്തിക്കുന്ന പുതിയ സാങ്കേതിക വിദ്യയാണിത്.',
 cap_en='This is a technology that works like both a website and an app.',
 cap_mg='Website-um app-um pole pravarthikkunna puthiya sankethika vidhyayanithu.')
