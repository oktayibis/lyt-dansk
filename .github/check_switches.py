# Fails when switches.json would confuse installed apps: unknown keys, states or modules, or Module 1 off.
import json, sys
path = sys.argv[1]
data = open(path, "rb").read()
assert len(data) <= 64 * 1024, "file is larger than the app accepts"
s = json.loads(data)
assert set(s) <= {"minimumAppVersion", "modules", "features", "latest"}, f"unknown top-level key in {sorted(s)}"
modules, features = s["modules"], s["features"]
for m, state in modules.items():
    assert m in {"m1", "m2", "m3", "m4", "m5"}, f"unknown module {m}"
    assert state in {"off", "preview", "on"}, f"module {m} has unknown state {state}"
assert modules.get("m1") == "on", "Module 1 must stay on"
known = {"shadowing", "speaking", "soundCheck", "examPractice", "moduleTest", "reading"}
for f, v in features.items():
    assert f in known, f"unknown feature {f}"
    assert isinstance(v, bool), f"feature {f} must be true or false"
assert all(p.isdigit() for p in s["minimumAppVersion"].split(".")), "minimumAppVersion"
for channel, new in s.get("latest", {}).items():
    assert channel in {"testflight", "appstore"}, f"unknown channel {channel}"
    assert set(new) <= {"version", "build", "notes"}, f"unknown key in latest.{channel}"
    assert all(x.isdigit() for x in new["version"].split(".")) and type(new["build"]) is int, f"latest.{channel}"
    assert len(new.get("notes", "")) <= 140, f"latest.{channel} notes are too long"
print("switches.json OK")
