# dpr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd019', 'pmegp_dpr', 'A', 'office', 'പിഎംഇജിപി ലോണിന് ഡിപിആർ പ്രോജക്ട്\nറിപ്പോർട്ട് വേണോ?', [('A', 'wide', 'രാഹുലേ, പിഎംഇജിപി ലോണിന് അപേക്ഷിക്കുമ്പോൾ ഡിപിആർ വേണമെന്നു പറയുന്നത് സത്യമാണോ?'), ('V', 'V', 'നേഹേ, അതെ, പദ്ധതി തുക, യന്ത്രങ്ങളുടെ ചെലവ്, ലാഭപ്രതീക്ഷ എന്നിവ വ്യക്തമാക്കുന്ന റിപ്പോർട്ട് വേണം.'), ('A', 'A', 'ബാങ്കുകൾ ഇത് നിർബന്ധമായും പരിശോധിക്കുമോ?'), ('V', 'wide', 'അതെ, നമ്മൾ സ്വന്തമായി ഇറക്കുന്ന തുകയും തിരിച്ചടവ് ശേഷിയും ഇതിലൂടെയാണ് ബാങ്ക് നോക്കുന്നത്.'), ('V', 'V', 'അതുപോലെ കണക്കുകൾ യാഥാർത്ഥ്യത്തിന് നിരക്കാത്തതാണെങ്കിൽ അപേക്ഷ തള്ളാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'എന്നാൽ ഇത് കൃത്യമായി തയാറാക്കി നൽകാം.')],
 'കൃത്യമായ പ്രോജക്ട് റിപ്പോർട്ട്\nലോൺ നടപടികൾ എളുപ്പമാക്കും', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='പിഎംഇജിപി ബാങ്ക് ലോൺ അപേക്ഷകൾക്ക് കൃത്യമായ പ്രോജക്ട് റിപ്പോർട്ട് തയാറാക്കേണ്ടതുണ്ട്. ചെലവുകളും പ്രതീക്ഷിക്കുന്ന വരുമാനവും ബാങ്ക് പരിശോധിക്കും. സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാർക്ക് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='A detailed project report is required for PMEGP loan applications. Banks verify project costs and projected revenue. Share this with friends starting a business.',
 cap_mg='PMEGP bank loan apekshakalkk krithyamaya project report thayarakkendathund. Chelavukalum pratheekshikkunna varumanavum bank parishodikkum. Samrambham thudangunna koottukarkk ithu share cheyyu.')

duo('dpd020', 'term_loan', 'A', 'cafe', 'പ്രോജക്ട് റിപ്പോർട്ട് ബാങ്ക് റിജക്ട്\nചെയ്യാൻ എന്താണ് കാരണം?', [('A', 'wide', 'റോഷാ, ഞാൻ കൊടുത്ത പ്രോജക്ട് റിപ്പോർട്ട് ബാങ്കിൽ നിന്ന് മാറ്റിവെക്കാൻ പറഞ്ഞു, എന്താകും കാരണം?'), ('V', 'V', 'ആൽവിനേ, വരുമാനവും വിൽപ്പനയും അമിതമായി കൂട്ടിക്കാണിച്ചാൽ ബാങ്ക് റിപ്പോർട്ട് തള്ളാറുണ്ട്.'), ('A', 'A', 'കണക്കുകൾ മാത്രം നോക്കിയാണോ അവർ ഇത് തീരുമാനിക്കുന്നത്?'), ('V', 'wide', 'ഡിഎസ്\u200cസിആർ അഥവാ വായ്പ തിരിച്ചടയ്ക്കാനുള്ള ശേഷി ഉണ്ടോ എന്നാണ് ബാങ്ക് പ്രധാനമായും നോക്കുന്നത്.'), ('V', 'V', 'ഓരോ ബാങ്കിനും സ്കീമുകൾക്കും അനുസരിച്ച് അവരുടെ ചെക്ക്\u200cലിസ്റ്റ് വ്യത്യാസപ്പെടാം.'), ('A', 'wide', 'കണക്കുകൾ യാഥാർത്ഥ്യത്തിന് അനുസരിച്ച് തിരുത്തി നൽകാം.')],
 'നിങ്ങളുടെ ബാങ്ക് ലോൺ\nവിവരങ്ങൾക്ക്\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['dpr'][0], theme='crm',
 cap_ml='ബാങ്ക് ലോൺ ലഭിക്കാൻ പ്രോജക്ട് റിപ്പോർട്ടിലെ കണക്കുകൾ യാഥാർത്ഥ്യത്തോട് അടുത്തതായിരിക്കണം. അമിത വരുമാനം കാണിച്ചാൽ അപേക്ഷ നിരസിക്കപ്പെടാം. ബാങ്ക് ലോണിന് ശ്രമിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Project report figures must be realistic for bank loan approval. Inflated sales projections may lead to rejection. Send this to a friend applying for a bank loan.',
 cap_mg='Bank loan labhikkan project reportile kanakkukal yatharthyathod aduthathaayirikkanam. Amitha varumanam kaanichal apeksha nirasikkappadam. Bank loanu shramikkunna suhruthinn ithu ayachu kodukkoo.')
