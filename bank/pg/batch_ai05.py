# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgt012', 'new_company_pg', 'A', 'home', '3 കാര്യം: പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ\nഎന്ത് വേണം', [('A', 'wide', 'അരുണേ, പുതിയ കമ്പനിക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'സ്നേഹേ, കെവൈസി പരിശോധനയാണ് ഇതിൽ ഏറ്റവും പ്രധാനം.'), ('A', 'A', 'കെവൈസിക്ക് എന്തൊക്കെയാണ് പ്രധാനമായും വേണ്ടത്?'), ('V', 'wide', 'കമ്പനി പാൻ, ഇൻകോർപ്പറേഷൻ രേഖകൾ, എംഒഎ, എഒഎ എന്നിവ വേണം.'), ('V', 'V', 'പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഓഹരിയുള്ള ഉടമകളുടെ വിവരങ്ങളും നൽകണം.'), ('A', 'wide', 'രേഖകൾ എല്ലാം കൃത്യമായി തന്നെ തയ്യാറാക്കി വെക്കാം.')],
 'കെവൈസി രേഖകൾ\nകൃത്യമായി സൂക്ഷിക്കുക', topics.CTAS['pg'][1], theme='tip',
 cap_ml='പുതിയ കമ്പനികൾ പേയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്കായി അപേക്ഷിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. കെവൈസി രേഖകൾ കൃത്യമായി നൽകുക. ഈ വിവരം പുതിയ കമ്പനി തുടങ്ങുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things to keep in mind when new companies apply for a payment gateway. Submit KYC documents correctly. Send this to friends starting new companies.',
 cap_mg='Puthiya company-kal payment gateway-kkayi apekshikkumbol shraddhikkenda pradhana karyangal. KYC രേഖകൾ kuthyamayi nalkuka. Ee vivaram puthiya company thudangunna koottukarkku ayachu kodukkoo.')

