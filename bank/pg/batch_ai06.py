# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgt014', 'new_company_pg', 'B', 'teashop', '3 കാര്യം: പേയ്മെന്റ് ഗേറ്റ്\u200cവേ\nലഭിക്കാൻ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ലഭിക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'അനൂ, ഒന്ന്, ബിസിനസ് പേരിൽ തന്നെ ബാങ്ക് അക്കൗണ്ട് വേണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ് പറയാനുള്ളത്?'), ('V', 'wide', 'രണ്ട്, എല്ലാ രേഖകളിലും ഒരേ പേര് തന്നെ വരണം.'), ('V', 'V', 'മൂന്ന്, കെവൈസി പരിശോധന പൂർത്തിയാക്കണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ അറിഞ്ഞത് വളരെ ഉപകാരമായി.')],
 'കൃത്യമായ രേഖകൾ ഉണ്ടെങ്കിൽ\nനടപടിക്രമങ്ങൾ എളുപ്പമാകും.', topics.CTAS['pg'][0], theme='tip',
 cap_ml='ബിസിനസിനായി പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാൻ വീഡിയോ കാണുക.',
 cap_en='Watch the video to know three important things to keep in mind while getting a payment gateway for your business in Kerala.',
 cap_mg='Business-inayi payment gateway edukkumbol arinjirikkenda moonu pradhana karyangal enthennanu ariyan video kanuka.')

