# Digital Kada seed batch 01 (13 Dec 2026), topic aic. Facts only from topics.FACTS_AIC. No prices, offers or promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, topics = _h.duo, _h.S, _h.topics
duo('ac001', 'busy_owner', 'A', 'office', 'എല്ലാ ദിവസവും പോസ്റ്റ്.\nസമയം എവിടെ?', [
 ('A','wide','രാഹുലേ, ദിവസവും പോസ്റ്റ് ഇടണം എന്ന് പറയുന്നു. സമയം ഇല്ല.'),
 ('V','V','നേഹേ, എഐ കൊണ്ട് ഐഡിയയും ക്യാപ്ഷനും എഴുതിക്കാം. സിസ്റ്റം തന്നെ പോസ്റ്റ് ചെയ്യും.'),
 ('A','A','തെറ്റ് വന്നാലോ?'),
 ('V','wide','അതിനാണ് നിയമങ്ങൾ. എന്ത് പറയണം, എന്ത് പറയരുത് എന്ന് നീ തന്നെ സെറ്റ് ചെയ്യണം.')],
 'എഐ എഴുതും.\nനിയമം നീ വെക്കണം.', topics.CTA_CONTENT, theme="faq")
duo('ac002', 'coach', 'B', 'cafe', 'എഐ കണ്ടന്റിൽ\nഇത് ശ്രദ്ധിക്കണം', [
 ('A','wide','റോഷാ, എഐ എഴുതിയ പോസ്റ്റ് നേരെ ഇടാമോ?'),
 ('V','V','ആൽവിനേ, നിയമം ഇല്ലാതെ വിട്ടാൽ ഒരേ കാര്യം ആവർത്തിക്കും. ചിലപ്പോൾ തെറ്റും പറയും.'),
 ('A','A','അപ്പോൾ?'),
 ('V','wide','നിന്റെ ശബ്ദം, നിന്റെ നിയമം. ഇടയ്ക്ക് ഒരാൾ നോക്കണം.')],
 'ഓട്ടോമേഷൻ ഉണ്ട്.\nനോട്ടം വേണം.', topics.CTA_CONTENT, theme="faq")
