# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd014', 'client_deal', 'B', 'teashop', 'സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റ്\nകോടതിയിൽ സ്വീകാര്യമാണോ?', [('A', 'wide', 'വിഷ്ണൂ, സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റ് കോടതിയിൽ സ്വീകാര്യമാണോ?'), ('V', 'V', 'അനൂ, അല്ല, കേരള സ്റ്റാമ്പ് ആക്ട് അനുസരിച്ച് പ്രശ്നമാണ്.'), ('A', 'A', 'അത് ശരിയാക്കാൻ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'കുറവുളള സ്റ്റാമ്പ് ഡ്യൂട്ടിയും പിഴയും ഒടുക്കണം.'), ('V', 'V', 'ഇ-സ്റ്റാമ്പിംഗ് വഴിയും ഇത് എളുപ്പത്തിൽ ചെയ്യാം.'), ('A', 'wide', 'ഇത് പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയക്കാം.')],
 'സ്റ്റാമ്പ് ഇല്ലെങ്കിൽ\nതെളിവായി കിട്ടില്ല', topics.CTAS['contract'][0], theme='new',
 cap_ml='സ്റ്റാമ്പ് ഇല്ലാത്ത എഗ്രിമെന്റുകൾക്ക് നിയമപരമായ സാധുത ഉണ്ടോ? കേരള സ്റ്റാമ്പ് ആക്ട് പറയുന്നതെന്ത്?',
 cap_en='Are unstamped agreements legally valid? What the Kerala Stamp Act says about documents.',
 cap_mg='Stamp illatha agreementsukalkku niyamaparamaaya sadhuth undo? Kerala Stamp Act parayunnathentu?')

