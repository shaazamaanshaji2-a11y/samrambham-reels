# staff: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sft038', 'staff_left', 'B', 'teashop', '3 കാര്യം: ജോലി വിട്ട സ്റ്റാഫ്\nമത്സരിച്ച് ബിസിനസ് തുടങ്ങിയാൽ?', [('A', 'wide', 'വിഷ്ണൂ, നമ്മുടെ കടയിൽ നിന്ന് ജോലി പഠിച്ച് പോയി തൊട്ടടുത്ത് തന്നെ സ്റ്റാഫ് കട തുടങ്ങിയാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'അനൂ, ജോലി വിട്ട ശേഷം മത്സരിക്കരുത് എന്ന ക്ലോസ് ഇന്ത്യയിൽ നടപ്പിലാക്കാൻ പ്രയാസമാണ്.'), ('A', 'A', 'അയ്യോ! അപ്പോൾ നമ്മുടെ ബിസിനസ് എങ്ങനെ സംരക്ഷിക്കും?'), ('V', 'wide', 'ഒന്നാമത്, ജോലിയിൽ ഇരിക്കുമ്പോൾ അവർ ഡാറ്റ ചോർത്തുന്നത് കരാർ വഴി തടയാം.'), ('V', 'V', 'രണ്ടാമത്, ബിസിനസിന്റെ രഹസ്യങ്ങൾ പുറത്തു വിടില്ലെന്ന് ഉറപ്പാക്കുന്ന കോൺഫിഡൻഷ്യാലിറ്റി കരാർ വേണം.'), ('A', 'wide', 'ശരിയാണ്, നോൺ കോംപീറ്റിനേക്കാൾ പ്രധാനം ഡാറ്റയും രഹസ്യങ്ങളും സംരക്ഷിക്കുന്നതാണല്ലേ.')],
 'ബിസിനസ് ഡാറ്റയും രഹസ്യങ്ങളും\nകരാർ വഴി സുരക്ഷിതമാക്കാം', topics.CTAS['staff'][1], theme='tip',
 cap_ml='സ്റ്റാഫ് ജോലി വിട്ടു പോകുമ്പോൾ ബിസിനസ് രഹസ്യങ്ങൾ സംരക്ഷിക്കാൻ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. നോൺ കോംപീറ്റ് ക്ലോസുകൾക്ക് നിയമപരമായി പരിമിതികളുണ്ട്. നിങ്ങളുടെ കരാറുകൾ കൃത്യമാക്കാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en='Protecting your business data is more effective than non-compete clauses. Learn how confidentiality agreements work under Indian law for Kerala businesses.',
 cap_mg='Staff joli vittu poyal malsarichu business thudangunnath thadayan mukhya kaaryangal sradhikkuka. Data and confidentiality protect cheyyan message cheyyoo.')

