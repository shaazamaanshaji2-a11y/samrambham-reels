# pg: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd009', 'new_company_pg', 'B', 'cafe', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ\nഎന്തുകൊണ്ട് തള്ളുന്നു?', [('A', 'wide', 'റോഷാ, ഞാൻ പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡിനായി ഗേറ്റ്\u200cവേ കൊടുത്തപ്പോൾ റിജക്ട് ആയി.'), ('V', 'V', 'ആൽവിനേ, കമ്പനി പാനും ബോർഡ് റെസല്യൂഷനും അപ്\u200cലോഡ് ചെയ്തിരുന്നോ?'), ('A', 'A', 'പാൻ കൊടുത്തു, മറ്റുള്ളവ വിട്ടുപോയി.'), ('V', 'wide', 'ഡയറക്ടർമാരുടെ ബോർഡ് റെസല്യൂഷനും കെവൈസിയും കൃത്യമായി വേണം.'), ('V', 'V', 'പത്തു ശതമാനത്തിൽ കൂടുതൽ ഷെയറുള്ളവരുടെ വിവരങ്ങളും കൊടുക്കണം.'), ('A', 'wide', 'എല്ലാ രേഖകളും ഒന്നിച്ചു വെച്ച് വീണ്ടും അപ്\u200cലോഡ് ചെയ്യാം.')],
 'രേഖകൾ കൃത്യമാക്കൂ\nതടസ്സമില്ലാതെ ഗേറ്റ്\u200cവേ\nസ്വന്തമാക്കൂ', topics.CTAS['pg'][0], theme='new',
 cap_ml='പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ നിരസിക്കപ്പെടാൻ പ്രധാന കാരണം രേഖകളിലെ കുറവുകളാണ്. ബോർഡ് റെസല്യൂഷൻ അടക്കമുള്ള പേപ്പറുകൾ കൃത്യമായി സമർപ്പിക്കണം. നിങ്ങളുടെ സംശയങ്ങൾ ഇവിടെ ചോദിക്കൂ?',
 cap_en='Rejections in payment gateway applications for Private Limited companies usually happen due to missing documents. Board resolution and director KYC are mandatory. Have questions regarding gateway onboarding?',
 cap_mg='Puthiya Pvt Ltd company kku payment gateway application reject aakan pradhana karanam kura documentukalaanu. Board resolution, director KYC ellam karamayi venam. Ningalkkulla doubtukal chodikkoo?')
