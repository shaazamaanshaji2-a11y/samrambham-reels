# nri: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('nrd004', 'gulf_returnee', 'A', 'teashop', 'പ്രവാസി തിരിച്ചെത്തിയാൽ ബിസിനസ് ലോൺ\nകിട്ടുമോ?', [('A', 'wide', 'വിഷ്ണൂ, നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ പ്രവാസികൾക്ക് ബാങ്ക് വഴി സ്കീം ഉണ്ടോ?'), ('V', 'V', 'അനൂ, രണ്ടു വർഷമെങ്കിലും വിദേശത്ത് ജോലി ചെയ്ത് മടങ്ങിയവർക്ക് നോർക്ക എൻഡിപിആർഇഎം സ്കീം ഉണ്ട്.'), ('A', 'A', 'അതിൽ സബ്സിഡി എന്തെങ്കിലും കിട്ടുമോ?'), ('V', 'wide', 'ബാങ്ക് വായ്പ അനുവദിച്ചാൽ ക്യാപിറ്റൽ സബ്സിഡിയും പലിശ ഇളവും ലഭിക്കാം.'), ('V', 'V', 'കൃത്യമായി തിരിച്ചടയ്ക്കുന്നവർക്കാണ് ആദ്യ നാല് വർഷം പലിശ സബ്സിഡി ലഭിക്കുക.'), ('A', 'wide', 'ഇത് അറിയാതെ നിൽക്കുന്ന പ്രവാസി സുഹൃത്തിന് അയച്ചു കൊടുക്കാം.')],
 'നാട്ടിൽ മടങ്ങിയെത്തുന്ന പ്രവാസി\nസുഹൃത്തിന് ഇത് അയക്കൂ', topics.CTAS['nri'][1], theme='faq',
 cap_ml='ഗൾഫിൽ നിന്ന് തിരിച്ചെത്തി നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്കായി നോർക്ക എൻഡിപിആർഇഎം വഴി ബാങ്ക് ലോൺ പദ്ധതികളുണ്ട്. ബാങ്കുകളാണ് വായ്പ അനുവദിക്കുന്നത്. നാട്ടിൽ തിരിച്ചെത്തിയ പ്രവാസി സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='NORKA NDPREM scheme provides bank loan facilities with capital and interest subsidies for Keralites returning for good after abroad service. Bank decides loan approval. Send this to a Gulf returnee friend.',
 cap_mg='Nattil thirichethiya pravasikalkku business thudangan NORKA NDPREM vazhi bank loan labhyamaan. Bank aanu loan mekhala theerumanikkunnath. Ee video Gulf returnee aaya suhruthinu ayachu kodukkoo.')
