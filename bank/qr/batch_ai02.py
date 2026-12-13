# qr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qrd008', 'cafe', 'B', 'cafe', 'ക്യൂആർ വഴി നേരെ വാട്സ്ആപ്പ് ഓർഡർ', [('A', 'wide', 'റോഷാ, ക്യൂആർ സ്കാൻ ചെയ്താൽ കസ്റ്റമർക്ക് എങ്ങനെ ഓർഡർ ചെയ്യാം?'), ('V', 'V', 'ആൽവിനേ, ക്യൂആർ ലിങ്ക് വഴി നേരെ വാട്സ്ആപ്പിലേക്ക് മെസ്സേജ് വരും.'), ('A', 'A', 'വരുന്ന ഓർഡറുകൾ കൃത്യമായി ട്രാക്ക് ചെയ്യാൻ പറ്റുമോ?'), ('V', 'wide', 'കസ്റ്റമറുടെ ഓർഡർ ലിസ്റ്റ് ഡീറ്റെയിൽസ് ആയി മെസ്സേജിൽ കിട്ടും.')],
 'ക്യൂആർ വഴി ഓർഡറുകൾ\nനേരെ വാട്സ്ആപ്പിൽ എത്തും', topics.CTAS['qr'][0], theme='faq',
 cap_ml='കഫേകളിൽ ക്യൂആർ മെനു വഴി വാട്സ്ആപ്പിലേക്ക് നേരിട്ട് ഓർഡറുകൾ ലഭിക്കും. ഇത് ഓർഡർ എടുക്കുന്നത് എളുപ്പമാക്കുന്നു. നിങ്ങളുടെ ബിസിനസിൽ ഇത് ചെയ്യേണ്ടേ?',
 cap_en='QR menus in cafes allow customers to send orders directly to WhatsApp. This simplifies the ordering process. Interested in setting this up?',
 cap_mg='Cafe-kalil QR menu vazhi WhatsApp-ilekk direct order ethum. Idh order edukkan eluppamaakkunnu. Ningalude business-il idh veno?')

duo('qrt010', 'restaurant', 'A', 'office', '3 കാര്യം: ക്യൂആർ മെനു ഉണ്ടാക്കും മുൻപ്', [('A', 'wide', 'രാഹുലേ, ക്യൂആർ മെനു ചെയ്യുന്നതിന് മുൻപ് എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹേ, ആദ്യം പ്രോഡക്ട് ലിസ്റ്റും വാട്സ്ആപ്പ് നമ്പറും റെഡിയാക്കണം.'), ('A', 'A', 'ഹോസ്റ്റിംഗ് ആവശ്യങ്ങൾ ഉണ്ടോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'ആവശ്യമായ ഫീച്ചറുകൾ കൃത്യമായി ചോദിച്ച് മനസ്സിലാക്കുക.')],
 'വ്യക്തമായ പ്ലാനോടെ\nക്യൂആർ മെനു ചെയ്യാം', topics.CTAS['qr'][0], theme='tip',
 cap_ml='ക്യൂആർ മെനു സിസ്റ്റം സെറ്റ് ചെയ്യുന്നതിന് മുൻപ് പ്രോഡക്ട് ലിസ്റ്റും ഹോസ്റ്റിംഗ് വിവരങ്ങളും മനസ്സിലാക്കണം. ആവശ്യങ്ങൾ അനുസരിച്ച് മാറ്റങ്ങൾ വരും. നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en='Before setting up a QR menu, prepare your product list and understand hosting needs. Features vary by project. Do you have any questions?',
 cap_mg='QR menu cheyyumnpu product list-um hosting details-um manassilaakkanam. Requirement anusarich maattom varum. Chodhikkanaam?')

