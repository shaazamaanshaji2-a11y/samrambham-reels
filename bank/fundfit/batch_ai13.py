# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd032', 'stock_credit', 'B', 'teashop', 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ എന്താണ്\nശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'വിഷ്ണൂ, കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ ഉള്ള പ്രശ്നം എന്താണ്?'), ('V', 'V', 'അനൂ, സപ്ലയറുടെ ക്രെഡിറ്റ് വിലയും ക്യാഷ് ഡിസ്കൗണ്ടും നോക്കണം.'), ('A', 'A', 'അത് ലോണിനേക്കാൾ കൂടുമോ?'), ('V', 'wide', 'ചിലപ്പോൾ വർക്കിംഗ് ക്യാപിറ്റൽ ലോൺ ആണ് കൂടുതൽ ലാഭകരം.'), ('V', 'V', 'ഒളിഞ്ഞ ചെലവുകൾ പലപ്പോഴും ആരും ശ്രദ്ധിക്കാറില്ല.'), ('A', 'wide', 'ഇനിമുതൽ കണക്കുകൾ കൃത്യമായി നോക്കി മാത്രം സ്റ്റോക്ക് എടുക്കാം.')],
 'കടം വാങ്ങും മുൻപ്\nചെലവ് കണക്കാക്കൂ.', topics.CTAS['fundfit'][1], theme='faq',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കുന്നതിന്റെ ഒളിഞ്ഞ ചെലവുകൾ അറിയാമോ? കേരളത്തിലെ ഷോപ്പ് ഉടമകൾ അറിഞ്ഞിരിക്കേണ്ടത്. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know the hidden costs of buying stock on credit? Essential for Kerala shop owners. Send this to someone who needs it.',
 cap_mg='Kadamayi stock edukkuvante hidden costs ariyo? Send this to someone who needs it.')
