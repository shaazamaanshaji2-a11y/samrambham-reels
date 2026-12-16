# hire: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd006', 'first_employee', 'A', 'office', 'ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത് എന്താണ് ഇപ്പോൾ?', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത് എന്താണ് ഇപ്പോൾ?'), ('V', 'V', 'നേഹേ, ജോലിയുടെ ചുമതല, കഴിവ്, സമയം, സ്ഥലം, ശമ്പള പരിധി, റിപ്പോർട്ട് എല്ലാം വ്യക്തമാക്കുക.'), ('A', 'A', 'അപ്പോൾ റിഫറൽ, ജോബ് പോർട്ടൽ, ലിങ്ക്ഡിൻ, ക്യാമ്പസ് സെൽ, പ്രാദേശിക ഗ്രൂപ്പ് ഏത് വഴി തേടണം?'), ('V', 'wide', 'സമാന ചോദ്യങ്ങൾ എല്ലാം ചോദിക്കുക, ജോലിസംബന്ധമായ ചെറിയ ടെസ്റ്റ് ചേർക്കുക; അവർ ചെയ്തത് ചോദിക്കുക.'), ('V', 'V', 'സമ്മതം ലഭിച്ചാൽ മാത്രമേ റഫറൻസ്, ബാക്ക്ഗ്രൗണ്ട് പരിശോധിക്കൂ. നിയമം പ്രകാരം അപ്പോയിന്റ്മെന്റ് ലെറ്റർ വേണം.'), ('A', 'wide', 'അപ്പോയിന്റ്മെന്റ് ലെറ്റർ തയാറാക്കി ഉടൻ നൽകാം.')],
 'ജോലി നിർവചനം, റഫറൻസ്,\nഅപ്പോയിന്റ്മെന്റ്', topics.CTAS['hire'][0], theme='crm',
 cap_ml='സ്റ്റാഫ് നിയമിക്കുമ്പോൾ ജോലിയുടെ ചുമതലകൾ വ്യക്തമാക്കണം. റഫറൽ, ജോബ് പോർട്ടൽ, ലിങ്ക്ഡിൻ വഴി അപേക്ഷകനെ കണ്ടെത്താം. നിങ്ങൾക്ക് ഇതു സഹായകരമാണോ?',
 cap_en='When hiring staff, define job duties clearly. Use referrals, job portals, LinkedIn to find candidates. Does this help you?',
 cap_mg='Staff hire cheyyumbo job duties clear aakkuka. Referral, job portal, LinkedIn use cheyyam. Ith help aayi?')

duo('hrd007', 'hiring_mistake', 'A', 'teashop', 'സ്റ്റാഫ് ഇന്റർവ്യൂവിൽ ചോദിക്കേണ്ട\nചോദ്യങ്ങൾ എന്താണെന്ന്?', [('A', 'wide', 'വിഷ്ണൂ, സ്റ്റാഫ് ഇന്റർവ്യൂവിൽ ചോദിക്കേണ്ട ചോദ്യങ്ങൾ എന്താണെന്ന്?'), ('V', 'V', 'അനൂ, ഉദ്യോഗ പരിചയം, പ്രശ്ന പരിഹാരം, ടീം വർക്ക്, ലക്ഷ്യങ്ങൾ എന്നിവയുടെ ചോദ്യങ്ങൾ ചോദിക്കുക.'), ('A', 'A', 'അവരുടെ ജോലിയിൽ നടത്തിയ ചെറിയ ടെസ്റ്റ് ചേർക്കാമോ?'), ('V', 'wide', 'ടെസ്റ്റ്, അവരുടെ പഴയ ജോലിയുടെ ഉദാഹരണം ചോദിക്കുക; ഇതാണ് യഥാർത്ഥ പരിചയം കാണാൻ സഹായിക്കുന്നത്.'), ('V', 'V', 'അഭ്യർത്ഥകന്റെ എഴുത്ത് സമ്മതം ലഭിക്കാതെ പശ്ചാത്തല പരിശോധന നടത്തരുത്.'), ('A', 'wide', 'ഇപ്പോൾ ടെസ്റ്റ് ഉൾപ്പെടുത്തി ഇന്റർവ്യൂ ഷെഡ്യൂൾ ചെയ്യാം.')],
 'ചോദ്യങ്ങൾ, ടെസ്റ്റ്, സമ്മതം,\nപശ്ചാത്തല പരിശോധന', topics.CTAS['hire'][1], theme='faq',
 cap_ml='ഇന്റർവ്യൂവിൽ അനുഭവം, പ്രശ്നപരിഹാരം, ടീം വർക്ക് ചോദ്യങ്ങൾ ചോദിക്കുക. ചെറിയ ടെസ്റ്റ് ചേർത്ത് യഥാർത്ഥ പരിചയം പരിശോധിക്കുക. ഇതു നിങ്ങൾക്ക് സഹായകരമാണോ?',
 cap_en='Ask about experience, problem solving, teamwork during interviews. Include a small test to assess real skills. Does this help you?',
 cap_mg='Interviewil experience, problem solving, teamwork query cheyyuka. Small test add cheyyam. Ith help aayi?')

duo('hrt008', 'hiring_mistake', 'B', 'office', 'തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ എന്ത്\nചെയ്യും ഇപ്പോൾ?', [('A', 'wide', 'രാഹുലേ, തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ എന്ത് ചെയ്യും ഇപ്പോൾ?'), ('V', 'V', 'നേഹേ, ജോലിയുടെ ആവശ്യകതകൾ വ്യക്തമായി രേഖപ്പെടുത്തുക, കഴിവ്, പരിചയം, സമയം എന്നിവ.'), ('A', 'A', 'റഫറൻസ്, ബാക്ക്ഗ്രൗണ്ട് പരിശോധിക്കണം.'), ('V', 'wide', 'അഭ്യർത്ഥകന്റെ എഴുത്ത് സമ്മതം ലഭിച്ചാൽ മാത്രമേ പരിശോധന നടത്തൂ. നിയമം പ്രകാരം അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകണം.'), ('V', 'V', 'റഫറൽ, ജോബ് പോർട്ടൽ, ലിങ്ക്ഡിൻ എന്നിവ വഴി അപേക്ഷകനെ കണ്ടെത്തി, ജോലിസംബന്ധമായ ചെറിയ ടെസ്റ്റ് ചേർക്കുക.'), ('A', 'wide', 'ഇതോടെ തെറ്റായ ആളെ നിയമിക്കാൻ സാധ്യത കുറയും.')],
 'ജോലി നിർവചനം, റഫറൻസ്, ടെസ്റ്റ്', topics.CTAS['hire'][0], theme='tip',
 cap_ml='തെറ്റായ ആളെ എടുക്കാതിരിക്കാൻ ജോലി നിർവചനം വ്യക്തമായി നിർവചിക്കുക. റഫറൻസ്, ബാക്ക്ഗ്രൗണ്ട്, ടെസ്റ്റ് ചേർക്കുക. ഇത് നിങ്ങളെ സഹായിക്കുമോ?',
 cap_en='Define job clearly to avoid wrong hires. Include reference, background checks, test. Will this help you?',
 cap_mg='Wrong hire avoid cheyyan job clear aakuka. Reference, background check, test add cheyyam. Ith help aayi?')

