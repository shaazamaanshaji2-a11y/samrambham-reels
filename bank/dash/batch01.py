# Digital Kada seed batch 01 (13 Dec 2026), topic dash. Facts only from topics.FACTS_DASH. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo('db001', 'owner_abroad', 'A', 'gulfoffice', 'ഗൾഫിൽ ഇരുന്ന്\nനാട്ടിലെ കട കാണാം', [
 ('A','wide','ആസിഫേ, നാട്ടിലെ കടയുടെ സെയിൽസ് അറിയാൻ ദിവസവും വിളിക്കണം.'),
 ('V','V','ഷഹാനേ, ഒരു ഡാഷ്ബോർഡ് ആയാൽ ഫോണിൽ തന്നെ കാണാം.'),
 ('A','A','എന്തൊക്കെ കാണും?'),
 ('V','wide','ഇന്നത്തെ സെയിൽസ്, സ്റ്റോക്ക്, എൻക്വയറി. വിളിക്കാതെ തന്നെ.')],
 'വിളിച്ച് ചോദിക്കേണ്ട.\nനോക്കിയാൽ മതി.', topics.CTA_DASHBOARD, theme="faq")
duo('db002', 'multi_branch', 'B', 'office', 'എല്ലാ ബ്രാഞ്ചിന്റെയും\nകണക്ക് ഒരു സ്ക്രീനിൽ', [
 ('A','wide','രാഹുലേ, മൂന്ന് ബ്രാഞ്ചിന്റെ കണക്ക് മൂന്ന് ഫയലിലാണ്.'),
 ('V','V','നേഹേ, ദിവസവും നോക്കേണ്ട അഞ്ച് നമ്പർ ആദ്യം തീരുമാനിക്കൂ.'),
 ('A','A','പിന്നെ?'),
 ('V','wide','ആ നമ്പറുകൾ തനിയെ ഒരു സ്ക്രീനിൽ വരും. ഏത് ബ്രാഞ്ച് പിന്നിൽ എന്ന് ഉടനെ അറിയാം.')],
 'അഞ്ച് നമ്പർ.\nഒരു സ്ക്രീൻ.', topics.CTA_DASHBOARD, theme="faq")
