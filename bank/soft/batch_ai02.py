# soft: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd010', 'agency', 'B', 'cafe', 'സോഫ്റ്റ്വെയർ പറയും മുൻപ്\nപ്രോസസ് എഴുതി വെക്കുക', [('A', 'wide', 'റോഷാ, സോഫ്റ്റ്വെയർ ചെയ്യുമ്പോൾ ആദ്യം എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'ആൽവിനേ, നേരെ കോഡിംഗ് തുടങ്ങുകയല്ലേ വേണ്ടത്?'), ('A', 'A', 'അല്ല, നിലവിലെ പ്രോസസ്സും റിപ്പോർട്ടുകളും പേപ്പറിൽ എഴുതണം.'), ('V', 'wide', 'കൃത്യമായ പ്ലാനിംഗ് പണം ലാഭിക്കും.')],
 'പ്രോസസ് വ്യക്തമാക്കൂ\nസോഫ്റ്റ്വെയർ വിജയിപ്പിക്കൂ', topics.CTAS['soft'][0], theme='new',
 cap_ml='ഒരു ആപ്പ് അല്ലെങ്കിൽ സോഫ്റ്റ്വെയർ ചെയ്യുന്നതിന് മുൻപ് ബിസിനസ് പ്രോസസ്സ് എഴുതി വെക്കൂ. കാര്യങ്ങൾ വ്യക്തമായാൽ സിസ്റ്റം നിർമ്മാണം എളുപ്പമാകും. നിങ്ങളുടെ ബിസിനസ്സ് പ്രോസസ്സ് വ്യക്തമാണോ?',
 cap_en='Document your business process before getting software developed. Clear requirements lead to better systems. Have you documented your workflow yet?',
 cap_mg='Software paranju kodukkunnathinu munpu process ezhuthi vekkuka. Ithanu nalla oru app undaakkaanulla aadhyathe pati. Ningalude process ezhuthi vechitundo?')

duo('swd011', 'institute', 'A', 'classroom', 'കസ്റ്റം സോഫ്റ്റ്വെയർ എന്ന്\nകേട്ട് പേടിക്കേണ്ടതുണ്ടോ?', [('A', 'wide', 'ആദർശേ, കസ്റ്റം സിസ്റ്റം ഉണ്ടാക്കാൻ വലിയ ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'നിമ്മീ, നമ്മുടെ രീതികൾക്കനുസരിച്ച് മാറ്റാൻ പറ്റുമോ?'), ('A', 'A', 'തീർച്ചയായും, നിങ്ങളുടെ വർക്ക്ഫ്ലോയ്ക്ക് അനുസരിച്ചാണ് അത് ചെയ്യുന്നത്.'), ('V', 'wide', 'ആവശ്യം വ്യക്തമാണെങ്കിൽ കാര്യങ്ങൾ ലളിതമാണ്.')],
 'നിങ്ങളുടെ രീതിക്ക്\nഅനുയോജ്യമായ സിസ്റ്റം', topics.CTAS['soft'][0], theme='faq',
 cap_ml='സ്ഥാപനങ്ങൾക്ക് കസ്റ്റം വെബ് ആപ്പ് ആവശ്യമാണോ? നിങ്ങളുടെ ദൈനംദിന കാര്യങ്ങൾ എളുപ്പമാക്കാൻ സിസ്റ്റത്തിന് സാധിക്കും. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇപ്പോൾ ഏത് സിസ്റ്റമാണ് ഉപയോഗിക്കുന്നത്?',
 cap_en='Is custom software suitable for your institute or organization? Tailored web apps align perfectly with your operations. What system do you currently use?',
 cap_mg='Custom software ningalude സ്ഥാപനത്തിന് avashyamaano? Workflows lalthamaakkaan custom systems sahayeekkum. Ippol eathu system aanu upayogikkunnath?')

duo('swd012', 'trader', 'B', 'hotellobby', 'വെബ് ആപ്പുകൾ ബിസിനസ്സിന്\nനൽകുന്ന പ്രധാന നേട്ടങ്ങൾ', [('A', 'wide', 'ജെയ്സൺ, ഓൺലൈൻ ആയി ജോലി കാര്യങ്ങൾ നോക്കാൻ വെബ് ആപ്പ് വേണമെന്നുണ്ടോ?'), ('V', 'V', 'നീതൂ, സാധാരണ വെബ്സൈറ്റ് പോരെ ഇതിന്?'), ('A', 'A', 'ബില്ലിംഗും സ്റ്റോക്കും ഒരിടത്ത് കൈകാര്യം ചെയ്യാൻ വെബ് ആപ്പ് വേണം.'), ('V', 'wide', 'ബിസിനസ്സ് എവിടെയിരുന്നും നിയന്ത്രിക്കാം.')],
 'വെബ് ആപ്പിലൂടെ\nനിയന്ത്രണം കൈയ്യിലാക്കൂ', topics.CTAS['soft'][0], theme='new',
 cap_ml='ബിസിനസ്സ് ആവശ്യങ്ങൾക്ക് വെബ് ആപ്പ് ഉപയോഗിക്കുന്നത് എങ്ങനെയെന്ന് അറിയാമോ? ഓൺലൈൻ ഷോപ്പ് അല്ലെങ്കിൽ ഇന്റേണൽ സിസ്റ്റം വഴി കാര്യക്ഷമത കൂട്ടാം. നിങ്ങൾ വെബ് ആപ്പ് ഉപയോഗിക്കുന്നുണ്ടോ?',
 cap_en='How web apps help manage stock and billing for your business. Control your operations smoothly from anywhere. Are you using a web app for your store?',
 cap_mg='Web app upayogichu business engane eluppathil nadathaam? Anywhere access split billing manage cheyyaam. Ningal web app use cheyyunundo?')

