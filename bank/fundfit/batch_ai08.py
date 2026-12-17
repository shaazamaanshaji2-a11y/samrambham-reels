# fundfit: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd017', 'stock_credit', 'B', 'shop', 'കടമായി സ്റ്റോക്ക് എടുക്കുന്നതിന്റെ\nഒളിഞ്ഞ ചെലവ്?', [('A', 'wide', 'സുരേഷേ, ഷോപ്പിൽ സ്റ്റോക്ക് ക്രെഡിറ്റ്: കടമായി സ്റ്റോക്ക് എടുക്കുന്നതിന്റെ ഒളിഞ്ഞ ചെലവ്?'), ('V', 'V', 'ബിനൂ, വിതരണക്കാരുടെ ക്രെഡിറ്റ് വിലകൾ പണം കിഴിവ് നഷ്ടമാക്കുന്നു.'), ('A', 'A', 'പണവലവ് കുറയ്ക്കാൻ എന്തു ചെയ്യണം?'), ('V', 'wide', 'വർക്കിംഗ്‑ക്യാപിറ്റൽ ലോൺ പലിശ, പങ്കാളിത്ത ലാഭത്തേക്കാൾ കുറവാണ്.'), ('V', 'V', 'പലിശ കണക്കാക്കി, ലാഭം കൈവശം വെയ്ക്കൂ.'), ('A', 'wide', 'ഇപ്പോൾ ബാങ്ക് ലോൺ അപേക്ഷിച്ച് സ്റ്റോക്ക് വാങ്ങാം.')],
 'പലിശക്കാൾ ലാഭം\nവെച്ചാൽ മതി', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='ലോൺ, licence, GST, Kerala എന്നിവയുടെ ചെലവുകൾ ഇവിടെ. സ്റ്റോക്ക് ക്രെഡിറ്റ് മറക്കരുത്. ഈ വിവരങ്ങൾ ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന് അയക്കൂ?',
 cap_en="Loan, licence, GST, Kerala costs explained. Don't miss hidden stock credit costs. Send this to a friend starting a shop?",
 cap_mg='Loan, licence, GST, Kerala cost explain cheyyu. Stock credit hidden cost marakkaruthu. Friend shop start cheyyunna avane send cheyyu?')

duo('ffd018', 'profitable_shop', 'B', 'home', 'പണം വേണ്ടത് ലോൺ ആണോ ഇൻവെസ്റ്റർ ആണോ?', [('A', 'wide', 'അരുണേ, വീട് ബിസിനസ്സിൽ പണം: ലോൺ ആണോ ഇൻവെസ്റ്റർ ആണോ?'), ('V', 'V', 'സ്നേഹേ, ഇക്വിറ്റി = ലാഭത്തിന്റെ ഭാഗം, ലോൺ = പലിശയ്ക്ക് ശേഷം തീരും.'), ('A', 'A', 'എന്റെ ഷോപ്പിന് ഏത് നല്ലത്?'), ('V', 'wide', 'സ്ഥിരമായ ലാഭം ഉള്ള ഷോപ്പുകൾക്ക് ലോൺ ചെലവ് കുറവാണ്.'), ('V', 'V', 'പങ്കാളിത്തം നൽകുമ്പോൾ ഭാവി ലാഭം പങ്കിടേണ്ടി വരും.'), ('A', 'wide', 'ഇപ്പോൾ ഒരു ലോൺ അപേക്ഷിച്ചു തുടങ്ങാം.')],
 'ലോൺ തിരഞ്ഞെടുക്കൂ\nലാഭം സംരക്ഷിക്കൂ', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='ലോൺ, licence, GST, Kerala എന്നിവയുടെ തിരഞ്ഞെടുപ്പ് ഇവിടെ. നിങ്ങളുടെ ബിസിനസ് മോഡൽ അനുസരിച്ച് തീരുമാനിക്കുക. ഏത് ഓപ്ഷൻ നിങ്ങളുടെ jaoks അനുയോജ്യമാണെന്ന് നിങ്ങൾ കരുതുന്നു?',
 cap_en='Loan, licence, GST, Kerala options compared. Choose based on your business model. Which option suits you best?',
 cap_mg='Loan, licence, GST, Kerala options compare cheyyu. Ningalude business model prakaram choose cheyyu. Evide option ningalku best aanennu thonnunnu?')

duo('fft019', 'direct_import', 'B', 'gulfoffice', '3 കാര്യം: സ്റ്റോക്ക് ക്രെഡിറ്റ് വേഴ്സ്\nലോൺ', [('A', 'wide', 'ആസിഫേ, ഇംപോർട്ട് ബിസിനസ്സിൽ സ്റ്റോക്ക് വാങ്ങൽ'), ('V', 'V', 'ഷഹാനേ, IEC (ഇംപോർട്ട് എക്സ്പോർട്ട് കോഡ്) ഇല്ലാതെ സാധ്യമല്ല.'), ('A', 'A', 'കസ്റ്റംസ് ഡ്യൂട്ടി എങ്ങനെ കണക്കാക്കാം?'), ('V', 'wide', 'കസ്റ്റംസ് + GST ചേർന്ന് മൊത്തം ചെലവ് ഉയരും.'), ('V', 'V', 'പ്രോജക്റ്റ് റിപ്പോർട്ട് തയ്യാറാക്കി ബാങ്കിനോട് കാണിക്കുക.'), ('A', 'wide', 'ഇപ്പോൾ IEC അപ്ലൈ ചെയ്തു തുടങ്ങാം.')],
 'പ്ലാൻ ചെയ്യൂ\nപേപ്പർവർക്കിൽ ഉറപ്പു', topics.CTAS['fundfit'][0], theme='tip',
 cap_ml='ഇംപോർട്ട്, IEC, GST, Kerala ആവശ്യകതകൾ മനസിലാക്കി. പ്രോജക്റ്റ് റിപ്പോർട്ട് തയ്യാറാക്കുക. നിങ്ങളുടെ ബിസിനസ്സ് ഇതിനായി തയ്യാറാണോ?',
 cap_en='Import, IEC, GST, Kerala requirements explained. Prepare a project report. Is your business ready for this?',
 cap_mg='Import, IEC, GST, Kerala requirements manasilakki. Project report ready cheyyu. Ningalude business ithinu ready aano?')

