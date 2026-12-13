# app: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('apd028', 'institute', 'A', 'classroom', 'പി ഡബ്ല്യു എ എന്താണ്?', [('A', 'wide', 'ആദർശേ, ആപ്പ് പോലെ തോന്നുന്നു, പക്ഷേ ഇൻസ്റ്റാൾ ചെയ്യാൻ വേണ്ട.'), ('V', 'V', 'നിമ്മീ, ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു?'), ('A', 'A', 'വെബ്സൈറ്റ് പോലെ തുറക്കുന്നു, ആപ്പിന്റെ പോലെ ഉപയോഗിക്കാം.'), ('V', 'wide', 'ഇൻസ്റ്റാൾ ചെയ്യാൻ മടിയാക്കുന്ന കസ്റ്റമേഴ്സിന് ഇത് മികച്ചത്.')],
 'ഇൻസ്റ്റാൾ വേണ്ട ആപ്പ്.\nആ ആശയം PWA.', topics.CTAS['app'][0], theme='new',
 cap_ml='ഇൻസ്റ്റാൾ ചെയ്യാൻ വേണ്ട ആപ്പ് സാധ്യത? PWA എന്ന് പൊതുവെ അറിയപ്പെടുന്ന ഈ സാങ്കേതികവിദ്യ മനസ്സിലാക്കുക. കസ്റ്റമേഴ്സിന് എളുപ്പമാക്ക നിർമ്മിക്കുക. നിങ്ങളുടെ ബിസിനസിന് ഇത് മികച്ചതാണോ?',
 cap_en='Can you have an app without installing? Learn about Progressive Web Apps (PWA). It makes it easier for customers. Is it right for your institute?',
 cap_mg='Install cheyyan vendu app? PWA enna? Enthal karyam thanni? Enthal chudikkam?')
