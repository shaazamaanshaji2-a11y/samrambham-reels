# price: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd005', 'discount_trap', 'B', 'shop', 'ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ ലാഭം എത്ര\nപോകും? എങ്ങനെ കണക്കാക്കാം', [('A', 'wide', 'സുരേഷേ, ഡിസ്കൗണ്ട് കണക്കുകൂട്ടൽ - കട'), ('V', 'V', 'ബിനൂ, ആദ്യം മൊത്തം ചെലവ് കണ്ടെത്തി, അതിന് മുകളിലുള്ള വിലയിൽ ഡിസ്കൗണ്ട് കുറയ്ക്കുക.'), ('A', 'A', '10% ഡിസ്കൗണ്ട് ആണെങ്കിൽ ലാഭം എത്ര?'), ('V', 'wide', 'ലാഭം = (വില - ചെലവ്) - (വില × ഡിസ്കൗണ്ട്%). ചെലവിന് മീതെ ഡിസ്കൗണ്ട് നൽകുക.'), ('V', 'V', 'ഇത് സുഹൃത്ത് അഹ്മദിന് അയക്കൂ, അവന്റെ പുതിയ കടയ്ക്ക് സഹായകരം.'), ('A', 'wide', 'ഇപ്പൊൾ എന്റെ പ്രൈസിംഗ് ഷീറ്റ് അപ്ഡേറ്റ് ചെയ്യുന്നു.')],
 'അഹ്മദിന് ഇതു സഹായിക്കും\nവില ക്രമീകരണം എളുപ്പം', topics.CTAS['price'][1], theme='faq',
 cap_ml='ലിസന്\u200dസ്, GST, ട്രേഡ് മാര്\u200dക്ക് എന്നിവയുടെ പ്രാധാന്യം ഡിസ്കൗണ്ട് കണക്കിൽ. നിങ്ങളുടെ സുഹൃത്ത് അഹ്മദിന് ഇത് അയക്കൂ.',
 cap_en='The importance of licence, GST and trade mark in discount calculations. Send this to your friend Ahmad.',
 cap_mg='Licence, GST, trade mark importance discount calculation-le. Ningalude friend Ahmad-ine it send cheyyu.')
