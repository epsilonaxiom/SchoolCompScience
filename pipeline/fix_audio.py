"""fix_audio.py <lesson> [...]: slow down rushed sentences (Kokoro speaks short sentences too fast) WITHOUT re-rendering.
Each segment keeps its exact length: slowed sentences take time from the pauses between sentences. Rewrites
/tmp/audio_<lesson>/{segNN.wav,cues.json,captions.srt}, videos/<lesson>/captions.srt and the audio track of videos/<lesson>/video.mp4."""
import json, os, subprocess, sys, shutil, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
P = "/mnt/project-files/cs-channel"; LIMIT, TARGET, GAP, TAIL = 17.5, 16.5, 0.45, 0.7
k = Kokoro("/tmp/kokoro/kokoro-v1.0.onnx", "/tmp/kokoro/voices-v1.0.bin")
def ts(x):
    h, m = divmod(int(x), 3600); m, s = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d},{int(round((x - int(x)) * 1000)):03d}"
def chunks(text, n=42):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur); return lines
for d in sys.argv[1:]:
    A = f"/tmp/audio_{d}"; T = json.load(open(f"{A}/timings.json")); C = json.load(open(f"{A}/cues.json"))
    if os.path.exists(f"{A}/fixed.flag"): print(d, "already fixed"); continue
    S = json.load(open(f"{P}/videos/{d}/script.json")); n_fix = 0; newc = []; t0 = 0.0; allcues = []
    for i, tm in enumerate(T):
        wav, sr = sf.read(tm["file"], dtype="float32"); N = len(wav); sents = [c for c in C if c[0] == i]; parts = []
        for _, a, b, sent in sents:
            x = wav[int(round(a * sr)):int(round(b * sr))]; rate = len(sent) / (b - a)
            parts.append([x, sent, rate, rate > LIMIT])
        for attempt in range(8):  # slow the rushed ones; ease off if the pauses would get too short
            tgt = TARGET + attempt * 0.4
            for p in parts:
                if p[3]:
                    y, _ = k.create(p[1], voice=S.get("voice", "am_puck"), speed=max(0.9, S.get("speed", 1.0) * tgt / p[2]), lang="en-us"); p[0] = y.astype("float32")
            sil = N - sum(len(p[0]) for p in parts); orig = int((GAP * (len(parts) - 1) + TAIL) * sr)
            if sil >= 0.45 * orig or not any(p[3] for p in parts): break
        f = max(0.0, min(1.0, sil / orig)) if orig else 0
        out, t = [], 0.0
        for j, p in enumerate(parts):
            out.append(p[0]); newc.append([i, t, t + len(p[0]) / sr, p[1]]); allcues.append((t0 + t, t0 + t + len(p[0]) / sr, p[1]))
            g = int(GAP * f * sr) if j < len(parts) - 1 else 0
            out.append(np.zeros(g, dtype="float32")); t += len(p[0]) / sr + g / sr
        y = np.concatenate(out) if out else np.zeros(0, dtype="float32")
        y = np.concatenate([y, np.zeros(max(0, N - len(y)), dtype="float32")])[:N]
        n_fix += sum(1 for p in parts if p[3])
        if any(p[3] for p in parts): sf.write(tm["file"], y, sr)
        t0 += N / sr
    if n_fix:
        json.dump(newc, open(f"{A}/cues.json", "w"), indent=1)
        with open(f"{A}/captions.srt", "w") as fh:
            n = 1
            for a, b, text in allcues:
                lines = chunks(text); groups = [lines[j:j + 2] for j in range(0, len(lines), 2)]; total = sum(len(" ".join(g)) for g in groups); s = a
                for g in groups:
                    e = s + (b - a) * len(" ".join(g)) / total
                    fh.write(f"{n}\n{ts(s)} --> {ts(e)}\n" + "\n".join(g) + "\n\n"); n += 1; s = e
        shutil.copy(f"{A}/captions.srt", f"{P}/videos/{d}/captions.srt")
        lst = f"{A}/list.txt"; open(lst, "w").write("".join(f"file '{x['file']}'\n" for x in T))
        v = f"{P}/videos/{d}/video.mp4"; tmp = f"/tmp/fix_{d}.mp4"
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", v, "-f", "concat", "-safe", "0", "-i", lst, "-filter_complex", "[1:a]apad[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", tmp], stdin=subprocess.DEVNULL)
        shutil.move(tmp, v)
    open(f"{A}/fixed.flag", "w").write(str(n_fix)); print(d, "slowed", n_fix, "sentences", flush=True)
