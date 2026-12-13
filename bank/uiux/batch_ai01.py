# uiux: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd002', 'website_owner', 'B', 'cafe', 'ബിൽഡ് ചെയ്യും മുൻപ് \nഫിഗ്മ പ്രോട്ടോടൈപ്പ് \nഎന്തിന്?', [('A', 'wide', 'റോഷാ, കോഡ് എഴുതും മുൻപ് \nപ്രോട്ടോടൈപ്പ് ഒരുക്കുന്നത് \nപണം ലാഭിക്കും.'), ('V', 'V', 'ആൽവിനേ, അത് ഏതെവിടെ \nഉപയോഗിക്കും?'), ('A', 'A', 'ക്ലിക്കേബിൾ ഡിസൈന്് \nപരിശോധിച്ച് പിഴവുകൾ \nകണ്ടെത്താൻ സഹായിക്കും.'), ('V', 'wide', 'കോഡ് മാറ്റാൻ \nമുൻപ് ഡിസൈന്് മാറ്റുന്നത് \nഎളുപ്പമാണ്.')],
 'പ്രോട്ടോടൈപ്പ്യിൽ \nപിഴവ് \nകണ്ടെത്തുക', topics.CTAS['uiux'][0], theme='new',
 cap_ml='ബിൽഡ് ചെയ്യും മുൻപ് ഫിഗ്മ \nപ്രോട്ടോടൈപ്പ് ഒരുക്കുന്നത് എന്തിന്? കോഡ് \nമാറ്റുന്നതിനേക്കാൾ ഡിസൈന്് മാറ്റുന്നത് എളുപ്പമാണ്. \nനിങ്ങളുടെ പ്രോജക്റ്റിൽ ഇത് ചെയ്യുന്നുണ്ടോ?',
 cap_en='Why make a Figma \nbefore building? Changing \nis easier than changing code. Do you do this in your project?',
 cap_mg='Build cheyyum mumpu Figma \nprototype orukkathu \nethinu? Kodu mathunnathin©kkçççu design \nmadhunathu elupamaanu. Ninge \nproject-il ithu cheyyunnaundo?')
