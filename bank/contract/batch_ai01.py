# contract: written by a free AI (groq / openai/gpt-oss-20b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd001', 'unpaid_dues', 'A', 'shop', 'കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'സുരേഷേ, കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ബിനൂ, ആദ്യമേ കരാറിൽ നൽകിയ പേയ്\u200cമെന്റ് നിബന്ധനകൾ പരിശോധിക്കൂ.'), ('A', 'A', 'എന്ത് ചെയ്യണം?'), ('V', 'wide', 'ഓർമ്മിപ്പിക്കൽ അയക്കുക, ശേഷം ഡിമാൻഡ് ലെറ്റർ, കരാർ വ്യവസ്ഥകൾ പ്രകാരം.'), ('V', 'V', 'GST ഉൾപ്പെടുന്ന തുക, സമയത്ത് അടച്ചില്ലെങ്കിൽ നോട്ടീസ് ആവശ്യമാണ്.'), ('A', 'wide', 'ഇത് സുഹൃത്തിനെ അയക്കൂ!')],
 'പേയ്\u200cമെന്റ് നിബന്ധനകൾ\nപരിശോധിക്കുക. ഓർമ്മിപ്പിക്കുക.', topics.CTAS['contract'][0], theme='crm',
 cap_ml='കസ്റ്റമർ പൈസ തരുന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും? പേയ്\u200cമെന്റ് നിബന്ധനകൾ പരിശോധിക്കുക. സഹോദരനെ അറിയിക്കൂ. ഇത് സുഹൃത്തിനെ അയക്കൂ!',
 cap_en="What to do if a customer doesn't pay? Check payment terms. Let a brother know. Send this to a friend!",
 cap_mg="Customer doesn't pay? Check payment terms. Tell brother. Send to friend!")

