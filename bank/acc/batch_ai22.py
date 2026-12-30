# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd053', 'nil_filer', 'B', 'shop', 'കച്ചവടം ഒന്നുമില്ലെങ്കിൽ ജിഎസ്റ്റി\nറിട്ടേൺ ചെയ്യണോ?', [('A', 'wide', 'സുരേഷേ, കച്ചവടം ഒന്നുമില്ലെങ്കിൽ ജിഎസ്റ്റി റിട്ടേൺ ചെയ്യണോ?'), ('V', 'V', 'ബിനൂ, അതെ, സെയിൽ ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ നിർബന്ധമാണ്.'), ('A', 'A', 'അത് ചെയ്യേണ്ടെന്ന് വെച്ചാൽ പ്രശ്നമാകുമോ?'), ('V', 'wide', 'പോർട്ടൽ ബ്ലോക്ക് ആകാനും പിഴ വരാനും സാധ്യതയുണ്ട്.'), ('V', 'V', 'തുടർച്ചയായി ഒഴിവാക്കിയാൽ ബുദ്ധിമുട്ട് കൂടും.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ കൃത്യമായി ഫയൽ ചെയ്യാം.')],
 'കച്ചവടമില്ലെങ്കിലും ജിഎസ്റ്റി\nറിട്ടേൺ\nമുടങ്ങാതെ ഫയൽ ചെയ്യുക', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കച്ചവടം ഒന്നുമില്ലെങ്കിലും ജിഎസ്റ്റി റിട്ടേൺ ചെയ്യണോ?',
 cap_en='Do we need to file GST returns even if there are no sales?',
 cap_mg='Kachavadam onnumillengil GST return cheyyano?')

duo('acd054', 'notice_holder', 'B', 'office', 'വർഷങ്ങളായി മുടങ്ങിയ ജിഎസ്റ്റി ഇനി\nകൊടുക്കാമോ?', [('A', 'wide', 'രാഹുലേ, വർഷങ്ങളായി മുടങ്ങിയ ജിഎസ്റ്റി ഇനി കൊടുക്കാമോ?'), ('V', 'V', 'നേഹേ, പോർട്ടലിൽ മൂന്ന് വർഷം കഴിഞ്ഞാൽ ജിഎസ്റ്റി റിട്ടേൺ ബ്ലോക്ക് ആകും.'), ('A', 'A', 'അപ്പോൾ പഴയ കണക്കുകൾ പിന്നീട് ശരിയാക്കാൻ പറ്റില്ലേ?'), ('V', 'wide', 'കാലാവധി കഴിഞ്ഞാൽ പിന്നെ ഫയൽ ചെയ്യാൻ വലിയ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'സമയപരിധി അറിയാൻ വിദഗ്ധരുടെ സഹായം തേടാം.'), ('A', 'wide', 'ഞാൻ ഉടൻ തന്നെ ബാക്കി വിവരങ്ങൾ നോക്കാം.')],
 'പഴയ ജിഎസ്ടി റിട്ടേൺ\nവൈകാതെ ശരിയാക്കുക', topics.CTAS['acc'][1], theme='crm',
 cap_ml='വർഷങ്ങളായി മുടങ്ങിയ ജിഎസ്റ്റി ഇനി കൊടുക്കാമോ?',
 cap_en='Can we still file long-pending GST returns now?',
 cap_mg='Varshangalay mudangya GST ini kodukkamo?')

duo('act055', 'small_trader_acc', 'A', 'teashop', '3 കാര്യം: സ്വന്തമായി ബിസിനസ് കണക്കുകൾ\nസൂക്ഷിക്കാൻ', [('A', 'wide', 'വിഷ്ണൂ, 3 കാര്യം: സ്വന്തമായി ബിസിനസ് കണക്കുകൾ സൂക്ഷിക്കാൻ'), ('V', 'V', 'അനൂ, ആദ്യം വരവും ചെലവും ദിവസവും കൃത്യമായി എഴുതി വെക്കുക.'), ('A', 'A', 'രണ്ടാമത് എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'wide', 'ബില്ലുകളും വൗച്ചറുകളും നഷ്ടപ്പെടാതെ സൂക്ഷിക്കുക.'), ('V', 'V', 'മൂന്നാമതായി മാസാവസാനം കണക്കുകൾ ഒത്തു നോക്കുക.'), ('A', 'wide', 'ഇനി മുതൽ കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കാം.')],
 'സ്വന്തമായി ബിസിനസ് കണക്കുകൾ\nകൃത്യമായി സൂക്ഷിക്കാൻ സുഹൃത്തിന്\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['acc'][1], theme='tip',
 cap_ml='സ്വന്തമായി ബിസിനസ് കണക്കുകൾ സൂക്ഷിക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ.',
 cap_en='Note these three things to keep your business accounts yourself.',
 cap_mg='Svanthamayi business kanakukal sookshikkan ee moonu karyangal shradhikkoo. Kootukaranu ayachu kodukkoo.')

