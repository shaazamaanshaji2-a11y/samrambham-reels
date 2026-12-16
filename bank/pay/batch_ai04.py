# pay: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd008', 'first_hire', 'A', 'office', 'ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?', [('A', 'wide', 'രാഹുലേ, ഇഎസ്ഐ എപ്പോൾ തുടങ്ങണം?'), ('V', 'V', 'നേഹേ, 10-ൽ കൂടുതൽ ജീവനക്കാരുള്ള സ്ഥാപനങ്ങൾക്ക് ESIC (എംപ്ലോയ്\u200cസ് സോഷ്യൽ ഇൻഷുറൻസ്) ബാധകമാണ്.'), ('A', 'A', 'എനിക്ക് 12 ജീവനക്കാരുണ്ട്, എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ESIC ചുമത്തൽ 0.75% ജീവനക്കാരുടെ വേതനം, 3.25% തൊഴിൽദാതാവിന്റെ പങ്ക്, 15 ദിവസത്തിനുള്ളിൽ അടയ്ക്കണം.'), ('V', 'V', 'പേയ്മെന്റ് വൈകിയാൽ പരിശോധനയും ശിക്ഷയും വരാം, അതിനാൽ സമയത്ത് നല്കണം.'), ('A', 'wide', 'ഇപ്പോൾ തന്നെ ESIC രജിസ്ട്രേഷൻ ചെയ്തു, ചുമത്തൽ ആരംഭിക്കുന്നു.')],
 'ESIC സമയത്ത് അടയ്ക്കുക\nപിഴകൾ ഒഴിവാക്കാം', topics.CTAS['pay'][0], theme='crm',
 cap_ml='കേരളത്തിലെ ബിസിനസ് ഉടമകൾക്ക് ലൈസൻസ്, GST, FSSAI, ട്രേഡ്\u200cമാർക്ക്, ലോൺ സംബന്ധിച്ച നിയമങ്ങൾ അറിയാം. ESIC ചുമത്തൽ എപ്പോൾ തുടങ്ങണം, ഏത് സാഹചര്യത്തിൽ ബാധകമാണ്? നിങ്ങൾക്ക് ഇതു സഹായകരമോ?',
 cap_en='Business owners in Kerala need to know about licences, GST, FSSAI, trademark, loan regulations. When to start ESIC contributions and when it applies? Is this helpful to you?',
 cap_mg='Kerala business owners need licence, GST, FSSAI, trademark, loan info. ESIC contribution start eppozha, engane apply? Ini helpful ano?')

duo('pyt010', 'salary_split', 'B', 'cafe', '2 പ്രധാന കാര്യങ്ങൾ: ശമ്പളം\nവിഭജിക്കുമ്പോൾ', [('A', 'wide', 'റോഷാ, 2 പ്രധാന കാര്യങ്ങൾ: ശമ്പളം വിഭജിക്കുമ്പോൾ'), ('V', 'V', 'ആൽവിനേ, ശമ്പളം വിഭജിച്ചാൽ EPF കണക്കിൽ മാറ്റം വരില്ല; മുഴുവൻ വേതനമായി കണക്കാക്കണം.'), ('A', 'A', 'പക്ഷേ ചില ആനുകൂല്യങ്ങൾ 50%‑ക്കു മുകളിൽ എങ്കിൽ എന്ത്?'), ('V', 'wide', 'അവയുടെ മൂല്യം വേതനത്തിൽ കൂട്ടി EPF കണക്കിൽ ഉൾപ്പെടുത്തണം, ഇല്ലെങ്കിൽ പരിശോധകൻ ശിക്ഷിക്കും.'), ('V', 'V', 'പേയ്\u200cറോൾ സോഫ്റ്റ്\u200cവെയറിൽ ആനുകൂല്യങ്ങൾ വേതനത്തിൽ ചേർക്കാൻ ശ്രദ്ധിക്കുക.'), ('A', 'wide', 'ഇപ്പോൾ ആനുകൂല്യങ്ങൾ വേതനത്തിൽ ഉൾപ്പെടുത്തി കണക്കാക്കും.')],
 'വിതരണം EPF-യിൽ ബാധകമല്ല\nപൂർണ്ണ വേതനം കണക്കാക്കൂ', topics.CTAS['pay'][0], theme='tip',
 cap_ml='കേരളത്തിലെ ബിസിനസ് ഉടമകൾക്ക് ലൈസൻസ്, GST, FSSAI, ട്രേഡ്\u200cമാർക്ക്, ലോൺ സംബന്ധിച്ച നിയമങ്ങൾ അറിയാം. ശമ്പളം വിഭജിക്കുമ്പോൾ EPF എങ്ങനെ ബാധിക്കുന്നു? നിങ്ങൾക്ക് ഇതു സഹായകരമാണോ?',
 cap_en='Business owners in Kerala need to know about licences, GST, FSSAI, trademark, loan rules. How does salary split affect PF? Is this helpful to you?',
 cap_mg='Kerala business owners need licence, GST, FSSAI, trademark, loan info. Salary split EPF impact eppozha? Ini helpful ano?')

