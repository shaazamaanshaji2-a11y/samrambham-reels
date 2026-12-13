# Digital Kada seed batch 01 (13 Dec 2026), topic bill. Facts only from topics.FACTS_BILL. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo('bl001', 'freelancer', 'A', 'home', 'ആര് പേ ചെയ്തു\nആര് ചെയ്തില്ല?', [
 ('A','wide','അരുണേ, ആര് പണം തന്നു എന്ന് ഓർക്കാൻ പറ്റുന്നില്ല.'),
 ('V','V','സ്നേഹേ, ഓരോ ബില്ലിനും പേയ്മെന്റ് ലിങ്ക് അയക്കാം. പേ ചെയ്താൽ രസീത് തനിയെ പോകും.'),
 ('A','A','ബാക്കിയുള്ളവരെ?'),
 ('V','wide','ആര് ബാക്കി എന്ന ലിസ്റ്റ് കാണാം. ഓർമ്മയിൽ വെക്കേണ്ട.')],
 'ഓർമ്മയിൽ കണക്ക് വേണ്ട.', topics.CTA_BILLING, theme="faq")
duo('bl002', 'shop_owner', 'B', 'shop', 'പേയ്മെന്റ് ലിങ്ക്\nവാട്സാപ്പിൽ എങ്ങനെ?', [
 ('A','wide','സുരേഷേ, കസ്റ്റമർക്ക് യുപിഐ ലിങ്ക് അയക്കാൻ പറ്റുമോ?'),
 ('V','V','ബിനൂ, പറ്റും. പേയ്മെന്റ് ഗേറ്റ്\u200cവേ വഴി ലിങ്ക് ഉണ്ടാക്കാം. അതിന് കെവൈസി വേണം.'),
 ('A','A','ഗേറ്റ്\u200cവേക്ക് പണം പോകുമോ?'),
 ('V','wide','ഓരോ ഇടപാടിനും ഒരു ചെറിയ ഭാഗം പോകും. അത് മുമ്പേ ചോദിച്ച് അറിയണം.')],
 'ലിങ്ക് അയക്കൂ.\nപണം വരട്ടെ.', topics.CTA_BILLING, theme="faq")
