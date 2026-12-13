# Digital Kada seed batch 01 (13 Dec 2026), topic care. Facts only from topics.FACTS_CARE. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo('dm001', 'new_business', 'A', 'office', 'ഡൊമെയ്ൻ പുതുക്കാൻ\nമറന്നാൽ?', [
 ('A','wide','രാഹുലേ, വെബ്സൈറ്റ് ഒരു ദിവസം പെട്ടെന്ന് തുറക്കുന്നില്ല.'),
 ('V','V','നേഹേ, ഡൊമെയ്ൻ പുതുക്കാൻ മറന്നതാകാം. അത് എല്ലാ വർഷവും പുതുക്കണം.'),
 ('A','A','എങ്ങനെ ഒഴിവാക്കും?'),
 ('V','wide','പുതുക്കുന്ന തീയതി കുറിച്ച് വെക്കൂ. ഡൊമെയ്ൻ നിന്റെ ഇമെയിലിൽ തന്നെ വേണം.')],
 'തീയതി മറന്നാൽ\nസൈറ്റ് പോകും.', topics.CTA_DOMAIN, theme="faq")
duo('dm002', 'email_problem', 'B', 'shop', 'ബിസിനസ് ഇമെയിൽ\nഎന്തിന്?', [
 ('A','wide','സുരേഷേ, ഇമെയിൽ ജിമെയിലിൽ ആണ്. അത് മതിയോ?'),
 ('V','V','ബിനൂ, നിന്റെ ഡൊമെയ്നിൽ ഉള്ള ഇമെയിൽ കസ്റ്റമർക്ക് കൂടുതൽ വിശ്വാസം നൽകും.'),
 ('A','A','അത് കൂടാതെ?'),
 ('V','wide','ജോലിക്കാരൻ പോയാലും ആ ഇമെയിൽ ബിസിനസിന്റെ കയ്യിൽ തന്നെ നിൽക്കും.')],
 'ഇമെയിലും ബിസിനസിന്റേതാകണം.', topics.CTA_DOMAIN, theme="faq")
