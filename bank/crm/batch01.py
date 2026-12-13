# Digital Kada seed batch 01 (13 Dec 2026), topic crm. Facts only from topics.FACTS_CRM. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo('cr001', 'real_estate', 'A', 'office', 'എൻക്വയറി വന്നിട്ട്\nഫോളോ അപ്പ് മറന്നോ?', [
 ('A','wide','രാഹുലേ, കഴിഞ്ഞ മാസം വന്ന എൻക്വയറി ഒന്നും തിരിച്ചു വിളിച്ചില്ല.'),
 ('V','V','നേഹേ, എല്ലാ എൻക്വയറിയും ഒരു ലിസ്റ്റിൽ വേണം. ആരെ എന്ന് വിളിക്കണം എന്ന തീയതിയും.'),
 ('A','A','സ്റ്റാഫ് മാറിയാലോ?'),
 ('V','wide','ലിസ്റ്റ് ബിസിനസിന്റെതാണ്. ആര് പോയാലും കസ്റ്റമർ ഹിസ്റ്ററി പോകില്ല.')],
 'മറന്ന ഫോളോ അപ്പ്\nനഷ്ടപ്പെട്ട കസ്റ്റമർ.', topics.CTA_CRM, theme="faq")
duo('cr002', 'sales_team', 'B', 'gulfoffice', 'എല്ലാ ലീഡും\nഒരിടത്ത്', [
 ('A','wide','ആസിഫേ, സെയിൽസ് ടീമിലെ ഓരോരുത്തരും സ്വന്തം ഫോണിലാണ് ലീഡ് വെക്കുന്നത്.'),
 ('V','V','ഷഹാനേ, അപ്പോൾ ആര് ആരെ വിളിച്ചു എന്ന് നിനക്ക് അറിയില്ല.'),
 ('A','A','പരിഹാരം?'),
 ('V','wide','ഒരു സിആർഎം. പുതിയത്, വിളിച്ചത്, കിട്ടിയത്, പോയത്. എല്ലാം ഒറ്റ സ്ക്രീനിൽ.')],
 'ഫോണിലെ ലീഡ് ടീമിന്റേതല്ല.\nബിസിനസിന്റേതാകണം.', topics.CTA_CRM, theme="faq")
