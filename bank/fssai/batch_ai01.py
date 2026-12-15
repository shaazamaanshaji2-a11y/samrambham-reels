# fssai: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd002', 'cloud_kitchen', 'A', 'office', 'ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ എന്തൊക്കെ വേണം?', [('A', 'wide', 'രാഹുലേ, ക്ലൗഡ് കിച്ചൻ തുടങ്ങാൻ FSSAI ലൈസൻസ് ആവശ്യമായോ?'), ('V', 'V', 'നേഹേ, ഓരോ പ്രീമിസും ഒരു ലൈസൻസ്, അതിനാൽ നിങ്ങളുടെ കിച്ചനും രജിസ്റ്റർ ചെയ്യണം.'), ('A', 'A', 'ഞാൻ ഒരു ചെറിയ യൂണിറ്റ് മാത്രം, അത് മതിയാകും?'), ('V', 'wide', 'വരുമാനം 1.5 കോടി വരെ ആയാൽ രജിസ്ട്രേഷൻ മതിയാകും, പക്ഷേ പ്രീമിസ് അടിസ്ഥാനത്തിൽ ലൈസൻസ്.'), ('V', 'V', 'അവശ്യമായ 14‑digit നമ്പർ ലേബലിൽ പ്രദർശിപ്പിക്കുക, ഇല്ലെങ്കിൽ ശിക്ഷ.'), ('A', 'wide', 'ഇപ്പോൾ FoSCoS-ൽ അപേക്ഷിക്കാം.')],
 'ഓരോ യൂണിറ്റ്, ഒരു ലൈസൻസ്.\nലേബൽ ഇല്ലാതെ ശിക്ഷ.', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='FSSAI ലൈസൻസ്, GST, Kerala - ക്ലൗഡ് കിച്ചന്\u200d എന്തു വേണ്ടത്?',
 cap_en='FSSAI licence, GST, Kerala – What does a cloud kitchen need?',
 cap_mg='FSSAI licence, GST, Kerala – Cloud kitcheninu enthu venam?')

duo('fsd004', 'cafe_owner', 'A', 'cafe', 'FSSAI രജിസ്ട്രേഷൻ vs ലൈസൻസ് വ്യത്യാസം?', [('A', 'wide', 'റോഷാ, കഫേയുടെ FSSAI രജിസ്ട്രേഷൻ, ലൈസൻസ് തമ്മിൽ എന്താണ് വ്യത്യാസം?'), ('V', 'V', 'ആൽവിനേ, റജിസ്ട്രേഷൻ അടിസ്ഥാനമില്ലാത്ത ബിസിനസ്സുകൾക്കും, ലൈസൻസ് വലിയ വോളിയം അല്ലെങ്കിൽ നിർദ്ദിഷ്ട വിഭാഗം.'), ('A', 'A', 'ഞാൻ 1 കോടി വരുമാനമുള്ള കഫേ, ഏത് വേണ്ട?'), ('V', 'wide', '1.5 കോടി വരെ ആയാൽ രജിസ്ട്രേഷൻ മാത്രം, അതിന് 14‑digit നമ്പർ.'), ('V', 'V', 'വരുമാനം കൂടുതലെങ്കിൽ അല്ലെങ്കിൽ നിർദ്ദിഷ്ട ഉൽപ്പന്നം ഉണ്ടെങ്കിൽ ലൈസൻസ് വേണം.'), ('A', 'wide', 'അപ്പോൾ രജിസ്ട്രേഷൻ ഫോമിലേക്ക് പോകാം.')],
 'റജിസ്ട്രേഷൻ ചെറിയവർക്കും.\nലൈസൻസ് വലിയവർക്കും.', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='FSSAI, licence, GST, Kerala - കഫേയ്ക്ക് ഏത് ആവശ്യമാണ്?',
 cap_en='FSSAI, licence, GST, Kerala – Which is needed for a cafe?',
 cap_mg='FSSAI, licence, GST, Kerala – Cafeinu eth venam?')

duo('fst006', 'home_baker', 'B', 'home', '3 കാര്യം: ഹോം ബേക്കർക്ക് FSSAI വേണോ?', [('A', 'wide', 'അരുണേ, എന്റെ വീട്ടിലെ കേക്ക് ബിസിനസ് ആരംഭിക്കാൻ മൂന്ന് കാര്യങ്ങൾ അറിയണം.'), ('V', 'V', 'സ്നേഹേ, 1. 1.5 കോടി വരെ വരുമാനത്തിന് രജിസ്ട്രേഷൻ മാത്രം മതിയാകും.'), ('A', 'A', '2. 14‑digit നമ്പർ ലേബലിൽ ചേർക്കുക.'), ('V', 'wide', '3. ലൈസൻസ് ആവശ്യമെങ്കിൽ, ഓരോ പ്രീമിസിനും ഒരു ലൈസൻസ്.'), ('V', 'V', 'പിഴ ഒഴിവാക്കാൻ ലേബൽ ശരിയായി പ്രദർശിപ്പിക്കുക.'), ('A', 'wide', 'ഇപ്പോൾ രജിസ്ട്രേഷൻ ഫോം നിറയ്ക്കാം.')],
 'റജിസ്ട്രേഷൻ, ലേബൽ, ലൈസൻസ്.\nപിഴ ഇല്ലാതെ തുടങ്ങാം.', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='FSSAI, licence, GST, Kerala - ഹോം ബേക്കർക്ക് മൂന്നു പ്രധാന കാര്യങ്ങൾ?',
 cap_en='FSSAI, licence, GST, Kerala – Three key points for home bakers?',
 cap_mg='FSSAI, licence, GST, Kerala – Home bakerinu moonu mukhya points?')
