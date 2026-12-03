"""build_hook.py <group>: make intros/<group>/intro.mp4 in the hook format (old files kept as *_v1)."""
import ast, json, os, re, subprocess, sys, shutil
P = "/mnt/project-files/cs-channel"; g = sys.argv[1]; L = f"{P}/intros/{g}"
s = open(f"{P}/pipeline/combine.py").read(); a = s.index("\nGROUPS = {") + 10
G = ast.literal_eval(s[a:s.index("\nif __name__")].strip())
H = json.load(open(f"{P}/pipeline/hooks.json"))[g]
for f in ("intro.mp4", "captions.srt", "timings.json", "script.json"):
    if os.path.exists(f"{L}/{f}") and not os.path.exists(f"{L}/v1_{f}"): shutil.copy(f"{L}/{f}", f"{L}/v1_{f}")
# payoff frame: the "run it" moment of the capstone (or of the last worked example)
ls = G[g]; cap = [x for x in ls if x.endswith("_cap") or x.endswith("_prog")]; c = cap[0] if cap else ls[-1]
segs = json.load(open(f"{P}/videos/{c}/script.json"))["segments"]; T = json.load(open(f"/tmp/audio_{c}/timings.json"))
k = next((i for i, sg in enumerate(segs) if i >= 2 and re.search(r"\b(run it|run the|runs)\b", " ".join(sg).lower())), len(segs) - 2)
if len(sys.argv) > 2: k = int(sys.argv[2])
t = sum(x["duration"] for x in T[:k + 1]) - 0.9
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", f"{P}/videos/{c}/video.mp4", "-frames:v", "1", f"{L}/payoff.png"])
it = json.load(open(f"{L}/intro.json")); it["hook_q"] = H[0]; it["frame"] = f"{L}/payoff.png"
if "exam" in g: it["hook_tag"] = "By the end, you'll solve these"
if len(H) > 2: it["hook_tag"] = H[2]
json.dump(it, open(f"{L}/intro.json", "w"), indent=1, ensure_ascii=False)
unit = it["unit"].replace(":", ","); part = re.match(r"Part \d+", it["part"]); course = it["course"].replace("Intro College CS (CS1)", "Intro College Computer Science")
say2 = f"This is School Computer Science, Explained. {course}, {unit}" + (f", {part.group(0)}" if part else "") + ". Every lesson comes with a worked example. Let's start."
sc = {"title": it["unit"], "voice": "am_puck", "speed": 1.0, "segments": [[H[1]], [say2]]}
json.dump(sc, open(f"{L}/script.json", "w"), indent=1)
A, M = f"/tmp/audio_intro_{g}", f"/tmp/media_intro_{g}"
shutil.rmtree(A, ignore_errors=True); shutil.rmtree(M, ignore_errors=True)
subprocess.check_call(["/tmp/venv/bin/python", f"{P}/pipeline/make_audio.py", f"{L}/script.json", A], env={**os.environ, "KOKORO_DIR": "/tmp/kokoro"}, stdout=subprocess.DEVNULL)
shutil.copy(f"{A}/captions.srt", f"{L}/captions.srt"); shutil.copy(f"{A}/timings.json", f"{L}/timings.json")
r = subprocess.run(["/tmp/venv/bin/manim", "-qh", "--disable_caching", "--media_dir", M, f"{P}/pipeline/hook_scene.py", "Intro"], cwd="/tmp", env={**os.environ, "PYTHONPATH": f"{P}/pipeline", "TIMINGS": f"{A}/timings.json", "INTRO": f"{L}/intro.json"}, capture_output=True, text=True)
for l in (r.stdout + r.stderr).splitlines():
    if "WARNING seg" in l or "Error" in l: print(l)
mp4 = subprocess.check_output(["find", M, "-name", "Intro.mp4"]).decode().split()[0]
shutil.copy(mp4, f"{L}/intro.mp4")
print("hook", g, c, "seg", k, [round(x["duration"], 1) for x in json.load(open(f"{A}/timings.json"))])
