# shop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('spd049', 'spices_export', 'B', 'office', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ\nഎന്താണെന്ന് അറിയാമോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ സൈറ്റിൽ നിന്ന് സാധനം വാങ്ങുന്നവർ എങ്ങനെ പൈസ അയക്കും?'), ('V', 'V', 'നേഹേ, അതിനാണ് പെയ്മെന്റ് ഗേറ്റ്\u200cവേ, ഇത് ബാങ്കിനും സൈറ്റിനും ഇടയിലുള്ള പാലമാണ്.'), ('A', 'A', 'ഇത് തുടങ്ങാൻ കെ.വൈ.സി രേഖകൾ നിർബന്ധമാണോ?'), ('V', 'wide', 'അതെ, ഓരോ ഇടപാടിനും ചെറിയൊരു തുക അവർ ഈടാക്കും, അത് ഓരോ പ്ലാറ്റ്ഫോമിലും മാറും.')],
 'സുരക്ഷിതമായ പെയ്മെന്റ്\nബിസിനസ് വിശ്വാസ്യത കൂട്ടും.', topics.CTAS['shop'][0], theme='new',
 cap_ml='ഓൺലൈൻ ബിസിനസ് തുടങ്ങുന്നവർക്ക് പെയ്മെന്റ് ഗേറ്റ്\u200cവേയെ കുറിച്ച് അറിയാം. യുപിഐ വഴിയും കാർഡ് വഴിയും പണം വാങ്ങാൻ ഇത് എങ്ങനെ സെറ്റ് ചെയ്യാം? കെ.വൈ.സി രേഖകൾ ശ്രദ്ധിക്കുക.',
 cap_en='Understand how payment gateways work for your online shop. Learn about the KYC process and transaction fees before choosing a provider in Kerala. Do you have a gateway yet?',
 cap_mg='Payment gateway enthanu? Online shop vazhi panam sweekarikkan enthu cheyanam ennu manassilaaku. KYC documents ready aano?')

duo('spd051', 'nri_seller', 'B', 'gulfoffice', 'ഗൾഫിലിരുന്ന് നാട്ടിൽ\nബിസിനസ് തുടങ്ങാമോ?', [('A', 'wide', 'ആസിഫേ, ഞാൻ ഇവിടെയാണ്, നാട്ടിൽ ഒരു ഓൺലൈൻ ഷോപ്പ് തുടങ്ങിയാൽ എങ്ങനെ നോക്കി നടത്തും?'), ('V', 'V', 'ഷഹാനേ, മൊബൈൽ ആപ്പ് വഴിയോ വെബ്സൈറ്റ് വഴിയോ ലോകത്ത് എവിടെയിരുന്നും സ്റ്റോക്ക് നിയന്ത്രിക്കാം.'), ('A', 'A', 'ഓർഡർ വരുമ്പോൾ പാക്ക് ചെയ്യാൻ നാട്ടിൽ ഒരാൾ ഉണ്ടെങ്കിൽ മതിയല്ലേ?'), ('V', 'wide', 'അതെ, ബാക്കി കാര്യങ്ങളെല്ലാം ഓട്ടോമാറ്റിക് ആയി സിസ്റ്റം നോക്കിക്കോളും.')],
 'ഈ വീഡിയോ നാട്ടിൽ ഷോപ്പ്\nതുടങ്ങുന്ന പ്രവാസിക്കായി അയക്കൂ.', topics.CTAS['shop'][0], theme='crm',
 cap_ml='പ്രവാസികൾക്ക് നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ ഓൺലൈൻ ഷോപ്പുകൾ എങ്ങനെ സഹായിക്കും? ദൂരത്തിരുന്നു കൊണ്ട് സ്റ്റോക്കും ഓർഡറുകളും നിയന്ത്രിക്കാൻ ഡിജിറ്റൽ സംവിധാനങ്ങൾ ഉപയോഗിക്കൂ. ഇത് നിങ്ങളുടെ പ്രവാസി സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Start a business in Kerala while staying abroad. Learn how online shops help NRIs manage stock and orders remotely from anywhere in the world. Send this to your NRI friend.',
 cap_mg='Gulfilirunnu nattil business thudangan pattumo? Online shop vazhi stockum ordersum manage cheyyanulla vazhikali nokku. Ee video nattil shop thudangan ulla friendinu ayachu kodukku.')

duo('spd052', 'boutique', 'A', 'classroom', 'സ്വന്തം വെബ്സൈറ്റോ\nമാർക്കറ്റ് പ്ലേസോ നല്ലത്?', [('A', 'wide', 'ആദർശേ, ആമസോൺ പോലുള്ള വലിയ സൈറ്റുകളിൽ വിൽക്കുന്നതാണോ അതോ സ്വന്തം സൈറ്റ് വേണോ?'), ('V', 'V', 'നിമ്മീ, മറ്റുള്ളവരുടെ സൈറ്റിൽ അവർ പറയുന്ന കമ്മീഷൻ നൽകണം, നിയമങ്ങളും അവർ തീരുമാനിക്കും.'), ('A', 'A', 'സ്വന്തം സൈറ്റിൽ ലാഭം മുഴുവൻ നമുക്ക് കിട്ടുമല്ലേ?'), ('V', 'wide', 'അതെ, സ്വന്തം ബ്രാൻഡ് വളർത്താനും കസ്റ്റമർമാരെ നേരിട്ട് അറിയാനും അതാണ് നല്ലത്.')],
 'നിങ്ങളുടെ ബ്രാൻഡ്\nനിങ്ങളുടെ നിയമങ്ങൾ.', topics.CTAS['shop'][0], theme='new',
 cap_ml='സ്വന്തം വെബ്സൈറ്റ് വേണോ അതോ മാർക്കറ്റ് പ്ലേസ് മതിയോ? ബിസിനസ് ലാഭകരമാക്കാൻ ഓരോന്നിന്റെയും ഗുണദോഷങ്ങൾ അറിഞ്ഞിരിക്കണം. നിങ്ങളുടെ തീരുമാനം എന്താണ്?',
 cap_en='Own website vs marketplace: which is better for your brand in Kerala? Understand the difference in commissions and customer ownership before you start. Which one do you prefer?',
 cap_mg='Swantham website aano Amazon/Flipkart aano nallathu? Commissionum brand controlum engane varum ennu ee video kandu manassilaaku. Ningalude abhiprayam parayu?')
