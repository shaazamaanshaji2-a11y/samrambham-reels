# crm: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('crd001', 'service_business', 'B', 'office', 'എക്സൽ ഇല ലീഡ്സ്: എന്താണു പ്രശ്നം?', [('A', 'wide', 'രാഹുലേ, എക്സൽ ഇല ഫോൺ നമ്പറുകൾ മാത്രമേ ഉള്ളൂ.'), ('V', 'V', 'നേഹേ, അടുത്തെപ്പോൾ ആ നമ്പർ ആരുണ്ടെന്ന് മറന്നുപോകും.'), ('A', 'A', 'CRM ഇല സ്റ്റാറ്റസ്, ഫോളോ അപ്പ് ഡേറ്റ് ക്ലിയർ ആയി കാണാം.'), ('V', 'wide', 'മറക്കൽ എന്ന് ഉറപ്പാക്കാൻ സിസ്റ്റം വേണം.')],
 'ഡാറ്റാ മറക്കരുത്.\nസിസ്റ്റം ഉപയോഗിക്കൂ.', topics.CTAS['crm'][0], theme='faq',
 cap_ml='ബിസിനസ്സിലെ എല്ലാ എൻക്വയറിയും ഒരിടത്ത് സൂക്ഷിക്കണം. CRM സിസ്റ്റം ഉപയോഗിച്ച് ഫോളോ അപ്പ് മറക്കില്ല. നിങ്ങളുടെ ബിസിനസ്സിലും ഇത് വേണോ?',
 cap_en='Keep all business enquiries in one place. A CRM system ensures you never miss a follow-up. Do you need this for your business?',
 cap_mg='Business-il eella enquiry-um oru sthalathu. CRM system use cheyyum poyil follow-up marakkilla. Nee njan de business-ilum ee venuma?')

duo('crd002', 'sales_team', 'A', 'office', 'സ്റ്റാഫ് മാറുമ്പോൾ ലീഡ്സ് എവിടെ?', [('A', 'wide', 'രാഹുലേ, ഒരാൾ സ്റ്റാഫ് ജോബ് വിട്ടാൽ ലീഡ്സ് പോകും.'), ('V', 'V', 'നേഹേ, അത് എങ്ങനെ സംഭവിക്കും?'), ('A', 'A', 'CRM ഇല എല്ലാ നോട്ടും ഒരിടത്ത് സേവ് ചെയ്യും.'), ('V', 'wide', 'പേഴ്സണൽ ഫോണിൽ അല്ല, സിസ്റ്റത്തിൽ സേവ് ചെയ്യൂ.')],
 'പേഴ്സണൽ ഫോൺ അല്ല.\nസിസ്റ്റം സേഫ്.', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സ്റ്റാഫ് മാറുമ്പോൾ ലീഡ്സ് നഷ്ടപ്പെടാതിരിക്കാൻ CRM വേണം. എല്ലാ കസ്റ്റമർ ഡാറ്റയും ഒരിടത്ത് സേവ് ചെയ്യണം. നിങ്ങളുടെ ടീമിലും ഇത് വേണോ?',
 cap_en='Use a CRM to save leads when staff change. Store all customer data in one place. Do you need this for your team?',
 cap_mg='Staff marum poyil leads nashtappadikkain CRM venum. Eella customer data-um oru sthalathu save cheyyanam. Nee njan de team-ilum ee venuma?')

duo('crd005', 'education_agent', 'B', 'classroom', 'സ്റ്റുഡന്റ്സ് ഫോൺ നമ്പർ മറന്നോ?', [('A', 'wide', 'ആദർശേ, പലർക്കും സ്റ്റുഡന്റ് ഡാറ്റ മറന്നുപോകും.'), ('V', 'V', 'നിമ്മീ, അത് എങ്ങനെ സംഭവിക്കും?'), ('A', 'A', 'CRM ഇല സ്റ്റാറ്റസ്, നോട്ട്സ് ക്ലിയർ ആയി സേവ് ചെയ്യും.'), ('V', 'wide', 'ഓരോ സ്റ്റുഡന്റും ഓർമ്മിക്കാൻ സിസ്റ്റം വേണം.')],
 'സ്റ്റുഡന്റ് ഡാറ്റ.\nസിസ്റ്റം സേഫ്.', topics.CTAS['crm'][0], theme='crm',
 cap_ml='സ്റ്റുഡന്റ് ഡാറ്റ മറക്കരുത്. CRM സിസ്റ്റം എല്ലാ വിവരങ്ങളും ഒരിടത്ത് സേവ് ചെയ്യും. നിങ്ങളുടെ ബിസിനസ്സിലും ഇത് വേണോ?',
 cap_en="Don't forget student data. A CRM system saves all details in one place. Do you need this for your business?",
 cap_mg='Student data marakkaru. CRM system eella vivarangalum oru sthalathu save cheyyum. Nee njan de business-ilum ee venuma?')

duo('crt007', 'sales_team', 'B', 'office', '3 കാര്യം: CRM തിരഞ്ഞെടുക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, 1. എളുപ്പത്തിൽ ഉപയോഗിക്കാനാകണോ.\n2. ഡാറ്റ സേഫ് ആണോ.\n3. സപ്പോർട്ട് ലഭിക്കുമോ.'), ('V', 'V', 'നേഹേ, എന്താണ് പ്രധാനം?'), ('A', 'A', 'നിങ്ങളുടെ ബിസിനസ്സിന് അനുസരിച്ച് തിരഞ്ഞെടുക്കുക.'), ('V', 'wide', 'ആവശ്യങ്ങൾ ക്ലിയർ ആയി ചോദിക്കുക.')],
 'ആവശ്യങ്ങൾ ക്ലിയർ.\nതിരഞ്ഞെടുക്കുക.', topics.CTAS['crm'][0], theme='tip',
 cap_ml='CRM തിരഞ്ഞെടുക്കുമ്പോൾ 3 കാര്യം നോക്കുക: ഉപയോഗ സൗകര്യം, ഡാറ്റ സുരക്ഷ, സപ്പോർട്ട്. നിങ്ങളുടെ ബിസിനസ്സിന് അനുസരിച്ച് തിരഞ്ഞെടുക്കുക. നിങ്ങളുടെ ബിസിനസ്സിലും ഇത് വേണോ?',
 cap_en='When choosing a CRM, check 3 things: ease of use, data security, and support. Choose based on your business needs. Do you need this for your business?',
 cap_mg='CRM thiranjedukkumpole 3 karyam nokkun: upayoga saukaryam, data security, support. Nee njan de business ke anusari chethe thiranjeduk. Nee njan de business-ilum ee venuma?')

