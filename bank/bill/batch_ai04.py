# bill: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld016', 'shop_owner', 'B', 'shop', 'ബില്ലിൽ ടാക്സ് എടുക്കേണ്ടേ? അതെങ്ങനെ?', [('A', 'wide', 'സുരേഷേ, ഓൺലൈൻ ബില്ലിൽ ടാക്സ് കണക്കാക്കാൻ എങ്ങനെ?'), ('V', 'V', 'ബിനൂ, സിസ്റ്റം മാറ്റിയാൽ മാത്രമേ സാധിക്കൂ?'), ('A', 'A', 'ജിഎസ്റ്റി ഇൻവോയ്സ് ഓട്ടോമാറ്റിക്കായി ഫോർമാറ്റ് ചെയ്യും.'), ('V', 'wide', 'മോർച്ചുക്കൾ മനസ്സിലാക്കണം, പിന്നെ മാറ്റം വരുത്താം.')],
 'ടാക്സ് ക്രമം, ബില്ലിൽ ക്രമം.\nവ്യവസായത്തിന് ആശ്വാസം.', topics.CTAS['bill'][0], theme='faq',
 cap_ml='വിലപ്പുറത്ത് ജിഎസ്റ്റി ഇൻവോയ്സ് എങ്ങനെ ക്രമീകരിക്കണമെന്ന് ഇവിടെ. ഓട്ടോമാറ്റിക് ഫോർമാറ്റിംഗ് വേണോ എന്ന് ചോദിക്കൂ. നിങ്ങളുടെ ബിസിനസിൽ ടാക്സ് ആയിട്ട് എന്തൊക്കെ ഉണ്ട്?',
 cap_en='Setting up GST invoices online. Ask about automatic formatting. What tax do you have in your business?',
 cap_mg='Online GST invoice ettinga karikkal. Automatic formatting vennayo? Ningen businessil tax entha?')

duo('bld018', 'wholesale', 'A', 'office', 'ബിൽ അയച്ചാൽ, അത് വാങ്ങിയോ എന്ന്?', [('A', 'wide', 'രാഹുലേ, വൗച്ചർ അയച്ചതിനു ശേഷം അത് വാങ്ങിയോ എന്ന് എങ്ങനെ അറിയാം?'), ('V', 'V', 'നേഹേ, ഫോൺ ചെയ്ത് ചോദിക്കേണ്ടേ?'), ('A', 'A', 'ഇൻവോയ്സ് സിസ്റ്റത്തിൽ സ്റ്റാറ്റസ് ട്രാക്കർ ഉണ്ടാകും.'), ('V', 'wide', 'പേയ് ചെയ്തോ, നോട്ടീസ് അയച്ചോ എന്ന് കാണാം.')],
 'ബിൽ അയച്ചു, പിന്നെ എന്താണ്?\nസ്റ്റാറ്റസ് ഓട്ടോമാറ്റിക്.', topics.CTAS['bill'][0], theme='new',
 cap_ml='ഇൻവോയ്സ് സ്റ്റാറ്റസ് ട്രാക്കിംഗ് എങ്ങനെ ചെയ്യാം. ക്ലയന്റുകൾക്ക് നോട്ടീസ് അയക്കുമ്പോൾ ഓട്ടോമാറ്റിക് റീമാൻഡർ. നിങ്ങളുടെ ഇൻവോയ്സുകൾക്ക് സ്റ്റാറ്റസ് ഉണ്ടോ?',
 cap_en='How to track invoice status. Automatic reminder when sending notice. Do your invoices have status?',
 cap_mg='Invoice status tracking engane. Notice ayankumpole automatic reminder. Ningen invoicesile status undo?')

duo('bld020', 'nri_business', 'B', 'gulfoffice', 'ദൂരെയുള്ള ക്ലയന്റുകൾക്ക് ബിൽ അയക്കണം.', [('A', 'wide', 'ആസിഫേ, ദൂരെയുള്ള ക്ലയന്റുകൾക്ക് എങ്ങനെ ബിൽ അയക്കാം?'), ('V', 'V', 'ഷഹാനേ, പോസ്റ്റിലോ, ഫാക്സിലോ അയയ്ക്കണം?'), ('A', 'A', 'ഓൺലൈൻ ഇൻവോയ്സ് ഇമെയിലിലോ വാട്സാപ്പിലോ അയക്കാം.'), ('V', 'wide', 'പേയ്മെന്റ് ലിങ്ക് ഒപ്പം അയച്ചാൽ എളുപ്പം.')],
 'ദൂരം അകലെ, ബിൽ അടുത്ത്.\nപേയ്മെന്റ് എളുപ്പം.', topics.CTAS['bill'][0], theme='faq',
 cap_ml='ദൂരെയുള്ള ക്ലയന്റുകൾക്ക് ബിൽ അയക്കുന്നതെങ്ങനെ. ഓൺലൈൻ ഇൻവോയ്സ് ഇമെയിലിലോ വാട്സാപ്പിലോ. നിങ്ങളുടെ ക്ലയന്റുകൾ ദൂരെ ഉണ്ടോ? ഈ വിഡിയോ അവർക്ക് അയയ്ക്കൂ.',
 cap_en='How to send bills to distant clients. Online invoice via email or WhatsApp. Do you have distant clients? Send this video to them.',
 cap_mg='Durerylle clientsile bill ayakkanthengane. Online invoice email-ilo whatsapp-ilo. Ningen clients durre undo? I video avark ayanku.')

duo('bld021', 'shop_owner', 'B', 'teashop', 'ബില്ലിൽ യൂണിക്ക് ഐഡി വേണോ? അതെ.', [('A', 'wide', 'വിഷ്ണൂ, ബില്ലിൽ യൂണിക്ക് ഐഡി വേണോ?'), ('V', 'V', 'അനൂ, ഇല്ല, എല്ലാ ബില്ലും ഒരേ രീതിയിൽ കിടക്കുന്നു.'), ('A', 'A', 'ഓരോ ബില്ലിനും യൂണിക്ക് ഐഡി ആവശ്യമാണ്.'), ('V', 'wide', 'ഡ്യൂപ്ലിക്കേറ്റ് ബില്ലുകൾ തടയാൻ സഹായിക്കും.')],
 'ഓരോ ബില്ലിനും അതിന്റെ പേര്.\nസംഭവം ക്രമം.', topics.CTAS['bill'][0], theme='new',
 cap_ml='ബില്ലിൽ യൂണിക്ക് ഐഡി എന്തിനാണ്? ഡ്യൂപ്ലിക്കേറ്റ് ബില്ലുകൾ തടയാൻ സഹായിക്കും. നിങ്ങളുടെ ബില്ലുകൾക്ക് യൂണിക്ക് ഐഡി ഉണ്ടോ?',
 cap_en='Why unique ID on bills? Helps prevent duplicate bills. Do your bills have unique ID?',
 cap_mg='Billil unique ID enthanam? Duplicate bills thadyaan sahayaakkanm. Ningen billsile unique ID undo?')
