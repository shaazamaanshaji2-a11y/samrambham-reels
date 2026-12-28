# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd050', 'nil_filer', 'A', 'shop', 'സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി\nറിട്ടേൺ ഫയൽ ചെയ്യണോ?', [('A', 'wide', 'സുരേഷേ, സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'ബിനൂ, തീർച്ചയായും ചെയ്യണം, അതിനെ നിൽ റിട്ടേൺ എന്ന് പറയും.'), ('A', 'A', 'കച്ചവടം നടക്കാത്ത മാസവും ഇത് കൊടുക്കണോ?'), ('V', 'wide', 'അതെ, സെയിൽ ഇല്ലെങ്കിലും കൃത്യമായി ഫയൽ ചെയ്തിരിക്കണം.'), ('V', 'V', 'അല്ലെങ്കിൽ പിന്നീട് വലിയ തുക പിഴ നൽകേണ്ടി വരും.'), ('A', 'wide', 'ശരി, ഇനി മുതൽ ഇത് മുടക്കാതെ നോക്കാം.')],
 'വ്യാപാരം ഇല്ലെങ്കിലും\nറിട്ടേൺ നിർബന്ധം', topics.CTAS['acc'][1], theme='faq',
 cap_ml='സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്യണോ? കേരളത്തിലെ വ്യാപാരികൾ അറിയേണ്ട പ്രധാന കാര്യം. നിങ്ങളുടെ കട നടത്തുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you need to file GST returns even with no sales? Important for Kerala traders. Send this to your friend running a shop.',
 cap_mg='സെയിൽ ഒന്നും ഇല്ലെങ്കിലും ജിഎസ്ടി റിട്ടേൺ ഫയൽ ചെയ്യണോ? Keralathile vyaparikal ariyanam. Send this to your friend running a shop.')

duo('acd051', 'notice_holder', 'B', 'office', 'മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ\nചെയ്യാൻ പറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ ചെയ്യാൻ പറ്റുമോ?'), ('V', 'V', 'നേഹേ, പറ്റും, പക്ഷേ മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും.'), ('A', 'A', 'അതായത് മൂന്ന് വർഷം വരെ പഴയത് കൊടുക്കാമോ?'), ('V', 'wide', 'അതെ, അതിനുള്ളിൽ തീർക്കണം അല്ലെങ്കിൽ വലിയ പ്രശ്നമാകും.'), ('V', 'V', 'കൃത്യ സമയത്ത് നോക്കാനേ പ്ലാറ്റ്\u200cഫോം അനുവദിക്കൂ.'), ('A', 'wide', 'ഞാൻ ഉടനെ ബാക്കി വന്നവ കൂടി തീർക്കാം.')],
 'മൂന്ന് വർഷത്തിന് ശേഷം\nപോർട്ടൽ ബ്ലോക്ക് ആകും', topics.CTAS['acc'][1], theme='crm',
 cap_ml='മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ ചെയ്യാൻ പറ്റുമോ? കേരളത്തിലെ ബിസിനസ് ഉടമകൾ അറിഞ്ഞിരിക്കേണ്ടത്. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can pending GST returns be filed now? Important for Kerala business owners. Send this information to your friend.',
 cap_mg='മുടങ്ങിയ ജിഎസ്ടി റിട്ടേൺ ഇനി ഫയൽ ചെയ്യാൻ പറ്റുമോ? Keralathile business ownerkkariyendiathu. Send this info to your friend.')

duo('act052', 'freelancer_itr', 'B', 'cafe', '3 കാര്യം: ഫ്രീലാൻസർക്ക് ഐടിആർ ഫയൽ\nചെയ്യാൻ', [('A', 'wide', 'റോഷാ, ഫ്രീലാൻസർക്ക് ഐടിആർ ഫയൽ ചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ആൽവിനേ, ആദ്യം നിങ്ങളുടെ വരുമാനത്തിന്റെ കണക്കുകൾ വേണം.'), ('A', 'A', 'പിന്നെ ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റും പാൻ കാർഡും അല്ലേ?'), ('V', 'wide', 'അതെ, ഒപ്പം ടാക്സ് കട്ട് ചെയ്തതിന്റെ വിവരങ്ങളും വേണം.'), ('V', 'V', 'പുതിയ നിയമപ്രകാരം കൃത്യമായി വിവരങ്ങൾ നൽകണം.'), ('A', 'wide', 'ഞാൻ ഈ രേഖകളെല്ലാം വേഗത്തിൽ റെഡിയാക്കാം.')],
 'വരുമാന കണക്കുകൾ\nകൃത്യമായി സൂക്ഷിക്കുക', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസർക്ക് ഐടിആർ ഫയൽ ചെയ്യാൻ എന്തൊക്കെ വേണം? കേരളത്തിലെ ഫ്രീലാൻസർമാർ അറിയേണ്ട കാര്യങ്ങൾ. ഈ വിവരം ഫ്രീലാൻസർ ആയ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What is needed for a freelancer to file ITR? Things freelancers in Kerala should know. Send this to your freelancer friend.',
 cap_mg='ഫ്രീലാൻസർക്ക് ഐടിആർ ഫയൽ ചെയ്യാൻ എന്തൊക്കെ വേണം? Keralathile freelancers arinjirikkenda karyangal. Send this to your freelancer friend.')

