# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd021', 'new_product_price', 'B', 'shop', 'നിങ്ങളുടെ വില ഇപ്പോൾ നഷ്ടത്തിലാണോ\nസുഹൃത്തേ?', [('A', 'wide', 'സുരേഷേ, പുതിയ ഉൽപ്പന്നത്തിന് തുക നിശ്ചയിക്കുമ്പോൾ എവിടെ തുടങ്ങണം?'), ('V', 'V', 'ബിനൂ, എല്ലാ ചിലവുകളും കൃത്യമായി കൂട്ടിയെടുക്കണം ആദ്യം.'), ('A', 'A', 'എന്തൊക്കെയാണ് ആ ചിലവുകൾ കൃത്യമായി വരുന്നത്?'), ('V', 'wide', 'സാധനങ്ങളുടെ വില, സ്വന്തം സമയം, വാടക, കറന്റ് ബില്ല്.'), ('V', 'V', 'കൂടാതെ പാക്കിംഗ്, ഡെലിവറി, ജിഎസ്ടി എന്നിവയും മറക്കരുത്.'), ('A', 'A', 'ഇതെല്ലാം നോക്കി ഇനി എങ്ങനെ ലാഭം വെക്കും?'), ('V', 'wide', 'ചിലവ് കൂട്ടിയ ശേഷം വേണം മാർജിൻ ചേർക്കാൻ.'), ('A', 'wide', 'ശരി, ഇനി മുതൽ ഇത് നോക്കി മാത്രമേ ചെയ്യൂ.')],
 'എല്ലാ ചിലവുകളും കൂട്ടുക\nകൃത്യമായി മാർജിൻ വെക്കുക', topics.CTAS['price'][0], theme='faq',
 cap_ml='ബിസിനസ്സിൽ ഉൽപ്പന്നങ്ങൾക്ക് തുക നിശ്ചയിക്കുമ്പോൾ എല്ലാ ചിലവുകളും കണക്കിൽ പെടുത്തണം. സ്വന്തം സമയവും വാടകയും വരെ ഇതിൽ ഉൾപ്പെടുന്നു.',
 cap_en='When setting product prices in business, all costs including your own time and rent must be accounted for.',
 cap_mg='Bissinassil ulppannangalkku thuka nishchayikkumbol ella chilavukalum kanakkil peduthanam.')
