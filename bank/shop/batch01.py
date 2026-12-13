# Digital Kada seed batch 01 (13 Dec 2026), topic shop. Facts only from topics.FACTS_SHOP. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo('sp001', 'home_baker', 'A', 'home', 'ഹോം ബേക്കർക്ക്\nഓൺലൈൻ ഷോപ്പ് വേണോ?', [
 ('A','wide','അരുണേ, കേക്ക് ഓർഡർ എല്ലാം വാട്സാപ്പിലാണ്. ഓൺലൈൻ ഷോപ്പ് വേണോ?'),
 ('V','V','സ്നേഹേ, ഓർഡർ കൂടുമ്പോൾ മെസേജ് തിരഞ്ഞ് സമയം പോകും. ഷോപ്പിൽ ഫോട്ടോയും ഓപ്ഷനും ഒരിടത്ത് കാണാം.'),
 ('A','A','പേയ്മെന്റ് എങ്ങനെ?'),
 ('V','wide','യുപിഐ ആയി സ്വീകരിക്കാം. ഡെലിവറി പ്ലാൻ ആദ്യം എഴുതി വെക്കൂ.')],
 'ഓർഡർ ഒരിടത്ത്.\nസമയം നിനക്ക്.', topics.CTA_SHOP, theme="faq")
duo('sp002', 'boutique', 'B', 'teashop', 'ആമസോൺ വേണോ\nസ്വന്തം സൈറ്റ് വേണോ?', [
 ('A','wide','വിഷ്ണൂ, ബൂട്ടീക്കിന്റെ ഡ്രസ് ആമസോണിൽ ഇടണോ, സ്വന്തം സൈറ്റ് വേണോ?'),
 ('V','V','അനൂ, ആമസോണിൽ അവരുടെ ആളുകൾ കാണും. പക്ഷേ നിയമവും കമ്മീഷനും അവരുടേതാണ്.'),
 ('A','A','സ്വന്തം സൈറ്റിൽ?'),
 ('V','wide','കസ്റ്റമർ നിന്റേതാണ്. വീണ്ടും വാങ്ങാൻ അവർ നിന്റെ അടുത്തേക്ക് തന്നെ വരും.')],
 'കസ്റ്റമർ നിന്റേതാകണം.', topics.CTA_SHOP, theme="faq")
