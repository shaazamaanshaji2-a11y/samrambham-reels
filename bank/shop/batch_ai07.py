# shop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd035', 'boutique', 'A', 'shop', 'Online shop thudangaan enthokke venam?', [('A', 'wide', 'സുരേഷേ, ഫോട്ടോയും വിലയും മാത്രം പോര.'), ('V', 'V', 'ബിനൂ, പിന്നെ എന്തൊക്കെ വേണം?'), ('A', 'A', 'പേയ്മെന്റും ഡെലിവറിയും വേണം.'), ('V', 'wide', 'വിശദമായി ചോദിച്ചു മനസ്സിലാക്കൂ.')],
 'കൃത്യമായ പ്ലാനിംഗ് വേണം\nതുടങ്ങും മുൻപ്', topics.CTAS['shop'][0], theme='faq',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങാൻ എന്തൊക്കെ വേണം എന്ന് നോക്കാം. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What do you need to start an online shop? Send this video to your friend who needs it.',
 cap_mg='Online shop thudangaan enthokke venam ennu nokkaam. Ee video ningalude koottukaarikku ayachu kodukkoo.')

duo('spd037', 'spices_export', 'A', 'office', 'Payment gateway enthaanu?', [('A', 'wide', 'രാഹുലേ, പണം വാങ്ങാൻ എന്ത് വേണം?'), ('V', 'V', 'നേഹേ, ഗേറ്റ്\u200cവേ എന്തിന്?'), ('A', 'A', 'ഫീസും കെ വൈ സിയും ഉണ്ട്.'), ('V', 'wide', 'വിശദാംശങ്ങൾ ചോദിച്ചറിയുക.')],
 'സുരക്ഷിതമായി പണം വാങ്ങാൻ\nഗേറ്റ്\u200cവേ വേണം', topics.CTAS['shop'][0], theme='faq',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എന്താണെന്ന് അറിയാമോ? ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What is a payment gateway? Send this video to your friend who needs it.',
 cap_mg='Payment gateway enthaanu ennu ariyo? Ee video ningalude koottukaarikku ayachu kodukkoo.')

duo('spt039', 'handmade_seller', 'A', 'home', '3 karyam: online shop thudangum munpu', [('A', 'wide', 'അരുണേ, ആദ്യം ഫോട്ടോകൾ റെഡിയാക്കണം.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ എന്താണ് വേണ്ടത്?'), ('A', 'A', 'ഡെലിവറി പ്ലാൻ വേണം.'), ('V', 'wide', 'റിട്ടേൺ പോളിസി നോക്കൂ.')],
 'തുടங்கும் മുൻപ്\nഇവ ഉറപ്പാക്കൂ', topics.CTAS['shop'][0], theme='tip',
 cap_ml='ഓൺലൈൻ ഷോപ്പ് തുടങ്ങും മുൻപ് ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ. ഈ വീഡിയോ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three things to focus on before starting an online shop. Send this video to your friend who needs it.',
 cap_mg='Online shop thudangum munpu shraddikenda 3 karyam. Ee video ningalude koottukaarikku ayachu kodukkoo.')

