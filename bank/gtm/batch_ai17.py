# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gmd044', 'first_customers', 'B', 'shop', 'ആദ്യത്തെ പത്ത് കസ്റ്റമർമാരെ എങ്ങനെ\nകിട്ടും?', [('A', 'wide', 'സുരേഷേ, ആദ്യത്തെ പത്ത് കസ്റ്റമർമാരെ എങ്ങനെ കിട്ടും?'), ('V', 'V', 'ബിനൂ, നിങ്ങളുടെ പ്രോഡക്റ്റ് ആർക്കാണ് ആദ്യം ആവശ്യം എന്ന് നോക്കണം.'), ('A', 'A', 'അത് എങ്ങനെ കണ്ടെത്തും?'), ('V', 'wide', 'അവർ സമയം ചെലവഴിക്കുന്ന സ്ഥലങ്ങൾ കണ്ടെത്തണം.'), ('V', 'V', 'ഫൗണ്ടർ നേരിട്ട് വിറ്റു നോക്കി എതിർപ്പുകൾ മനസ്സിലാക്കുക.'), ('A', 'wide', 'ശരി, ഞാൻ അത് ചെയ്തു നോക്കാം.')],
 'ആദ്യ സെയിൽസ്\nഫൗണ്ടർ തന്നെ ചെയ്യുക', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ ആദ്യ കസ്റ്റമർമാരെ കണ്ടെത്താൻ ഒരു പ്ലാൻ വേണം. കേരളത്തിൽ പുതിയ സംരംഭകർ ഇത് എങ്ങനെ ശരിയാക്കും? ഈ വീഡിയോ ആർക്കെങ്കിലും അയച്ചു കൊടുക്കൂ.',
 cap_en='How to get your first ten customers for a new business in Kerala. Send this to a friend starting out.',
 cap_mg='Kerala business startup first customers plan. Share cheyyu ippo thanne.')

duo('gmd045', 'distributor_route', 'B', 'office', 'ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ?', [('A', 'wide', 'രാഹുലേ, ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ സാധനങ്ങൾ വിൽക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, അത് നിങ്ങളുടെ പ്രോഡക്റ്റിന്റെ സ്വഭാവം അനുസരിച്ചിരിക്കും.'), ('A', 'A', 'ഏതാണ് കൂടുതൽ എളുപ്പം?'), ('V', 'wide', 'കടകൾക്കും ഡിസ്ട്രിബ്യൂട്ടർമാർക്കും അവരുടെ മാർജിൻ നൽകണം.'), ('V', 'V', 'ഷെൽഫ് വില കണക്കാക്കി വേണം മുന്നോട്ട് പോകാൻ.'), ('A', 'wide', 'ഞാൻ മാർജിൻ കണക്കാക്കി നോക്കാം.')],
 'മാർജിൻ നോക്കി\nവില നിശ്ചയിക്കുക', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='ബിസിനസ് സാധനങ്ങൾ വിൽക്കാൻ ഡിസ്ട്രിബ്യൂട്ടർ വഴിയോ നേരിട്ടോ എന്നത് വലിയൊരു ചോദ്യമാണ്. കേരളത്തിലെ സംരംഭകർക്ക് ഇത് ഉപകാരപ്പെടും. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Distributor route or direct sales for your product in Kerala. Send this to your business partner.',
 cap_mg='Distributor vs direct sales in Kerala business. Share cheyyu.')

