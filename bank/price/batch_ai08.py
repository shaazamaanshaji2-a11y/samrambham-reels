# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd017', 'service_pricing', 'B', 'shop', 'നിങ്ങളുടെ വില നഷ്ടത്തിലാണോ എന്ന്\nനോക്കൂ.', [('A', 'wide', 'സുരേഷേ, കച്ചവടത്തിൽ സർവീസ് വില കണക്കാക്കുമ്പോൾ എവിടെയൊക്കെ തെറ്റാം?'), ('V', 'V', 'ബിനൂ, മറ്റുള്ളവരുടെ മാത്രം നോക്കി തുക ഇട്ടാൽ നഷ്ടം വരാം.'), ('A', 'A', 'അപ്പോൾ സ്വന്തം സമയം കൂട്ടണോ?'), ('V', 'wide', 'തീർച്ചയായും, സ്റ്റോക്ക്, സ്വന്തം സമയം, വാടക, ബില്ലുകൾ എല്ലാം വേണം.'), ('V', 'V', 'ഇവയെല്ലാം ചേർത്തുവെച്ചാൽ മാത്രമേ യഥാർത്ഥ ചെലവ് അറിയാൻ കഴിയൂ.'), ('A', 'wide', 'ഇനി മുതൽ എല്ലാം കൃത്യമായി കൂട്ടാം.')],
 'ചെലവുകൾ കൃത്യമായി കൂട്ടുക\nലാഭം ഉറപ്പാക്കുക', topics.CTAS['price'][0], theme='faq',
 cap_ml='കച്ചവടത്തിൽ വില നിശ്ചയിക്കുമ്പോൾ എല്ലാ ചെലവുകളും കണക്കിൽ എടുക്കണം. ഇത് നിങ്ങളുടെ ബിസിനസ് ലാഭകരമാക്കാൻ സഹായിക്കും. ഈ വിവരം അടുത്ത സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Calculate all your business costs properly before setting your service price. Send this to a business friend who needs it.',
 cap_mg='Kachavattil vila nishchayikkumbol ella chelavukalum kanakkil edukkanam. Send this to a friend starting a business.')
