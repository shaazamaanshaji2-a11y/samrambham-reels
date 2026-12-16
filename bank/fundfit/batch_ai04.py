# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fft007', 'stock_credit', 'B', 'teashop', '3 കാര്യം: കടമായി സ്റ്റോക്ക്\nഎടുക്കുമ്പോൾ', [('A', 'wide', 'വിഷ്ണൂ, കടമായി സ്റ്റോക്ക് എടുക്കുന്നതിൽ എന്താ കുഴപ്പം?'), ('V', 'V', 'അനൂ, സപ്ലൈയർ നൽകുന്ന വിലകൂടുതൽ പലരും ശ്രദ്ധിക്കാറില്ല.'), ('A', 'A', 'അത് നഷ്ടമാണോ?'), ('V', 'wide', 'ക്യാഷ് ഡിസ്\u200cകൗണ്ട് നഷ്ടപ്പെടുന്നത് വലിയ ബാധ്യതയാണ്.'), ('V', 'V', 'വർക്കിംഗ് ക്യാപിറ്റൽ ലോൺ പലപ്പോഴും ലാഭകരമാണ്.'), ('A', 'wide', 'ശരി, ഇനി ഇത് നോക്കി ചെയ്യാം.')],
 'കടം വാങ്ങുന്ന സ്റ്റോക്കിന്,\nമറഞ്ഞിരിക്കുന്ന വലിയ വിലയുണ്ട്.', topics.CTAS['fundfit'][1], theme='tip',
 cap_ml='കടമായി സ്റ്റോക്ക് വാങ്ങുമ്പോൾ ഈ ചെറിയ കാര്യങ്ങൾ ശ്രദ്ധിച്ചില്ലെങ്കിൽ നഷ്ടം ഉറപ്പാണ്.',
 cap_en='The hidden cost of buying stock on credit for small businesses.',
 cap_mg='Kadamayi stock vangumbol hidden cost enthanuennu ariyamo? Ithariyan ee reel kanuka.')
