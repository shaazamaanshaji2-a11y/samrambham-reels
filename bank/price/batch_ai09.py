# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('prd018', 'home_seller_price', 'A', 'shop', 'നിങ്ങളുടെ വില ഇപ്പോൾ നഷ്ടത്തിലാണോ\nഎന്ന് അറിയാം', [('A', 'wide', 'സുരേഷേ, വീട്ടിൽ ഉൽപ്പന്നങ്ങൾ ഉണ്ടാക്കി വിൽക്കുമ്പോൾ വില എങ്ങനെ നിശ്ചയിക്കും?'), ('V', 'V', 'ബിനൂ, മറ്റുള്ളവരെ നോക്കി വിലയിട്ടാൽ ചിലപ്പോൾ നഷ്ടം വരാം.'), ('A', 'A', 'മെറ്റീരിയൽ ചെലവ് മാത്രം കൂട്ടിയാൽ പോരെ?'), ('V', 'wide', 'പോരാ. സ്വന്തം സമയവും വാടകയും വൈദ്യുതിയും കൂട്ടിയിരിക്കണം.'), ('V', 'V', 'പാക്കിംഗ് ചെലവും ഡെലിവറി തുകയും മറക്കരുത്.'), ('A', 'wide', 'ഇതൊക്കെ കൂട്ടിയാൽ മാത്രമേ കൃത്യമായ കണക്ക് കിട്ടൂ അല്ലേ?')],
 'എല്ലാ ചെലവുകളും കൂട്ടൂ\nകൃത്യമായ വില നിശ്ചയിക്കൂ', topics.CTAS['price'][0], theme='faq',
 cap_ml='ബിസിനസ്സിൽ ഉൽപ്പന്നങ്ങൾക്ക് വിലയിടുമ്പോൾ എല്ലാ ചെലവുകളും കണക്കാക്കണം. വാടകയും കഷ്ടപ്പാടും മറക്കരുത്. ഈ അറിവ് ബിസിനസ് ചെയ്യുന്ന ആർക്കെങ്കിലും അയച്ചു കൊടുക്കൂ.',
 cap_en='When pricing your products, count every cost including time and bills. Send this useful tip to a business friend who needs it.',
 cap_mg='Business-ൽ products-ന് price ഇടുംപോൾ എല്ലാ cost-ഉം കണക്കാക്കണം. Rent-ഉം time-ഉം മറക്കരുത്. ഈ video ഒരു business friend-നു send ചെയ്തു കൊടുക്കൂ.')
