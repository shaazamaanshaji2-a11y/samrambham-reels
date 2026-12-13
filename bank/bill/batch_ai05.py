# bill: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bld022', 'service_business', 'B', 'cafe', 'ആർ പേ ചെയ്തു?\nആർ ചെയ്തില്ല?\nഎങ്ങനെ അറിയും?', [('A', 'wide', 'റോഷാ, ബിൽ അയച്ചു, പണം വന്നോ എന്ന് ഓർമ്മയില്ല.'), ('V', 'V', 'ആൽവിനേ, എന്താണ് പ്ലാൻ?'), ('A', 'A', 'ഓട്ടോമാറ്റിക് റീസിയപ്റ്റ് സിസ്റ്റം ഉപയോഗിക്കുക.'), ('V', 'wide', 'പേമെന്റ് സ്റ്റാറ്റസ് ഓട്ടോമേറ്റിക് ആയി.')],
 'ഓർമ്മ\nവേണ്ട', topics.CTAS['bill'][0], theme='new',
 cap_ml='പേയ്മെന്റ് ട്രാക്കിംഗ് എങ്ങനെ? ഓട്ടോമാറ്റിക് റീസിയപ്റ്റ് എങ്ങനെ? ഒരു നിർദ്ദേശം. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇത് ഉണ്ടോ?',
 cap_en='How to track payments? How to do automatic receipts? A tip. Do you have this in your business?',
 cap_mg='Payment tracking engane? Automatic receipt engane? Oru nirndesham. Nee business-il ithu undao?')

duo('bld024', 'shop_owner', 'A', 'teashop', 'ബില്ലിൽ GST\nഎടുക്കേണ്ടേ?', [('A', 'wide', 'വിഷ്ണൂ, എന്റെ ബിസിനസ്സിൽ GST ചേരുമോ എന്ന് അറിയില്ല.'), ('V', 'V', 'അനൂ, എങ്ങനെ അറിയും?'), ('A', 'A', 'തിരഞ്ഞെടുപ്പ് അടിസ്ഥാനമാക്കി നിർദ്ദിഷ്ഠമായ ചോദ്യങ്ങൾ ചോദിക്കുക.'), ('V', 'wide', 'ശരിയായ ഉത്തരം ലഭിക്കും.')],
 'ചോദിക്കൂ\nശരിയായത്', topics.CTAS['bill'][0], theme='faq',
 cap_ml='GST ചേരുമോ എന്ന് അറിയാൻ എങ്ങനെ ചോദിക്കണം? ഒരു റീൽ. നിങ്ങളുടെ ബിസിനസ്സിൽ GST ഉണ്ടോ?',
 cap_en='How to ask if GST applies? A reel. Do you have GST in your business?',
 cap_mg='GST cherumo enna ariyan engane chodikkam? Oru reel. Nee business-il GST undao?')

