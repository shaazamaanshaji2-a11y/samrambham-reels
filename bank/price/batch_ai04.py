# price: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd006', 'home_seller_price', 'A', 'home', 'മാർജിനും മാർക്കപ്പും തമ്മിൽ എന്താണ്\nവ്യത്യാസം?', [('A', 'wide', 'അരുണേ, എന്റെ ഓൺലൈൻ കടയിൽ മാർജിനും മാർക്കപ്പും എങ്ങനെ കണക്കാക്കാം?'), ('V', 'V', 'സ്നേഹേ, മാർജിൻ = ലാഭം ÷ വിറ്റു കിട്ടുന്ന തുക, മാർക്കപ്പ് = ലാഭം ÷ ചെലവ്.'), ('A', 'A', 'അപ്പോൾ 50% മാർക്കപ്പ് എത്ര മാർജിനാണ്?'), ('V', 'wide', '50% മാർക്കപ്പ് ≈ 33% മാർജിൻ, അതായത് ചെലവിന്റെ പകുതിയാണ് ലാഭം.'), ('V', 'V', 'മാർജിൻ കണക്കാക്കുമ്പോൾ GST, ഷിപ്പിംഗ്, റിട്ടേൺ ചെലവുകളും ഉൾപ്പെടുത്തണം.'), ('A', 'wide', 'ഇനി ഞാൻ മാർജിൻ അടിസ്ഥാനമാക്കി വില നിശ്ചയിക്കും.')],
 'മാർജിൻ = ലാഭം ÷ വിറ്റു കിട്ടുന്ന\nതുക\nമാർക്കപ്പ് = ലാഭം ÷ ചെലവ്', topics.CTAS['price'][0], theme='crm',
 cap_ml='ലൈസന്\u200dസ്, GST, ട്രേഡ്\u200cമാര്\u200dക്ക് തുടങ്ങിയവയുടെ പ്രാധാന്യം അറിയൂ. മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം മനസ്സിലാക്കി ബിസിനസ് ശക്തമാക്കൂ. ഇതു നിങ്ങളെ സഹായിച്ചോ?',
 cap_en='Learn the importance of licences, GST and trademarks. Understand the difference between margin and markup to strengthen your business. Did this help you?',
 cap_mg='Licence, GST, trademark okke ariyuka. Marginum markupum ethra difference ennariyan business strong aakkan. Ithu ningalk help cheytho?')

duo('prd007', 'discount_trap', 'B', 'shop', 'ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ ലാഭം എത്ര\nപോകും?', [('A', 'wide', 'സുരേഷേ, എന്റെ കടയിൽ 20% ഡിസ്കൗണ്ട് കൊടുത്താൽ ലാഭം എത്ര കുറയും?'), ('V', 'V', 'ബിനൂ, ഡിസ്കൗണ്ട് കൊടുക്കുമ്പോൾ ലാഭം = (മൊത്തം ചെലവ് + മാർജിൻ) - (ഡിസ്കൗണ്ട് തുക).'), ('A', 'A', 'അത് എങ്ങനെ കണക്കാക്കാം?'), ('V', 'wide', 'ആദ്യം സ്റ്റോക്ക്, GST, ഷിപ്പിംഗ് എന്നിവയുടെ ചെലവ് കൂട്ടി, അതിന് മാർജിൻ ചേർക്കുക.'), ('V', 'V', 'പിന്നെ ആ മൊത്തം തുകയുടെ 20% കുറച്ചാൽ ലാഭം കാണാം.'), ('A', 'wide', 'ഇനി ഞാൻ ഡിസ്കൗണ്ട് നിബന്ധനകൾ കർശനമാക്കും.')],
 'കട തുറക്കാൻ പോകുന്ന സുഹൃത്തെ\nഅയക്കൂ\nഡിസ്കൗണ്ട് ട്രാപ് അവന്\u200d വേണ്ടത്', topics.CTAS['price'][1], theme='new',
 cap_ml='ലൈസന്\u200dസ്, GST, ട്രേഡ്\u200cമാര്\u200dക്ക് പോലുള്ള ആവശ്യങ്ങൾ അറിയുക. ഡിസ്കൗണ്ട് നൽകിയാൽ ലാഭം എത്ര പോകുന്നു എന്ന് കണക്കാക്കുക. നിങ്ങളുടെ സുഹൃത്തിന്റെ കടയ്ക്ക് ഇത് അയക്കൂ',
 cap_en="Know the requirements like licences, GST and trademarks. Calculate how much profit drops when you give a discount. Send this to your friend's shop.",
 cap_mg='Licence, GST, trademark okke ariyuka. Discount koduthal profit evide varum calculate cheyyuka. Friendinde shop il send cheyyuka.')

