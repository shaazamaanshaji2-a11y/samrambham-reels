# aic: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd005', 'coach', 'B', 'classroom', 'എഐ കണ്ടന്റ് സിസ്റ്റം എങ്ങനെ?', [('A', 'wide', 'ആദർശേ, എഐ കൊണ്ട് എല്ലാ ദിവസവും കണ്ടന്റ് പോസ്റ്റ് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'നിമ്മീ, ഏതൊക്കെ തരം തെറ്റുകൾ സംഭവിക്കാം?'), ('A', 'A', 'ഒരേ വാക്ക്, ഒരേ തോണൽ, ഒരേ ഈമോജി - ഇവ എല്ലാം ചോർന്നേക്കാം.'), ('V', 'wide', 'എഐക്ക് വൈവിധ്യം വേണം, അല്ലാത്താൽ ബോറിംഗ്.')],
 'എഐക്ക് വൈവിധ്യം വേണം.\nഅല്ലാത്താൽ ബോറിംഗ്.', topics.CTAS['aic'][0], theme='new',
 cap_ml='ബിസിനസ് ഉടമകൾക്ക് എഐ കണ്ടന്റ് ഓട്ടോമേഷൻ വേണമെങ്കിൽ, ആദ്യം ചോദിക്കുന്നത് ഇതാണ്. കുറഞ്ഞത് 3 നിയമങ്ങൾ എഐക്ക് നൽകുക. മറ്റുള്ളവർക്ക് ഉപകരിക്കും, നിങ്ങളുടെ സിസ്റ്റം എങ്ങനെ നിർമ്മിച്ചു?',
 cap_en='Business owners asking about AI content automation. Start with at least 3 rules for your AI. It helps others. How did you build your system?',
 cap_mg='Business owners asking about AI content automation. Start with at least 3 rules for your AI. It helps others. How did you build your system?')
