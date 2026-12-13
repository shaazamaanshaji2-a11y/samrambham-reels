# Digital Kada seed batch 01 (13 Dec 2026), topic qr. Facts only from topics.FACTS_QR. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo('qr001', 'restaurant', 'A', 'cafe', 'മെനു കാർഡ് വീണ്ടും\nപ്രിന്റ് ചെയ്യേണ്ട', [
 ('A','wide','റോഷാ, ഐറ്റം മാറുമ്പോൾ എല്ലാം മെനു കാർഡ് വീണ്ടും അടിക്കണം.'),
 ('V','V','ആൽവിനേ, ടേബിളിൽ ഒരു ക്യൂആർ കോഡ് വെക്കൂ. കസ്റ്റമർ ഫോണിൽ മെനു കാണും.'),
 ('A','A','മാറ്റം വരുത്താൻ?'),
 ('V','wide','ഫോണിൽ നിന്ന് തന്നെ മാറ്റാം. പ്രിന്റ് വേണ്ട.')],
 'ഒരു ക്യൂആർ.\nഎപ്പോഴും പുതിയ മെനു.', topics.CTA_MENU, theme="faq")
duo('qr002', 'bakery', 'B', 'teashop', 'ക്യൂആർ മെനുവിൽ നിന്ന്\nനേരെ ഓർഡർ', [
 ('A','wide','വിഷ്ണൂ, ക്യൂആർ മെനു കണ്ടിട്ട് ആളുകൾ എങ്ങനെ ഓർഡർ ചെയ്യും?'),
 ('V','V','അനൂ, മെനുവിൽ തന്നെ ഓർഡർ ബട്ടൺ വെക്കാം. അല്ലെങ്കിൽ നിന്റെ വാട്സാപ്പിലേക്ക് ലിങ്ക്.'),
 ('A','A','കേക്കിന്റെ ഫോട്ടോയും?'),
 ('V','wide','ഇടാം. ഫോട്ടോ കണ്ട് തിരഞ്ഞെടുക്കാൻ എളുപ്പമാണ്.')],
 'കാണുന്നിടത്ത് തന്നെ\nഓർഡർ.', topics.CTA_MENU, theme="faq")
