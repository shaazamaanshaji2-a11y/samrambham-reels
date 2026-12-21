# co: written by a free AI (zai / glm-4.7-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('klt041', 'town_business', 'A', 'cafe', 'K-Smart ട്രേഡ് ലൈസൻസ് എങ്ങനെ എടുക്കാം?', [('A', 'wide', 'റോഷാ, K-Smart ട്രേഡ് ലൈസൻസ് എങ്ങനെ എടുക്കാം?'), ('V', 'V', 'ആൽവിനേ, കെ-സ്മാർട്ട് വെബ്സൈറ്റില് ഡിപ്പോസിറ്റ് ചെയ്യുക.'), ('A', 'A', 'പണം കൊടുത്താല് അത് സ്വയം നടക്കുമോ?'), ('V', 'wide', 'അല്ല, പട്ടിക നോക്കി അംഗീകരിക്കും.'), ('V', 'V', 'കടയുടെ പേര് കൃത്യമായി നൽകേണ്ടതാണ്.'), ('A', 'wide', 'ഫോം തയ്യാറാക്കും.')],
 'കടയുടെ പേര് കൃത്യമായി നൽകുക', topics.CTAS['co'][0], theme='tip',
 cap_ml='കെ-സ്മാർട്ടില് ട്രേഡ് ലൈസൻസ് എടുക്കാന് കൃത്യമായ സ്ഥലം വേണം. നിങ്ങളുടെ കടയുടെ പേര് കൃത്യമായി നൽകണം. ഈ റീൽ നിങ്ങളുടെ കടത്തിന് ആരംഭിക്കുന്ന സഹോദരനുള്ളതാണ് എന്ന് അയക്കുക.',
 cap_en='You need the exact location for K-Smart trade license. Give your shop name clearly. Send this reel to your brother starting a shop.',
 cap_mg='K-smart la trade license edukkan kruya lokam vendi. Nee kattinude name kruya vendi. Send this reel to your brother starting a shop.')

duo('kld042', 'no_staff_shop', 'B', 'shop', 'സ്റ്റാഫില്ലാത്ത കടയ്ക്ക് ഷോപ്സ് ആക്ട്\nവേണോ?', [('A', 'wide', 'സുരേഷേ, സ്റ്റാഫില്ലാത്ത കടയ്ക്ക് ഷോപ്സ് ആക്ട് വേണോ?'), ('V', 'V', 'ബിനൂ, ജീവനക്കാരുടെ എണ്ണം അത് വല്ലാതെ.'), ('A', 'A', 'എല്ലാ കടകള്ക്കും നിയമമാണോ?'), ('V', 'wide', 'അതെ, ആരംഭിക്കുമ്പോള് 60 ദിവസത്തിനകത്ത് നോട്ടീസ്.'), ('V', 'V', 'സ്ഥലാധികാരിയുടെ ലൈസൻസ് കോപ്പി ചേര്ക്കേണ്ടതാണ്.'), ('A', 'wide', 'ഇന്ന് ആരംഭിക്കും.')],
 'ഒരു ജീവനക്കാരും ഇല്ലാത്ത\nകടയ്ക്കും ലൈസൻസ്', topics.CTAS['co'][0], theme='new',
 cap_ml='കേരളത്തില് എല്ലാ കടകളും ഷോപ്സ് ആക്ട് നിയമത്തില് ഉള്പ്പെടുന്നു. ഒരു ജീവനക്കാരനും ഇല്ലാത്ത കടയ്ക്കും ലൈസൻസ് ആവശ്യമാണ്. ഈ റീൽ ഗാല്ഫില് ജോലി ചെയ്യുന്ന സഹോദരനുള്ളതാണ് എന്ന് അയക്കുക.',
 cap_en='All shops in Kerala come under the Shops Act. Even shops with no workers need a licence. Send this reel to your brother working in the Gulf.',
 cap_mg='Kerala la alla kattakalum shops act nilezhuthundu. Oru jeevanakkaranum illatha kattinkum license avashyamundu. Send this reel to your brother working in Gulf.')

