# Digital Kada seed batch 01 (13 Dec 2026), topic book. Facts only from topics.FACTS_BOOK. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo('bk001', 'clinic', 'A', 'office', 'ഫോണിൽ ബുക്കിംഗ് എടുത്ത്\nമടുത്തോ?', [
 ('A','wide','രാഹുലേ, ക്ലിനിക്കിൽ ദിവസം മുഴുവൻ ഫോൺ അപ്പോയിന്റ്മെന്റ് ആണ്.'),
 ('V','V','നേഹേ, ഓൺലൈൻ ബുക്കിംഗ് ആയാൽ രോഗി തന്നെ ഒഴിവുള്ള സമയം നോക്കി എടുക്കും.'),
 ('A','A','വരാതിരുന്നാലോ?'),
 ('V','wide','തലേദിവസം റിമൈൻഡർ പോകും. അന്നത്തെ ലിസ്റ്റ് ഒരിടത്ത് കാണാം.')],
 'ഫോൺ കുറയും.\nലിസ്റ്റ് ക്ലിയർ.', topics.CTA_BOOKING, theme="faq")
duo('bk002', 'salon', 'B', 'home', 'സലൂണിന് സ്ലോട്ട്\nബുക്കിംഗ് എങ്ങനെ?', [
 ('A','wide','അരുണേ, സലൂണിൽ ഒരേ സമയം രണ്ട് പേർ വന്ന് പ്രശ്നമായി.'),
 ('V','V','സ്നേഹേ, ഓരോ സർവീസിനും എത്ര സമയം എന്ന് ആദ്യം തീരുമാനിക്കൂ.'),
 ('A','A','പിന്നെ?'),
 ('V','wide','ആ സമയം അനുസരിച്ച് സ്ലോട്ട് വെക്കാം. ക്യാൻസൽ റൂളും എഴുതി വെക്കൂ.')],
 'സമയം ആദ്യം.\nസ്ലോട്ട് പിന്നെ.', topics.CTA_BOOKING, theme="faq")
