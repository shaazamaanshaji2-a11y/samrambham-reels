# dash: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dbd020', 'restaurant', 'B', 'teashop', 'കടയിലെ ഓർഡർ ഡാഷ്ബോർഡിൽ എങ്ങനെ വരും?', [('A', 'wide', 'വിഷ്ണൂ, കസ്റ്റമർ ഓർഡർ ചെയ്തപ്പോൾ ക്യാഷ്\u200cറിയിൽ മാത്രമാണ് ഡാറ്റ.'), ('V', 'V', 'അനൂ, അത് സ്വയം ഡാഷ്ബോർഡിലേക്ക് പോകരുത് എന്ന് ചോദിക്കുന്നു.'), ('A', 'A', 'സോഫ്റ്റ്\u200cവെയർ കണക്റ്റ് ചെയ്താൽ ഡാറ്റ സ്വയം അപ്പ്\u200cഡേറ്റാകും.'), ('V', 'wide', 'കൈയ്യால் എന്ടർ ചെയ്തു കുറ്റം വരുത്തേണ്ട.')],
 'റസ്റ്റോറന്റ് ഓവ്നറുകൾക്ക് \nഇത് അത്യാവശ്യം', topics.CTAS['dash'][0], theme='new',
 cap_ml='റസ്റ്റോറന്റുകളിൽ ഓർഡർ ഡാറ്റ സ്വയം ഡാഷ്ബോർഡിലേക്ക് വരുന്നത് സമയം ലാഭിക്കും. കൈയ്യൽ എന്ടർ ചെയ്യാൻ വേണ്ട. നിങ്ങളുടെ കടയിൽ ഇത് ഉണ്ടോ? റസ്റ്റോറന്റ് ഓവ്നറുകൾക്ക് അയയ്ക്കൂ.',
 cap_en='In restaurants, auto-updating order data to a dashboard saves time. No manual entry needed. Do you have this? Send this to restaurant owners.',
 cap_mg='Restaurant-il order data oru dashboard-il swyam varannu. Manual entry venumalla. Ninnu kadayil eee irunna? Restaurant owners-kku ayanku.')

duo('dbd024', 'sales_team', 'A', 'office', 'ഏത് വിഭാഗമാണ് ഏറ്റവും അധികം വിറ്റത്?', [('A', 'wide', 'രാഹുലേ, ഇന്നത്തെ വിൽപ്പന ഓരോ വിഭാഗത്തെയും അടിസ്ഥാനമാക്കി കാണണം.'), ('V', 'V', 'നേഹേ, ആ ഡാറ്റ വേഗത്തിൽ കിട്ടുമോ എന്ന് ചോദിക്കുന്നു.'), ('A', 'A', 'ഡാഷ്ബോർഡിൽ വിഭാഗം തിരിച്ച് ഡാറ്റ ഫിൽട്ടർ ചെയ്യാം.'), ('V', 'wide', 'ഏത് ഉൽപ്പന്നം സമയം ക്ഷമിക്കുന്നു എന്ന് മനസ്സിലാകും.')],
 'സെയിൽസ് ഡാറ്റ \nവിശകലനം ചെയ്യുക', topics.CTAS['dash'][0], theme='crm',
 cap_ml='വിൽപ്പന ഡാറ്റ വിഭാഗം തിരിച്ച് കാണുന്നത് ബിസിനസ് തീരുമാനത്തിന് സഹായിക്കുന്നു. ഡാഷ്ബോർഡ് ഇത് എളുപ്പമാക്കും. നിങ്ങളുടെ ബിസിനസിൽ ഇത് ഉണ്ടോ? സെയിൽസ് ടീമിന് അയയ്ക്കൂ.',
 cap_en='Viewing sales data by category helps business decisions. Dashboards make this easier. Do you have this? Send this to your sales team.',
 cap_mg='Sales data vibhagam thirichu kanakunathu business decision-ku sahayikkum. Dashboard ee kaaryam eluppamakkum. Ninnu business-il eee irunna? Sales team-kku ayanku.')

