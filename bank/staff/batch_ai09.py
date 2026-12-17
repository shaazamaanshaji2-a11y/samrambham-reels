# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sft017', 'staff_left', 'A', 'cafe', '3 കാര്യം: ജോലി വിട്ടാൽ മത്സരിക്കരുത്', [('A', 'wide', 'റോഷാ, ജോലി വിട്ടുപോകുന്ന സ്റ്റാഫ് ബിസിനസ് മത്സരിച്ചാൽ തടയാനാകുമോ?'), ('V', 'V', 'ആൽവിനേ, പിന്നീട് മത്സരിക്കരുത് എന്ന ക്ലോസ് നടപ്പിലാക്കാൻ പ്രയാസമാണ്.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ബിസിനസ് സംരക്ഷിക്കേണ്ടത്?'), ('V', 'wide', 'രഹസ്യസ്വഭാവം കാത്തുസൂക്ഷിക്കുന്ന കരാറുകൾ ഒപ്പിടുവിക്കുക.'), ('V', 'V', 'കമ്പനിയുടെ ഡാറ്റയും വിവരങ്ങളും സുരക്ഷിതമായി സൂക്ഷിക്കുക.'), ('A', 'wide', 'ഇത് കരാറിൽ കൃത്യമായി എഴുതി വെക്കണം അല്ലേ?')],
 'രഹസ്യസ്വഭാവം വഴി\nബിസിനസ് സംരക്ഷിക്കാം.', topics.CTAS['staff'][0], theme='tip',
 cap_ml='സ്റ്റാഫ് ജോലി വിട്ടുപോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ബിസിനസ് സുരക്ഷിതമാക്കാൻ.',
 cap_en='Three key things to protect your business information when staff leave your office.',
 cap_mg='Three important things about staff exit and non compete rules. Send this to a friend starting a company.')

