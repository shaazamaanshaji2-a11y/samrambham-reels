# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd014', 'startup_founder', 'A', 'cafe', 'നല്ല ഡിസൈൻ എന്നാൽ കളർ മാത്രവുമല്ല', [('A', 'wide', 'റോഷാ, ഭംഗിയുള്ള നിറങ്ങൾ മാത്രം പോരെ?'), ('V', 'V', 'ആൽവിനേ, ആളുകൾക്ക് ജോലി വേഗത്തിൽ തീർക്കാൻ പറ്റണം.'), ('A', 'A', 'അതിന് ലളിതമായ വഴികൾ ഉണ്ടായിരിക്കണം.'), ('V', 'wide', 'പ്രവർത്തനം സുഗമമാകുന്നതാണ് നല്ല ഡിസൈൻ.')],
 'പ്രവർത്തനം പ്രധാനം\nകളർ മാത്രമല്ല', topics.CTAS['uiux'][0], theme='faq',
 cap_ml='നല്ല ഡിസൈൻ എന്നാൽ നിറങ്ങൾ മാത്രമല്ലെന്ന് അറിയാമോ? ഉപയോക്താക്കൾക്ക് കാര്യങ്ങൾ എളുപ്പത്തിൽ ചെയ്യാൻ കഴിയുന്നത് എങ്ങനെയാണ്? നിങ്ങളുടെ പ്രൊജക്റ്റിൽ ഇത് എങ്ങനെ ബാധകമാകുന്നു?',
 cap_en='Did you know good design is not just about colors? How can users complete tasks easily? How does this apply to your project?',
 cap_mg='Nalla design ennal nirangal mathramallennu arinjamo? Upabhokthakkalukku karyangal eluppathil cheyyan kazhiyunathu engane aanu? Ningalude project-il ithu engane baadakamakunnu?')
