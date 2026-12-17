# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd008', 'training_bond', 'B', 'office', 'ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിച്ചാൽ\nമുഴുവൻ തുകയും ഈടാക്കാനാകുമോ?', [('A', 'wide', 'രാഹുലേ, ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിച്ചാൽ മുഴുവൻ തുകയും സ്റ്റാഫ് തരുമോ?'), ('V', 'V', 'നേഹേ, ഇല്ല, കോടികൾ മുഴുവൻ ഈടാക്കാൻ നിയമപരമായി എളുപ്പമല്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് ഇത് കോടതി കാണുന്നത്?'), ('V', 'wide', 'യഥാർത്ഥ ട്രെയിനിംഗ് ചിലവ് മാത്രമാണ് കോടതി അനുവദിക്കാറുള്ളത്.'), ('V', 'V', 'ചിലവ് കൃത്യമായി രേഖപ്പെടുത്തി വെച്ചാൽ മാത്രമേ ഗുണമുള്ളൂ.'), ('A', 'wide', 'ശരി, ഞാൻ ഇനി നിയമപരമായ ചിലവുകൾ മാത്രം ഉൾപ്പെടുത്താം.')],
 'യഥാർത്ഥ ചിലവ് മാത്രം;\nനിയമം നോക്കി ചെയ്യൂ.', topics.CTAS['staff'][0], theme='faq',
 cap_ml='സ്റ്റാഫ് ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? യഥാർത്ഥ ചിലവുകൾ മാത്രമാണ് ഇതിൽ ഈടാക്കാൻ നിയമപരമായി സാധിക്കുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to keep in mind when having staff sign a training bond for your business. Only actual training costs are legally recoverable. Send this important information to your business partner.',
 cap_mg='Staff training bond oppiduvikkumbol shraddhikkenda karyangal entakkanea? Yathartha chilavukal mathramanu ithil edakkan niyamaparamaayi sadikkuka. Ee vivaram ningalude business kuttukaran ayakku kodukku.')
