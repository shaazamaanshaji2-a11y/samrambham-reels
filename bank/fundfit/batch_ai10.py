# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fft025', 'partnership_raise', 'A', 'office', '3 കാര്യം: പാർട്ണർഷിപ്പിൽ ഇൻവെസ്റ്റർ', [('A', 'wide', 'രാഹുലേ, 3 കാര്യം: പാർട്ണർഷിപ്പിൽ ഇൻവെസ്റ്റർ'), ('V', 'V', 'നേഹേ, പാർട്ണർഷിപ്പ് ഫേമിന് ഷെയറുകൾ ഇല്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് നിക്ഷേപം സ്വീകരിക്കുക?'), ('V', 'wide', 'ഒന്നുകിൽ പുതിയ പങ്കാളിയായി ചേർക്കണം.'), ('V', 'V', 'അല്ലെങ്കിൽ കമ്പനിയായി മാറ്റേണ്ടി വരും.'), ('A', 'wide', 'പാർട്ണേഴ്സിന്റെ അനുവാദം വേണോ?')],
 'പങ്കാളികളുടെ സമ്മതം വേണം\nനിയമങ്ങൾ അറിഞ്ഞു ചെയ്യുക', topics.CTAS['fundfit'][0], theme='tip',
 cap_ml='പാർട്ണർഷിപ്പ് ബിസിനസ്സിലേക്ക് പുതിയ നിക്ഷേപകരെ കൊണ്ടുവരുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Important things to know when bringing an investor into a partnership firm in Kerala.',
 cap_mg='Partnership businessilekku investorne konduvarumbol ariyeenda karyangal.')

