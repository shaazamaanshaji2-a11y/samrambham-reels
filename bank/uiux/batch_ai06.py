# uiux: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('uxd025', 'app_owner', 'A', 'canteen', 'ആപ്പ് ഡിസൈൻ ചെയ്യുമ്പോൾ ഈ അബദ്ധം വേണ്ട', [('A', 'wide', 'അമലേ, എല്ലാ വിവരങ്ങളും ഒരു പേജിൽ വെക്കരുത്.'), ('V', 'V', 'ആതിരേ, ബട്ടണുകൾ ചെറുതായാൽ ആരും ഞെക്കില്ല.'), ('A', 'A', 'വായിക്കാൻ ബുദ്ധിമുട്ടുള്ള ഫോണ്ട് വേണ്ട.'), ('V', 'wide', 'ലളിതമായ ഡിസൈൻ ശീലമാക്കൂ എപ്പോഴും.')],
 'കൂട്ടുകാർക്ക് അയച്ചു\nനൽകൂ ഈ വിവരം.', topics.CTAS['uiux'][0], theme='new',
 cap_ml='പുതിയ ആപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ ആ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. അവർക്ക് ഇത് ഉപകാരപ്പെടും.',
 cap_en='Send this video to your friend who is starting a new app. This will be helpful for them.',
 cap_mg='Puthiya app thudangunna ningalude aa suhruthinu ee video ayachu kodukku. Avarukku ithu upakarappadum.')

