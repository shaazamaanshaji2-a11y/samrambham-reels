# Digital Kada seed batch 01 (13 Dec 2026), topic pwa. Facts only from topics.FACTS_PWA. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo('pw001', 'small_shop', 'A', 'office', 'ആപ്പും വെബ്സൈറ്റും അല്ല.\nപിഡബ്ല്യുഎ എന്താണ്?', [
 ('A','wide','രാഹുലേ, പിഡബ്ല്യുഎ എന്ന് കേട്ടു. അതെന്താ സാധനം?'),
 ('V','V','നേഹേ, ഫോണിൽ ഇൻസ്റ്റാൾ ചെയ്യാവുന്ന വെബ്സൈറ്റ് ആണ്. ആപ്പ് പോലെ തുറക്കും.'),
 ('A','A','പ്ലേ സ്റ്റോർ വേണ്ടേ?'),
 ('V','wide','വേണ്ട. ബ്രൗസറിൽ നിന്ന് നേരെ ഹോം സ്ക്രീനിൽ ഇടാം. ഫോണിലും കമ്പ്യൂട്ടറിലും ഒന്ന് മതി.')],
 'ഒരു ബിൽഡ്.\nഫോണിലും കമ്പ്യൂട്ടറിലും.', topics.CTA_PWA, theme="faq")
duo('pw002', 'restaurant', 'B', 'cafe', 'നിന്റെ ബിസിനസിന്\nആപ്പ് വേണോ?', [
 ('A','wide','റോഷാ, റെസ്റ്റോറന്റിന് ഒരു ആപ്പ് ചെയ്യണം എന്ന് വിചാരിക്കുന്നു.'),
 ('V','V','ആൽവിനേ, ആദ്യം ചോദിക്ക്. കസ്റ്റമർ ഒരു ആപ്പ് കൂടി ഇൻസ്റ്റാൾ ചെയ്യുമോ?'),
 ('A','A','ഇല്ലെങ്കിൽ?'),
 ('V','wide','പിഡബ്ല്യുഎ മതിയാകും. ഫോണിലെ വലിയ ഫീച്ചറുകൾ വേണമെങ്കിൽ മാത്രം ആപ്പ്.')],
 'ആവശ്യം ആദ്യം.\nആപ്പ് പിന്നെ.', topics.CTA_PWA, theme="faq")
