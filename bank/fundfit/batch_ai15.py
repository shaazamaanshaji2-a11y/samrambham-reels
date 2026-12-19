# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd036', 'stock_credit', 'A', 'teashop', 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ\nഒളിഞ്ഞിരിക്കുന്ന ചെലവ്', [('A', 'wide', 'വിഷ്ണൂ, കടമായി സ്റ്റോക്ക് എടുത്താൽ പണം പിന്നീട് കൊടുത്താൽ മതിയല്ലോ?'), ('V', 'V', 'അനൂ, പക്ഷേ അവിടെ ഒരു ഒളിഞ്ഞ ചെലവുകൾ ഉണ്ട്.'), ('A', 'A', 'എന്ത് ചെലവാണ് വരുന്നത്?'), ('V', 'wide', 'ക്രെഡിറ്റ് വിലയും കാഷ് ഡിസ്കൗണ്ടും നഷ്ടമാകുന്നത് വലിയ തുകയാണ്.'), ('V', 'V', 'ചിലപ്പോൾ വർക്കിംഗ് ക്യാപിറ്റൽ ലോൺ ആണ് ഇതിനേക്കാൾ ലാഭം.'), ('A', 'wide', 'ഇത് കണക്കാക്കി നോക്കി മാത്രമേ സ്റ്റോക്ക് എടുക്കാവൂ.')],
 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ\nഒളിഞ്ഞ ചെലവ് നോക്കൂ.', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുത്തു മുന്നോട്ടു പോകുമ്പോൾ നഷ്ടപ്പെടുന്നത് എന്താണെന്ന് അറിയാമോ? കേരളത്തിലെ വ്യാപാരികൾ അറിഞ്ഞിരിക്കേണ്ടത്.',
 cap_en='Know the hidden costs of buying stock on credit before making your next purchase decision.',
 cap_mg='Kadamayi stock eduthu munnottu pokumbol nashtappedunnathu enthanennu ariamo?')
