# crm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd021', 'trader', 'A', 'shop', 'സെയിൽസ് ടീമിന്റെ ലീഡ്സ് ഒരിടത്ത് വേണോ?', [('A', 'wide', 'സുരേഷേ, ടീമിലെ എല്ലാവരുടെയും ലീഡുകൾ വെവ്വേറെ ഫോണുകളിലാണ് ഇരിക്കുന്നത്.'), ('V', 'V', 'ബിനൂ, ഒരു കസ്റ്റമർ ലിസ്റ്റ് സിസ്റ്റം ഉണ്ടെങ്കിൽ എല്ലാം ഒരിടത്ത് കാണാം.'), ('A', 'A', 'ആര് ആരെയൊക്കെ വിളിച്ചു എന്ന വിവരം ഒരൊറ്റ സ്ക്രീനിൽ ലഭിക്കും.'), ('V', 'wide', 'ടീമിന്റെ ജോലി എളുപ്പമാക്കാൻ സിആർഎം മികച്ചതാണ്.')],
 'സെയിൽസ് വിവരങ്ങൾ എല്ലാം\nവിരൽത്തുമ്പിൽ ലഭ്യമാക്കാം', topics.CTAS['crm'][0], theme='new',
 cap_ml='നിങ്ങളുടെ സെയിൽസ് ടീം നടത്തുന്ന ഫോൺ കോളുകളും വിവരങ്ങളും ഒരിടത്ത് ലഭ്യമാക്കാൻ ബിസിനസ് പോർട്ടൽ സഹായിക്കും. ഇതിനായി ഒരു സിആർഎം ക്രമീകരിക്കാവുന്നതാണ്. ഇത് നിങ്ങളുടെ ടീമിന് ഉപകരിക്കുമോ?',
 cap_en='Bring all sales team lead details to a single screen with a CRM. Keep track of customer statuses and prevent overlap across your team. Want to set up a system for your shop?',
 cap_mg='Sales team-inte leads ellaam oru sthalathu ethikkaan CRM sahayaikkum. Customer list clear aayi manage cheyyaam. Ningalude shop-il ithu veno?')

duo('crt025', 'service_business', 'A', 'office', '3 കാര്യം: സിആർഎം സെറ്റ് ചെയ്യുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, സിആർഎം സിസ്റ്റം ബിസിനസിൽ കൊണ്ടുവരുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ആദ്യമായി ടീമിന്റെ ഫോളോഅപ്പ് രീതി വ്യക്തമായി മനസ്സിലാക്കുക.'), ('A', 'A', 'ആവശ്യമായ ഫീച്ചറുകളും ലിഡ് സ്റ്റാറ്റസുകളും മുൻകൂട്ടി തീരുമാനിക്കുക.'), ('V', 'wide', 'ലളിതമായ സിസ്റ്റം ഉപയോഗിച്ച് തുടക്കം കുറിക്കുക.')],
 'ലളിതമായ രീതിയിലൂടെ മികച്ച\nസിആർഎം നിർമ്മിച്ചെടുക്കാം', topics.CTAS['crm'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ ആപ്പ് അല്ലെങ്കിൽ ബിസിനസ് സിസ്റ്റത്തിലേക്ക് സിആർഎം കൊണ്ടുവരുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ. ടീം രീതികൾ, ആവശ്യമായ സ്ക്രീനുകൾ, ലളിതമായ ഫീച്ചറുകൾ എന്നിവ മനസ്സിലാക്കൂ. അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential points to consider when setting up a CRM for your business. Understand follow-up workflows, map required screens, and start simple. Have you tried setting up one?',
 cap_mg='CRM set cheyyumpol dhyanikkenda 3 kaaryangal. Direct workflow മനസ്സിലാക്കി simple aayi thudaങ്ങാം. Ningalude opinion comment cheyyoo.')

