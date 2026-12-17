# staff: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sft027', 'training_bond', 'A', 'classroom', 'ട്രെയിനിംഗ് ബോണ്ട് നടക്കുമോ? എന്ത്\nചെയ്യണം? ശരിയാണോ?', [('A', 'wide', 'ആദർശേ, ട്രെയിനിംഗ് ബോണ്ട് നടക്കുമോ? എന്ത് ചെയ്യണം? ശരിയാണോ?'), ('V', 'V', 'നിമ്മീ, ബോണ്ട് മുഴുവൻ തുക ഈടാക്കാൻ സാധിക്കില്ല.'), ('A', 'A', 'കാരണം എന്ത്?'), ('V', 'wide', 'വിഭാഗം 74 അനുസരിച്ച് യുക്തിസഹമായ പരിഹാരം മാത്രം അംഗീകാരം ലഭിക്കും.'), ('V', 'V', 'അതായത് യഥാർത്ഥ പരിശീലന ചെലവ് മാത്രം ആവശ്യമാണ്.'), ('A', 'A', 'ഇത് എങ്ങനെ രേഖപ്പെടുത്താം?'), ('V', 'wide', 'ട്രെയിനിംഗ് ചെലവുകളുടെ രസീത്, ബില്ല് എന്നിവ ഒപ്പിട്ടു സൂക്ഷിക്കുക.'), ('A', 'wide', 'അപ്പോൾ ഞാൻ തയ്യാറാക്കാം! സഹപ്രവർത്തകനോട് പങ്കുവെക്കൂ.')],
 'ബോണ്ട് = ഭാഗികം\nരേഖകൾ = പ്രധാനമാണ്', topics.CTAS['staff'][0], theme='tip',
 cap_ml='ലൈസൻസ്, GST, FSSAI എല്ലാം ബിസിനസിന്റെ അടിസ്ഥാനം. ട്രെയിനിംഗ് ബോണ്ട് ശ്രദ്ധിക്കുക. ഇതിനെ ആരോട് പങ്കിടണം?',
 cap_en='Licences, GST, and FSSAI are the foundation of business. Pay attention to training bonds. Who should you share this with?',
 cap_mg='Licence, GST, FSSAI ellam businessinte adishthana aanu. Training bond shariyayi cheyyuka. Ith pole situationil enthavum info cheyyan?')

