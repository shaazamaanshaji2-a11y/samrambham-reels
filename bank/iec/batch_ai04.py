# iec: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied010', 'service_export', 'B', 'office', 'വിദേശ ക്ലയന്റിന് സോഫ്റ്റ്\u200cവെയർ\nനൽകുമ്പോൾ ഐഇസി കോഡ് നിർബന്ധമാണോ?', [('A', 'wide', 'രാഹുലേ, വിദേശത്തേക്ക് സോഫ്റ്റ്\u200cവെയർ സർവീസ് നൽകുമ്പോൾ ഐഇസി വേണോ?'), ('V', 'V', 'നേഹേ, വിദേശ വ്യാപാര നയ ആനുകൂല്യങ്ങൾ എടുക്കുന്നുണ്ടെങ്കിൽ ഐഇസി വേണം.'), ('A', 'A', 'ബില്ല് ചെയ്ത ശേഷം എടുത്താൽ മതിയോ?'), ('V', 'wide', 'പോരാ, സേവനം നൽകുന്ന അതേ തീയതിയിൽ തന്നെ കൈവശം ഉണ്ടാകണം.'), ('V', 'V', 'ഒരു പാൻ കാർഡിന് ഒരു ഐഇസി കോഡ് മാത്രമേ ലഭിക്കൂ.'), ('A', 'wide', 'എന്നാൽ ബില്ലിംഗിന് മുൻപ് തന്നെ അപ്ലൈ ചെയ്യാം.')],
 'വിദേശ ക്ലയന്റുള്ള സുഹൃത്തിന്\nഈ റീൽ ഷെയർ ചെയ്യൂ', topics.CTAS['iec'][0], theme='faq',
 cap_ml='സർവീസ് എക്സ്പോർട്ട് ചെയ്യുന്നവർക്ക് ഐഇസി നിർബന്ധമാണോ. വിദേശ ക്ലയന്റുകൾക്ക് സേവനം നൽകുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം ഫ്രീലാൻസ് അല്ലെങ്കിൽ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയക്കൂ.',
 cap_en='Do you need an IEC code for exporting software services? Know the FTP rules before billing international clients. Share this with your friends working with foreign clients.',
 cap_mg='Foreign clientukalkku service kodukkumbol IEC venomo? Billing thudangum munpu ariyenda niyamangal. Ee reel ningaluda koottukaraye ayachu kodukkoo.')
