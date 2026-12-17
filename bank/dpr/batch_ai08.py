# dpr: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd015', 'pmegp_dpr', 'A', 'office', 'വ്യവസായം ആരംഭിക്കുമ്പോൾ പ്രോജക്ട്\nറിപ്പോര്ട്ട് എങ്ങനെ തയ്യാറാക്കാം?', [('A', 'wide', 'രാഹുലേ, വ്യവസായം ആരംഭിക്കുമ്പോൾ പ്രോജക്ട് റിപ്പോര്ട്ട് എങ്ങനെ തയ്യാറാക്കാം?'), ('V', 'V', 'നേഹേ, ആദ്യം നിങ്ങളുടെ ബിസിനസിന്റെ ലക്ഷ്യവും വിപണിയും വ്യക്തമായി രേഖപ്പെടുത്തുക.'), ('A', 'A', 'വിപണിയുടെ വലുപ്പം എങ്ങനെ കണ്ടെത്തും?'), ('V', 'wide', 'മാർക്കറ്റ് റിസർച് റിപ്പോർട്ട്, മത്സരികളുടെ വിശകലനം, ഉപഭോക്തൃ സർവേ എന്നിവ ചേർക്കുക.'), ('V', 'V', 'തെറ്റായ വിൽപ്പന പ്രവചനങ്ങൾ റിജക്ഷൻ ഉണ്ടാക്കാം, അതിനാൽ യഥാർത്ഥ ഡാറ്റ ഉപയോഗിക്കുക.'), ('A', 'wide', 'സഹോദരിക്ക് ഈ വീഡിയോ അയക്കൂ, അവൾ ഷോപ്പ് തുടങ്ങാൻ പോകുന്നു.')],
 'യാഥാർത്ഥ്യ ഡാറ്റ DPR-നെ\nശക്തമാക്കുന്നു\nവിൽപ്പന പ്രവചനങ്ങൾ വിശ്വാസം\nനൽകും', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബിസിനസ് ലൈസൻസ്, GST, FSSAI, trademark, loan, Kerala എല്ലാം ഒരേ രേഖയിൽ ചേർക്കുക. DPR-ൽ യാഥാർത്ഥ്യ ഡാറ്റ ഉൾപ്പെടുത്തണം. എന്താണ് നിങ്ങളുടെ വിൽപ്പന പ്രവചനങ്ങൾ?',
 cap_en='Business licence, GST, FSSAI, trademark, loan, Kerala all in one document. Include realistic data in DPR. What are your sales projections?',
 cap_mg='Business licence, GST, FSSAI, trademark, loan, Kerala ellam oru documentil cheyuka. DPR-il realistic data include cheyuka. Sales projections enthanu?')

