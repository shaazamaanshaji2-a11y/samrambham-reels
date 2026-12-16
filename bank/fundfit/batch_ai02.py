# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd002', 'profitable_shop', 'B', 'shop', 'ലോൺ എടുക്കണോ ഇൻവെസ്റ്ററെ എടുക്കണോ?', [('A', 'wide', 'സുരേഷേ, ലോൺ എടുക്കണോ ഇൻവെസ്റ്ററെ എടുക്കണോ?'), ('V', 'V', 'ബിനൂ, ലാഭമുള്ള ബിസിനസിന് ലോൺ ആണ് നല്ലത്.'), ('A', 'A', 'അതെന്താ അങ്ങനെ?'), ('V', 'wide', 'ഇൻവെസ്റ്റർക്ക് ഭാവി ലാഭത്തിന്റെ പങ്കും കൊടുക്കണം.'), ('V', 'V', 'ലോൺ എന്നാൽ പലിശ തീർന്നാൽ ബാധ്യതയും തീർന്നു.'), ('A', 'wide', 'ഇത് എന്റെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കാം.')],
 'ലാഭമുള്ള ബിസിനസിൽ ലോൺ ലാഭകരം\nപങ്കാളിത്തം പിന്നീട് തലവേദനയാകാം', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='ലോൺ എടുക്കണോ അതോ ഇൻവെസ്റ്ററെ കണ്ടെത്തണോ എന്ന് ആശയക്കുഴപ്പമുണ്ടോ? ബിസിനസ് ലോൺ എപ്പോൾ തിരഞ്ഞെടുക്കണം എന്ന് നോക്കൂ.',
 cap_en='Confused between taking a business loan or bringing in an investor? Know how to choose the right funding option.',
 cap_mg='Loan edukkano investor edukkano ennu aashayakkuzhappam undo? Business loan eppol therenjeduppakannam ennu nokku. Ayalkarante shop thudangunna kuttukaranu ithu ayachu kodukku.')
