# contract: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctt023', 'vendor_deal', 'B', 'shop', '3 കാര്യങ്ങൾ: വെണ്ടർ കരാറിൽ\nപ്രധാനപ്പെട്ടവ', [('A', 'wide', 'സുരേഷേ, സപ്ലൈയറുമായി കരാർ ഉണ്ടാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ ഏതെല്ലാമാണ്?'), ('V', 'V', 'ബിനൂ, സാധനങ്ങളുടെ അളവും ഗുണനിലവാരവും വ്യക്തമായി എഴുതണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'പണം എന്ന് നൽകണം എന്നും സാധനം എന്ന് ഡെലിവറി ചെയ്യണം എന്നും വേണം.'), ('V', 'V', 'തർക്കം വന്നാൽ എങ്ങനെ പരിഹരിക്കും എന്നും കരാർ റദ്ദാക്കുന്ന നിബന്ധനയും വേണം.'), ('A', 'wide', 'ഇവ മൂന്നും അടുത്ത എഗ്രിമെന്റിൽ ഞാൻ ചേർക്കാം.')],
 'വെണ്ടർ കരാറുകൾ വ്യക്തമാക്കൂ\nനഷ്ടങ്ങൾ മുൻകൂട്ടി തടയൂ', topics.CTAS['contract'][1], theme='tip',
 cap_ml='സപ്ലൈയർ അല്ലെങ്കിൽ വെണ്ടർ എഗ്രിമെന്റ് തയ്യാറാക്കുമ്പോൾ ഈ 3 കാര്യങ്ങൾ നിർബന്ധമായും ഓർക്കുക. നിങ്ങളുടെ ബിസിനസ്സ് ഭദ്രമാക്കൂ. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണമെന്നുണ്ടോ?',
 cap_en='Key terms to include in your vendor and supplier agreements for a Kerala business. Want to know more about business contracts?',
 cap_mg='Supplier allengil vendor agreement thayyarakkumbol ee 3 karyangal orkkuka. Ithinekkurichu kooduthal ariyanameno?')

