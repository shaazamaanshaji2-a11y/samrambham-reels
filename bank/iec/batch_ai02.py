# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('iet006', 'first_import', 'A', 'teashop', '3 കാര്യം: ആദ്യ ഇംപോർട്ടിൽ\nശ്രദ്ധിക്കേണ്ടത് എന്ത്?', [('A', 'wide', 'വിഷ്ണൂ, ആദ്യ ഇംപോർട്ടിൽ ശ്രദ്ധിക്കേണ്ടത് എന്ത്?'), ('V', 'V', 'അനൂ, ഐഇസി എടുത്തതുകൊണ്ട് മാത്രം ഇറക്കുമതി എളുപ്പമാകില്ല.'), ('A', 'A', 'പിന്നെ എന്തൊക്കെ നോക്കണം?'), ('V', 'wide', 'സാധനങ്ങളുടെ എച്ച്എസ് കോഡ് കണ്ടെത്തി മൊത്ത ചിലവ് കണക്കാക്കണം.'), ('V', 'V', 'കസ്റ്റംസ് ക്ലിയറൻസിനായി ഐസ്ഗേറ്റിൽ ബിൽ ഓഫ് എൻട്രി ഫയൽ ചെയ്യണം.'), ('A', 'A', 'സമയം വൈകിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'wide', 'വൈകിയാൽ അധിക സൂക്ഷിപ്പ് കൂലി നൽകേണ്ടി വരും.'), ('A', 'wide', 'ഞാൻ ഈ വിവരങ്ങൾ ശ്രദ്ധിക്കാം.')],
 'ഇറക്കുമതി ചെയ്യുമ്പോൾ\nനിയമങ്ങൾ അറിയുക', topics.CTAS['iec'][0], theme='tip',
 cap_ml='ഇറക്കുമതി ബിസിനസ് ചെയ്യുന്നവർ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് പങ്കുവെക്കൂ.',
 cap_en='Important tips for import business in Kerala. Share with your business partners.',
 cap_mg='Important tips for import business. Share this to your friend.')

