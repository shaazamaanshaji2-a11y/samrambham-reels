# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd019', 'home_seller_price', 'A', 'shop', 'നിങ്ങളുടെ വില ഇപ്പോൾ നഷ്ടത്തിലാണോ\nകൂട്ടുകാരാ?', [('A', 'wide', 'സുരേഷേ, വീട്ടിൽ ഉണ്ടാക്കി വിൽക്കുമ്പോൾ എന്റെ വില നഷ്ടത്തിലാണോ?'), ('V', 'V', 'ബിനൂ, ചെലവുകൾ എല്ലാം കൃത്യമായി കൂട്ടിയാൽ മാത്രമേ അത് അറിയാൻ പറ്റൂ.'), ('A', 'A', 'എന്തൊക്കെയാണ് ആ ചെലവുകൾ കൃത്യമായി കൂട്ടേണ്ടത്?'), ('V', 'wide', 'സാധനങ്ങൾ, പാക്കിങ്, കറന്റ് ചാർജ്, സ്വന്തം അധ്വാനം എന്നിവയും കൂട്ടണം.'), ('V', 'V', 'ഇവയെല്ലാം ഒഴിവാക്കിയാൽ കിട്ടുന്ന തുക മാത്രമാണ് നിങ്ങളുടെ യഥാർത്ഥ ലാഭം.'), ('A', 'wide', 'ഇനി മുതൽ ഞാൻ എല്ലാ ചെലവുകളും കൃത്യമായി കൂട്ടും.')],
 'ചെലവുകൾ കൂട്ടാതെ\nവില നിശ്ചയിക്കരുത്.', topics.CTAS['price'][0], theme='faq',
 cap_ml='ബിസിനസ്സ് തുടങ്ങുമ്പോൾ ചെലവുകൾ കൃത്യമായി കണക്കാക്കുക. ഇത് നിങ്ങളുടെ ലാഭം ഉറപ്പാക്കാൻ സഹായിക്കും. ഈ വിവരം സ്വന്തമായി കട നടത്തുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Calculate all your business costs properly. This helps ensure your profit. Send this information to a friend running their own shop.',
 cap_mg='Bussiness thudangumbol chelavukal krithyamayi kanakkanam. Ithu ningalude labham urappakkan sahayamakum. Ee vivaram swanthamayi kada nadathuna suhruthinu ayachu kodukku.')
