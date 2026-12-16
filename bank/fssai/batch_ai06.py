# fssai: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fst013', 'packaged_food', 'A', 'shop', '3 കാര്യം: ഫുഡ് ലേബലിൽ നിർബന്ധമായും\nവേണം', [('A', 'wide', 'സുരേഷേ, പാക്ക് ചെയ്ത ഭക്ഷണ സാധനങ്ങളുടെ ലേബലിൽ എന്തൊക്കെ നൽകണം?'), ('V', 'V', 'ബിനൂ, മൂന്ന് കാര്യങ്ങൾ പ്രധാനമാണ്. പതിനാലക്ക എഫ്എസ്എസ്എഐ നമ്പറും ലോഗോയും കൃത്യമായി കൊടുക്കണം.'), ('A', 'A', 'ബാക്കി രണ്ട് കാര്യങ്ങൾ ഏതെല്ലാമാണ്?'), ('V', 'wide', 'ചേരുവകളുടെ വിവരങ്ങളും, വെജ് ആണോ നോൺ വെജ് ആണോ എന്ന് വ്യക്തമാക്കുന്ന ലോഗോയും വേണം.'), ('V', 'V', 'കൂടാതെ നിർമ്മാണ തീയതിയും അലർജൻ മുന്നറിയിപ്പുകളും കൊടുക്കാൻ മറക്കരുത്.'), ('A', 'wide', 'ഇനി പ്രിന്റ് ചെയ്യുമ്പോൾ ഈ കാര്യങ്ങൾ ഉറപ്പാക്കാം.')],
 'ശരിയായ ലേബലിംഗ്\nബ്രാൻഡ് വിശ്വാസ്യത കൂട്ടും', topics.CTAS['fssai'][1], theme='tip',
 cap_ml='പാക്കേജ്ഡ് ഫുഡ് വിൽക്കുമ്പോൾ ലേബലിൽ എഫ്എസ്എസ്എഐ നമ്പർ അടക്കം നിയമപരമായ വിവരങ്ങൾ ഉണ്ടാകണം. തെറ്റായ ലേബലുകൾ ഒഴിവാക്കൂ. ഭക്ഷണ ബിസിനസ് ചെയ്യുന്നവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Pre-packaged food products must display FSSAI number and essential labelling details according to FSSAI standards. Share this with packaged food business owners.',
 cap_mg='Packaged food vilkkumbol label-il FSSAI number adakkam niyamaparamaaya vivarangal undaakanam. Food business cheyyunnavarkku ithu ayachu kodukkoo.')

