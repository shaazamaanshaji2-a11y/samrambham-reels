# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd040', 'proprietor_pg', 'B', 'office', 'പ്രൊപ്രൈറ്റർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ\nകിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, പ്രൊപ്രൈറ്റർക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടുമോ?'), ('V', 'V', 'നേഹേ, തീർച്ചയായും കിട്ടും, കൃത്യമായ രേഖകൾ വേണം.'), ('A', 'A', 'എന്തൊക്കെ രേഖകളാണ് പ്രധാനമായും വേണ്ടത്?'), ('V', 'wide', 'ഐഡന്റിറ്റി പ്രൂഫും അഡ്രസ്സ് പ്രൂഫും വേണം.'), ('V', 'V', 'കൂടാതെ ബിസിനസ് പ്രൂഫും ബാങ്ക് വിവരങ്ങളും നൽകണം.'), ('A', 'wide', 'ശരി, ഈ രേഖകൾ എല്ലാം ശരിയാക്കി നൽകാം.')],
 'കൃത്യമായ രേഖകൾ നൽകുക\nഅക്കൗണ്ട് വിവരങ്ങൾ ഒരേപോലെ\nവെക്കുക', topics.CTAS['pg'][0], theme='faq',
 cap_ml='പ്രൊപ്രൈറ്റർ ബിസിനസിന് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ലഭിക്കാൻ ആവശ്യമായ രേഖകൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. പാൻ കാർഡും ബാങ്ക് അഡ്രസ്സും ഒരേപോലെ നൽകുക. ഈ വിവരം ഒരു ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check the required documents to get a payment gateway for a proprietorship business in Kerala. Ensure matching names across all records. Send this to a business friend.',
 cap_mg='Proprietorship businessinu payment gateway kittan thevayaya rekakal entokkeyanu. Send this to your business friend.')

duo('pgd041', 'online_seller_pg', 'B', 'shop', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ റിജക്ട്\nആകുന്നത് എന്തുകൊണ്ട്?', [('A', 'wide', 'സുരേഷേ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ റിജക്ട് ആകുന്നത് എന്തുകൊണ്ട്?'), ('V', 'V', 'ബിനൂ, രേഖകളിലെ ചെറിയ വ്യത്യാസങ്ങൾ കാരണം തള്ളാം.'), ('A', 'A', 'എന്ത് വ്യത്യാസമാണ് പ്രശ്നം ആകുന്നത്?'), ('V', 'wide', 'പാനിലും ബാങ്കിലും പേര് വ്യത്യാസമായാൽ കുഴപ്പമാണ്.'), ('V', 'V', 'രജിസ്ട്രേഷനിലെ പേരും ഒരേപോലെ ആയിരിക്കണം.'), ('A', 'wide', 'ഈ പേര് ഒരേപോലെയാണെന്ന് ഉറപ്പുവരുത്താം.')],
 'പേരുകൾ പരിശോധിക്കുക\nഅപേക്ഷ വേഗത്തിൽ\nഅംഗീകരിക്കപ്പെടും', topics.CTAS['pg'][1], theme='crm',
 cap_ml='ഓൺലൈൻ ബിസിനസിന് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ എന്തുകൊണ്ട് തള്ളപ്പെടുന്നു എന്ന് അറിയാമോ? പാൻ കാർഡും ബാങ്ക് അക്കൗണ്ടും തമ്മിൽ പേരുകൾ ഒത്തുപോകാത്തതാണ് പ്രധാന കാരണം. പുതിയ ബിസിനസ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Why do payment gateway applications get rejected for online sellers in Kerala? Mismatch in names across documents causes delays. Send this to your friend starting a new shop.',
 cap_mg='Online sellerkku payment gateway application reject avanathu enthu kondu? Send this to your friend starting a new shop.')

duo('pgt042', 'new_company_pg', 'A', 'teashop', '3 കാര്യം: പേയ്മെന്റ് ഗേറ്റ്\u200cവേ\nലഭിക്കാൻ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ലഭിക്കാൻ'), ('V', 'V', 'അനൂ, ആദ്യം ബിസിനസ് നാമത്തിൽ ബാങ്ക് അക്കൗണ്ട് വേണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'കൃത്യമായ ഐഡന്റിറ്റി പ്രൂഫ് സമർപ്പിക്കണം.'), ('V', 'V', 'മൂന്നാമതായി പാനും രജിസ്ട്രേഷനും ഒരേ പേരിലാക്കണം.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചു തുടങ്ങാം.')],
 'മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക\nഎളുപ്പത്തിൽ ഗേറ്റ്\u200cവേ നേടാം', topics.CTAS['pg'][0], theme='tip',
 cap_ml='കമ്പനി രജിസ്ട്രേഷന് ശേഷം പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ബാങ്ക് അക്കൗണ്ടും രേഖകളും കൃത്യമായി സൂക്ഷിക്കുക. ഈ വിവരം പുതിയ സംരംഭകനായ ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things to keep in mind while applying for a payment gateway for your company in Kerala. Keep bank details and documents ready. Send this to your entrepreneur friend.',
 cap_mg='Payment gateway edukkanumbol sredhikkenda moonu karyangal. Send this to your entrepreneur friend.')

