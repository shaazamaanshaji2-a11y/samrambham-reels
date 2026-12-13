# Digital Kada seed batch 01 (13 Dec 2026), topic co. Facts only from topics.FACTS_CO. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
CTA_WEBSITE, CTA_LANDING = topics.CTA_WEBSITE, topics.CTA_LANDING
CTA_START, CTA_NAME, CTA_AFTER, CTA_DOCS = CTA_WEBSITE, CTA_LANDING, CTA_WEBSITE, CTA_LANDING   # names the engine expects for topic co
duo('ws001', 'shop_owner', 'A', 'shop', 'ഇൻസ്റ്റഗ്രാം ഉണ്ടല്ലോ.\nപിന്നെ വെബ്സൈറ്റ് എന്തിന്?', [
 ('A','wide','സുരേഷേ, കടയ്ക്ക് ഇൻസ്റ്റഗ്രാം പേജ് ഉണ്ട്. ഇനി വെബ്സൈറ്റ് വേണോ?'),
 ('V','V','ബിനൂ, പേജ് ഇൻസ്റ്റഗ്രാമിന്റേതാണ്. വെബ്സൈറ്റ് നിന്റെ സ്വന്തം അഡ്രസ്സ് ആണ്.'),
 ('A','A','അതുകൊണ്ട് എന്താ ഗുണം?'),
 ('V','wide','ഗൂഗിളിൽ തിരയുന്നവർക്ക് നിന്നെ കാണാം. രാത്രിയും എൻക്വയറി വരാം.')],
 'പേജ് വാടകവീട്.\nവെബ്സൈറ്റ് സ്വന്തം വീട്.', CTA_WEBSITE, theme="faq")
duo('ws002', 'clinic', 'B', 'office', 'വെബ്സൈറ്റ് ചെയ്യും മുമ്പ്\nഈ 3 കാര്യം', [
 ('A','wide','രാഹുലേ, ക്ലിനിക്കിന് വെബ്സൈറ്റ് ചെയ്യണം. എവിടെ തുടങ്ങും?'),
 ('V','V','നേഹേ, ആദ്യം ലക്ഷ്യം തീരുമാനിക്കൂ. അപ്പോയിന്റ്മെന്റ് വേണോ, ഫോൺ കോൾ വേണോ?'),
 ('A','A','പിന്നെ?'),
 ('V','wide','ഡൊമെയ്ൻ നിന്റെ പേരിൽ തന്നെ എടുക്കണം. ലോഗിനും നിന്റെ കയ്യിൽ വേണം.')],
 'ഡൊമെയ്ൻ നിന്റെ പേരിൽ.\nലോഗിൻ നിന്റെ കയ്യിൽ.', CTA_LANDING, theme="faq")
