# hire: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hrd044', 'shop_staff', 'A', 'teashop', 'കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ്\nലെറ്റർ വേണോ?', [('A', 'wide', 'വിഷ്ണൂ, ചെറിയ കടയിലെ സ്റ്റാഫിന് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കണോ?'), ('V', 'V', 'അനൂ, തീർച്ചയായും, ലേബർ കോഡ് അനുസരിച്ച് അത് നിർബന്ധമാണ്.'), ('A', 'A', 'എല്ലാ ജീവനക്കാർക്കും ഇത് നൽകേണ്ടതുണ്ടോ?'), ('V', 'wide', 'അതെ, ജോലിക്ക് എടുക്കുന്ന എല്ലാവർക്കും ഇത് നൽകണം.'), ('V', 'V', 'എഴുത്തുപൂർവ്വമായ നിയമനവും പ്രൊബേഷനും പാലിക്കേണ്ടതുണ്ട്.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കാം.')],
 'കടയിലെ സ്റ്റാഫിനും വേണം\nഈ നിയമന രേഖ', topics.CTAS['hire'][0], theme='crm',
 cap_ml='കടകളിലെയും സ്ഥാപനങ്ങളിലെയും ജീവനക്കാർക്ക് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകേണ്ടതിന്റെ പ്രാധാന്യം. കട നടത്തുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Why appointment letters are necessary for shop staff. Send this to a friend starting a shop.',
 cap_mg='Kadalekalile jeevanakkarku appointment letter nalkendathinte pradhanyam. Kada nadathunna koottukarku ayachukodukku.')

