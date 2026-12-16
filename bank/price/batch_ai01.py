# price: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prt003', 'new_product_price', 'B', 'cafe', '3 കാര്യം: തുക നിശ്ചയിക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'റോഷാ, 3 കാര്യം: തുക നിശ്ചയിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം ചെലവ്, സമയം, GST, മടക്കങ്ങൾ എന്നിവ കൂട്ടി നോക്കുക.'), ('A', 'A', 'പിന്നെ?'), ('V', 'wide', 'മാർജിന് 25% ചേർക്കുക, മത്സരം വില പരിശോധിക്കുക.'), ('V', 'V', 'പാക്കേജിംഗ്, ഡെലിവറി ചാർജ് എന്നിവയും ഉൾപ്പെടുത്തണം.'), ('A', 'wide', 'അവസാനമായി എന്ത് ചെയ്യണം?')],
 'മൊത്തം ചെലവ് + 25% മാർജിന്\nമത്സര വില പരിശോധിച്ച് തുക\nനിശ്ചയിക്കുക', topics.CTAS['price'][0], theme='tip',
 cap_ml='പുതിയ ഉൽപ്പന്നം തുക നിശ്ചയിക്കാനുള്ള 3 കാര്യങ്ങൾ. ചെലവും മാർജിനും GST ഉൾപ്പെടെ. ചോദിക്കാമോ?',
 cap_en='Three things to consider when pricing a new product: cost, margin, GST. Any questions?',
 cap_mg='New product thuk nishchayikkunna 3 vidhikal. Cost, margin, GST include. Enikk question?')

