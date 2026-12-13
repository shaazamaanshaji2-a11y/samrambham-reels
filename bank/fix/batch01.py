# Digital Kada seed batch 01 (13 Dec 2026), topic fix. Facts only from topics.FACTS_FIX. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo('fx001', 'slow_website', 'A', 'shop', 'നിന്റെ വെബ്സൈറ്റ്\nസ്ലോ ആണോ?', [
 ('A','wide','സുരേഷേ, വെബ്സൈറ്റ് തുറക്കാൻ കുറെ സമയം എടുക്കുന്നു. പ്രശ്നമാണോ?'),
 ('V','V','ബിനൂ, മൊബൈൽ ഡാറ്റയിൽ സ്ലോ ആണെങ്കിൽ ആളുകൾ കാത്തുനിൽക്കില്ല.'),
 ('A','A','എങ്ങനെ ചെക്ക് ചെയ്യും?'),
 ('V','wide','ഗൂഗിളിന്റെ പേജ് സ്പീഡ് ഇൻസൈറ്റ്സിൽ ലിങ്ക് ഇട്ട് നോക്ക്. ഒരു മിനിറ്റ് മതി.')],
 'സ്ലോ സൈറ്റ്.\nപോയ കസ്റ്റമർ.', topics.CTA_FIX, theme="faq")
duo('fx002', 'old_website', 'B', 'office', 'പഴയ ഡെവലപ്പർ പോയി.\nലോഗിൻ കയ്യിലുണ്ടോ?', [
 ('A','wide','രാഹുലേ, വെബ്സൈറ്റ് ചെയ്ത ആളെ ഇപ്പോൾ കിട്ടുന്നില്ല. എന്ത് ചെയ്യും?'),
 ('V','V','നേഹേ, ആദ്യം നോക്കൂ. ഡൊമെയ്നും ലോഗിനും നിന്റെ കയ്യിലുണ്ടോ?'),
 ('A','A','ഇല്ലെങ്കിൽ?'),
 ('V','wide','അതാണ് ആദ്യം തിരിച്ചെടുക്കേണ്ടത്. ബാക്കി എല്ലാം പിന്നെ ശരിയാക്കാം.')],
 'നിന്റെ സൈറ്റിന്റെ താക്കോൽ\nനിന്റെ കയ്യിൽ.', topics.CTA_FIX, theme="faq")
