# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmt017', 'd2c_brand', 'A', 'teashop', '3 കാര്യം: ട്രേഡ്മാർക്ക് എതിർപ്പ്\nവന്നാൽ', [('A', 'wide', 'വിഷ്ണൂ, നമ്മുടെ ബ്രാൻഡ് പേരിന് ഒബ്ജക്ഷൻ വന്നാൽ എന്ത് ചെയ്യണം?'), ('V', 'V', 'അനൂ, 3 കാര്യം ശ്രദ്ധിക്കുക. ആദ്യമായി നോട്ടീസ് കിട്ടിയാൽ സമയം നോക്കുക.'), ('A', 'A', 'എത്ര ദിവസത്തിനകം മറുപടി നൽകണം?'), ('V', 'wide', 'മുപ്പത് ദിവസത്തിനകം കൃത്യമായ മറുപടി ഫയൽ ചെയ്യണം.'), ('V', 'V', 'നാല് മാസത്തിനുള്ളിൽ ജേർണൽ പബ്ലിക്കേഷനും വരാം.'), ('A', 'wide', 'ഇക്കാര്യങ്ങൾ ഇനി കൃത്യമായി ശ്രദ്ധിക്കാം.')],
 'സമയബന്ധിതമായി മറുപടി നൽകുക\nവലിയ നഷ്ടം ഒഴിവാക്കാം', topics.CTAS['tm'][0], theme='tip',
 cap_ml='ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്നാൽ ചെയ്യേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What to do if you receive a trademark objection. Send this to your business partner.',
 cap_mg='Trademark objection vannal cheyyenda karyangal enthenkilum? Ee vivaram business cheyyunna koottukaranu ayachu kodukku.')

