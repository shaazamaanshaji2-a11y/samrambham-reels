# contract: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctt005', 'staff_contract', 'A', 'home', '3 കാര്യങ്ങൾ: കരാർ തയ്യാറാക്കുമ്പോൾ', [('A', 'wide', 'അരുണേ, വീട് ഓഫിസിൽ സ്റ്റാഫ് കരാർ തയാറാക്കുന്നു, എന്തു ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, പാർട്ടി വിവരങ്ങൾ, ജോലി വിവരണം, ശമ്പളവും പേയ്മെന്റ്, ജോലി സമയം, രഹസ്യധാരണം'), ('A', 'A', 'പെൻഷൻ, എംപ്ലോയി ബെനിഫിറ്റുകൾ?'), ('V', 'wide', 'ഇവ നിർബന്ധമല്ല, പക്ഷേ ഉൾപ്പെടുത്തിയാൽ തൊഴിൽ സംതൃപ്തി വർധിക്കും'), ('V', 'V', 'ക്ലോസ് ചെയ്ത ശേഷം, നിയമം പ്രകാരം സ്റ്റാമ്പ് ചെയ്യണം, ഇല്ലെങ്കിൽ തെളിവ് ബലഹീനമാകും'), ('A', 'wide', 'ഇപ്പോൾ സ്റ്റാമ്പ് ചെയ്തു, കരാർ ഫയലിൽ സൂക്ഷിക്കും')],
 'സ്റ്റാഫ് കരാർ മുഴുവൻ\nഉൾപ്പെടുത്തുക\nസ്റ്റാമ്പ് ചെയ്ത് നിയമപരമായി\nഉറപ്പാക്കൂ', topics.CTAS['contract'][0], theme='tip',
 cap_ml='ലൈസൻസ്, ജി.എസ്.ടി, ഫ്സ്സായി, ട്രേഡ്\u200cമാർക്ക്, ലോൺ, കേരളം എന്നിവയുമായി ബന്ധപ്പെട്ട നിയമങ്ങൾ. സ്റ്റാഫ് കരാർ തയ്യാറാക്കുമ്പോൾ 3 പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ഇത് നിങ്ങള്ക്ക് ഉപകാരമോ?',
 cap_en='Licenses, GST, FSSAI, trademark, loan, Kerala related regulations. When preparing a staff contract, focus on three key points. Is this useful for you?',
 cap_mg='License, GST, FSSAI, trademark, loan, Kerala rules. Staff contract prepare cheyyumbo 3 main points nokku. Ith useful ano?')

