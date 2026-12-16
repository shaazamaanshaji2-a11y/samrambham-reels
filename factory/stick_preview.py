"""Test bench for the new character style (branch stick-preview only; the live factory is untouched)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import build, stick
os.makedirs("preview", exist_ok=True)
bank = {s["id"]: s for s in build.load_bank()}
log = []
for sid, seeds in (("fsd004", (7, 11, 23)), ("sfd001", (5,))):
    if sid not in bank: log.append(f"{sid}: not in bank"); continue
    s = build.with_kw(bank[sid], {"items": []})
    for sd in seeds:
        try:
            info = stick.build(s, f"preview/{sid}_{sd}.mp4", seed=sd)
            info["cover_frame"].convert("RGB").save(f"preview/{sid}_{sd}.jpg")
            log.append(f"{sid}_{sd}: {info['duration']}s {info['cast']} {info['bg']}")
        except Exception as e:
            import traceback; log.append(f"{sid}_{sd}: FAILED {e}\n{traceback.format_exc()}")
open("preview/log.txt", "w").write("\n".join(log)); print("\n".join(log))
