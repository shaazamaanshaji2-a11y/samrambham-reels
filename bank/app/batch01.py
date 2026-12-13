# Digital Kada seed batch 01 (13 Dec 2026), topic app. Facts only from topics.FACTS_APP. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo('ap001', 'startup_founder', 'A', 'gulfoffice', 'ആപ്പ് ചെയ്യും മുമ്പ്\nഈ ചോദ്യം ചോദിക്കൂ', [
 ('A','wide','ആസിഫേ, നാട്ടിലെ ബിസിനസിന് ഒരു ആപ്പ് വേണം. എവിടെ തുടങ്ങും?'),
 ('V','V','ഷഹാനേ, ആര് ഉപയോഗിക്കും, എന്തിന് ഉപയോഗിക്കും എന്ന് ആദ്യം എഴുതൂ.'),
 ('A','A','അത് കഴിഞ്ഞാൽ?'),
 ('V','wide','ആപ്പ് ഇട്ടാൽ തീരില്ല. പുതിയ ഫോൺ വേർഷനുകൾക്ക് അപ്ഡേറ്റ് വേണം.')],
 'ആപ്പ് ഒരു തുടക്കമാണ്.\nഅവസാനമല്ല.', topics.CTA_APP, theme="faq")
duo('ap002', 'delivery_business', 'B', 'canteen', 'പ്ലേ സ്റ്റോറിൽ ആപ്പ്\nഇടാൻ എന്ത് വേണം?', [
 ('A','wide','അമലേ, ആപ്പ് റെഡി ആയാൽ പ്ലേ സ്റ്റോറിൽ ഉടനെ വരുമോ?'),
 ('V','V','ആതിരേ, ഡെവലപ്പർ അക്കൗണ്ട് വേണം. ആപ്പ് സ്റ്റോർ റിവ്യൂ ചെയ്യും.'),
 ('A','A','ഐഫോണിലോ?'),
 ('V','wide','അതിന് ആപ്പിളിന്റെ അക്കൗണ്ട് വേറെ വേണം. അതും റിവ്യൂ ഉണ്ട്. സമയം കണക്കിൽ വെക്കൂ.')],
 'ലോഞ്ച് തീയതി പറയും മുമ്പ്\nറിവ്യൂ സമയം കൂട്ടൂ.', topics.CTA_APP, theme="faq")
