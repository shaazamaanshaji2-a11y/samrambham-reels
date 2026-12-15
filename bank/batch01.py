# Samrambham Kerala bank, topic co (Kerala licences). Starts empty on 15 Dec 2026: the ai-writer fills every topic with fresh scripts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
S, C, T = _h.S, _h.C, _h.T
topics = _h.topics
CTA_SHOPS, CTA_KSMART = topics.CTA_SHOPS, topics.CTA_KSMART
CTA_START, CTA_NAME, CTA_AFTER, CTA_DOCS = CTA_SHOPS, CTA_KSMART, CTA_SHOPS, CTA_KSMART   # names the engine expects for topic co
