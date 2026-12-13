# care: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dmd040', 'email_problem', 'A', 'shop', 'ബിസിനസ് ഇമെയിൽ എന്തിന് ആവശ്യമാണ്?', [('A', 'wide', 'സുരേഷേ, സ്വകാര്യ മെയിൽ പോലെയല്ല ബിസിനസ് മെയിൽ.'), ('V', 'V', 'ബിനൂ, അതുകൊണ്ട് എന്താണ് പ്രത്യേകത?'), ('A', 'A', 'സ്ഥാപനത്തിന്റെ പേരിൽ മെയിൽ വിലാസം ഉണ്ടാകുന്നത് വിശ്വാസ്യത കൂട്ടും.'), ('V', 'wide', 'കസ്റ്റമേഴ്സ് കൂടുതൽ വിശ്വാസം നൽകും.')],
 'വ്യക്തിഗത മെയിൽ മാറ്റി\nബിസിനസ് മെയിൽ ഉപയോഗിക്കൂ.', topics.CTAS['care'][0], theme='new',
 cap_ml='സ്വകാര്യ മെയിലുകൾക്ക് പകരം സ്വന്തം പേരിലുള്ള ബിസിനസ് മെയിൽ ഉപയോഗിക്കുന്നത് നല്ലതാണ്. കസ്റ്റമേഴ്സിന് വിശ്വാസ്യത കൂടും.',
 cap_en='Using a business email adds trust with customers compared to personal emails.',
 cap_mg='Personal mail-inu pakaram business mail use cheyyunathu nallathaanu. Customers-nu viswasam koodum.')
