# Digital Kada seed batch 01 (13 Dec 2026), topic soft. Facts only from topics.FACTS_SOFT. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo('sw001', 'trader', 'A', 'shop', 'എക്സലിൽ നിന്ന്\nസോഫ്റ്റ്\u200cവെയറിലേക്ക് എപ്പോൾ?', [
 ('A','wide','സുരേഷേ, സ്റ്റോക്കും ബില്ലും എല്ലാം എക്സലിലാണ്. ഇത് മതിയോ?'),
 ('V','V','ബിനൂ, ഒരാൾ മാത്രം നോക്കുമ്പോൾ മതി. പല ആളുകൾ ഒരേ ഫയൽ മാറ്റുമ്പോൾ തെറ്റ് വരും.'),
 ('A','A','അപ്പോൾ എന്ത് ചെയ്യും?'),
 ('V','wide','ആദ്യം ഇപ്പോഴത്തെ ജോലി സ്റ്റെപ്പ് ആയി എഴുതൂ. അതിനനുസരിച്ച് സോഫ്റ്റ്\u200cവെയർ ചെയ്യാം.')],
 'പ്രോസസ് ആദ്യം.\nസോഫ്റ്റ്\u200cവെയർ പിന്നെ.', topics.CTA_SOFTWARE, theme="faq")
duo('sw002', 'agency', 'B', 'office', 'റെഡിമെയ്ഡ് വേണോ\nസ്വന്തം സോഫ്റ്റ്\u200cവെയർ വേണോ?', [
 ('A','wide','രാഹുലേ, റെഡിമെയ്ഡ് സോഫ്റ്റ്\u200cവെയർ ഉണ്ടല്ലോ. പിന്നെ സ്വന്തം എന്തിന്?'),
 ('V','V','നേഹേ, സാധാരണ ആവശ്യങ്ങൾക്ക് റെഡിമെയ്ഡ് മതി.'),
 ('A','A','എപ്പോഴാണ് സ്വന്തം വേണ്ടത്?'),
 ('V','wide','നിന്റെ ജോലി രീതി വ്യത്യസ്തമാകുമ്പോൾ. ടൂളിന് വേണ്ടി ബിസിനസ് മാറ്റേണ്ടതില്ല.')],
 'ബിസിനസിന് പറ്റുന്ന ടൂൾ.\nടൂളിന് പറ്റുന്ന ബിസിനസ് അല്ല.', topics.CTA_SOFTWARE, theme="faq")
