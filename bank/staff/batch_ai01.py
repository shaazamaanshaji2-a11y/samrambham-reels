# staff: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd001', 'training_bond', 'A', 'shop', 'ട്രെയിനിംഗ് ബോണ്ട് നടക്കുമോ?', [('A', 'wide', 'സുരേഷേ, ഞാൻ പുതിയ സ്റ്റാഫിന് ട്രെയിനിംഗ് കൊടുത്തു, ബോണ്ട് നടപ്പിലാക്കാനാകുമോ?'), ('V', 'V', 'ബിനൂ, ട്രെയിനിംഗ് ബോണ്ട് മുഴുവൻ തുകക്ക് അല്ല, യുക്തിയായ ചെലവുകൾക്ക് മാത്രം.'), ('A', 'A', 'എന്ത് തെളിവുകൾ വേണം?'), ('V', 'wide', 'ട്രെയിനിംഗ് ചെലവുകൾ രേഖപ്പെടുത്തി, അതിന്റെ അടിസ്ഥാനത്തിൽ നഷ്ടപരിഹാരം നൽകാം.'), ('V', 'V', 'കരാർ സ്റ്റാമ്പ് ചെയ്യണം, ഇല്ലെങ്കിൽ നിയമ പ്രശ്നം വരാം.'), ('A', 'wide', 'ഇപ്പോൾ ഞാൻ ശരിയായ ബോണ്ട് കരാർ തയ്യാറാക്കും.')],
 'കട തുറക്കുന്ന സുഹൃത്തിനെക്കായി\nഇത് അയയ്ക്കൂ', topics.CTAS['staff'][0], theme='faq',
 cap_ml='ലൈസൻസ്, GST, FSSAI എന്നിവയുടെ കൂടെ സ്റ്റാഫ് ട്രെയിനിംഗ് ബോണ്ട് ശ്രദ്ധിക്കുക. നിയമം അനുസരിച്ച് ചെലവുകൾ മാത്രം ആവശ്യമുണ്ട്. ഈ വിവരം കട തുടങ്ങുന്ന സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Consider staff training bonds along with licences, GST, FSSAI. Only reasonable costs are enforceable. Send this to a friend opening a shop.',
 cap_mg='License, GST, FSSAI okke koode staff training bond nokkuka. Reasonable cost matram enforceable. Ithu shop thurannu friendinu ayakk.')

