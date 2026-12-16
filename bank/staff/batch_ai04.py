# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sfd004', 'training_bond', 'B', 'office', 'ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിച്ചാൽ\nസ്റ്റാഫ് പോകില്ലേ?', [('A', 'wide', 'രാഹുലേ, ട്രെയിനിംഗ് ബോണ്ട് ഒപ്പിടുവിച്ചാൽ സ്റ്റാഫ് ജോലി വിട്ടു പോകില്ലേ?'), ('V', 'V', 'നേഹേ, മുഴുകുട തുക ഈടാക്കാൻ കോടതി അനുവദിക്കില്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെയാണ് നഷ്ടം ഒഴിവാക്കുക?'), ('V', 'wide', 'യഥാർത്ഥ പരിശീലന ചെലവ് മാത്രമാണ് കോടതി അനുവദിക്കാറുള്ളത്.'), ('V', 'V', 'സെക്ഷൻ എഴുപത്തിനാല് അനുസരിച്ച് ന്യായമായ തുക മാത്രമേ ഈടാക്കാൻ സാധിക്കൂ.'), ('A', 'wide', 'ഞാൻ ഇനി നിയമപരമായി മാത്രം കരാർ ഉണ്ടാക്കാം.')],
 'യഥാർത്ഥ പരിശീലന ചെലവ് മാത്രം,\nബോണ്ട് തുകകളിൽ നിയമം\nശ്രദ്ധിക്കുക.', topics.CTAS['staff'][0], theme='faq',
 cap_ml='സ്റ്റാഫ് ട്രെയിനിംഗ് ബോണ്ട് നിയമപരമായി നിലനിൽക്കുമോ? ബിസിനസ് കരാറുകൾ തയ്യാറാക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='Are staff training bonds legally enforceable in full? Learn what courts allow regarding training costs in Kerala businesses.',
 cap_mg='Staff training bond niyamaparamaayi nilanilkumo? Business kararangal thayarakkumbol arinjirikkanulla karyangal.')
