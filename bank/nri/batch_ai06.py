# nri: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrt016', 'returnee_loan', 'B', 'office', '3 കാര്യം: പ്രവാസി പിഎംഇജിപി ലോൺ\nഎടുക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, പ്രവാസികൾ പിഎംഇജിപി ലോണിന് അപേക്ഷിക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ഒന്ന്, പുതിയ യൂണിറ്റുകൾക്ക് മാത്രമേ അപേക്ഷിക്കാൻ സാധിക്കൂ.'), ('A', 'A', 'വേറെന്തൊക്കെ ഉപാധികൾ ആണുള്ളത്?'), ('V', 'wide', 'രണ്ട്, പത്ത് ലക്ഷത്തിന് മുകളിലുള്ള മാനുഫാക്ചറിംഗ് പ്രൊജക്റ്റുകൾക്ക് എട്ടാം ക്ലാസ് പാസാകണം.'), ('V', 'V', 'മൂന്ന്, ഒരു കുടുംബത്തിൽ നിന്ന് ഒരാൾക്ക് മാത്രമേ സബ്സിഡി ലഭിക്കൂ.'), ('A', 'wide', 'മനസ്സിലായി, സ്കീം ഗൈഡ്\u200cലൈൻസ് നോക്കി ചെയ്യാം.')],
 'നിയമങ്ങൾ മനസ്സിലാക്കൂ\nലോണിന് അപേക്ഷിക്കൂ', topics.CTAS['nri'][1], theme='tip',
 cap_ml='പ്രവാസികൾ പിഎംഇജിപി സ്കീം വഴി ബിസിനസ് ലോൺ അപേക്ഷിക്കുമ്പോൾ അറിയേണ്ട പ്രധാന കാര്യങ്ങൾ. നിർദ്ദേശങ്ങൾ പൂർണ്ണമായി മനസ്സിലാക്കി മാത്രം തുക കണ്ടെത്താൻ ശ്രമിക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ തീർന്നോ?',
 cap_en='Important conditions for returnees applying for business loans under the PMEGP scheme. Make sure to check the latest live guidelines. Did you get your doubts clarified?',
 cap_mg='Pravasikal PMEGP scheme vazhi business loan apekshikkumbol ariyenda pradhaana kaaryangal. Nirdheshangal poornamayi meassilaakki maathram thudangoo. Ningalude samshayangal theerno?')

