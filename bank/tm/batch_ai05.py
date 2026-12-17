# tm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd011', 'copied_brand', 'B', 'office', 'ബിസിനസ് പേര് ഒരാൾ കോപ്പി ചെയ്താൽ\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'രാഹുലേ, എന്റെ ഫുഡ് ബ്രാൻഡിന്റെ പേര് ഒരാൾ കോപ്പി ചെയ്ത് പുതിയ ഷോപ്പ് ഇട്ടു.'), ('V', 'V', 'നേഹേ, നിങ്ങൾ ഈ പേര് ട്രേഡ് മാർക്ക് രജിസ്ട്രിയിൽ ഫയൽ ചെയ്തിട്ടുണ്ടോ?'), ('A', 'A', 'കമ്പനി രജിസ്ട്രേഷൻ ഉണ്ടല്ലോ, അത് പോരേ?'), ('V', 'wide', 'പോരാ, കമ്പനി പേര് കിട്ടിയത് കൊണ്ട് ബ്രാൻഡ് പേരിന് സംരക്ഷണം കിട്ടില്ല.'), ('V', 'V', 'രജിസ്റ്റർ ചെയ്ത ബ്രാൻഡ് ആണെങ്കിൽ അവർക്കെതിരെ ലീഗൽ നോട്ടീസ് അയക്കാം.'), ('A', 'wide', 'അപ്പോൾ ആദ്യം തന്നെ ട്രേഡ് മാർക്ക് എടുക്കുന്നതാണ് ബുദ്ധി അല്ലേ?')],
 'പേര് മാത്രം പോരാ\nരജിസ്ട്രേഷൻ വേണം', topics.CTAS['tm'][1], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് പേര് മറ്റാരെങ്കിലും ഉപയോഗിക്കുന്നുണ്ടോ? കമ്പനി രജിസ്ട്രേഷൻ മാത്രം ബ്രാൻഡിന് സംരക്ഷണം നൽകില്ല. ട്രേഡ് മാർക്ക് രജിസ്ട്രി വഴി ബ്രാൻഡ് പേര് സുരക്ഷിതമാക്കാം.',
 cap_en="Is someone using your business name? Company registration alone doesn't protect your brand. Secure your name through the Trade Marks Registry.",
 cap_mg='Ningalude business peru mattoral upayogikkunnundo? Company registration mathram brandinu samrakshanam nalkilla. Trademark registry vazhi peru rakshikkam.')
