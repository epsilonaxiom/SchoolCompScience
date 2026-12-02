"""make_shorts.py [group ...]: cut one vertical Short (problem -> work -> answer of one worked example) per published video.
Uses the physics thread's cutter (physics-channel/pipeline/shorts.py). Output: cs-channel/shorts/<group>.mp4 + .txt"""
import ast, json, os, re, subprocess, sys, importlib.util
P = "/mnt/project-files/cs-channel"
sp = importlib.util.spec_from_file_location("shorts", "/mnt/project-files/physics-channel/pipeline/shorts.py"); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
S.REPO = "/home/user/schoolcompscience"; S.OUT = f"{P}/shorts"
s = open(f"{P}/pipeline/combine.py").read(); a = s.index("\nGROUPS = {") + 10
G = ast.literal_eval(s[a:s.index("\nif __name__")].strip())
Q = dict(l.split() for l in open(f"{P}/pipeline/queue.txt"))
PICK = {  # group: (worked example, hook lines, Short title, YouTube id of the full video)
 "introcs_u1_what_is_a_computer": ("icu1_l03b", "CAN YOU TRACE|THIS CPU?", "Can You Trace This CPU Program?", "g-KXuadYrio"),
 "introcs_u2_data_and_binary": ("ep01b", "WHAT IS 45|IN BINARY?", "What Is 45 in Binary?", "60m2MJuccjE"),
 "introcs_u3_algorithms": ("icu3_l04b", "FIND 73 IN|4 GUESSES", "Binary Search: Find 73 in 4 Guesses", "gjl0Bo_j98c"),
 "introcs_u4_part1": ("icu4_l05b", "PYTHON TIP|CALCULATOR", "A Python Tip Calculator in 50 Seconds", "2rm4nXuNMbo"),
 "introcs_u4_part2": ("icu4_l08b", "HOW MANY WEEKS|TO SAVE $100?", "A Python while Loop Saves $100", "hmqqF04CNg4"),
 "introcs_u5_networks": ("icu5_l02b", "ONE MESSAGE.|HOW MANY PACKETS?", "How Many Packets Does One Message Need?", "xboOi0kYbvw"),
 "introcs_u6_security": ("icu6_l02b", "ENCRYPT THE|WORD PIZZA", "Encrypt PIZZA with a Caesar Cipher", "5FKhBxLzhz4"),
 "apcsp_bi1": ("csp_b1_l04b", "NAME THE|BUG TYPE", "AP CSP: Can You Name the Bug Type?", "fFFVrrYLa2A"),
 "apcsp_bi2": ("csp_b2_l02b", "COMPRESS|AAAABBBCCD", "AP CSP: Run-Length Encoding by Hand", "RVv1A_Atg3o"),
 "apcsp_bi3_part1": ("csp_b3_l03b", "CLOCK MATH|WITH MOD", "AP CSP: Clock Math with MOD", "X3tXqQXgR0s"),
 "apcsp_bi3_part2": ("csp_b3_l08b", "THE DOUBLING|PENNY", "AP CSP: The Doubling Penny Loop", "fMKuQ65rPXU"),
 "apcsp_bi3_part3": ("csp_b3_l12b", "BINARY SEARCH|AP EXAM STYLE", "AP CSP: Binary Search, Exam Style", "FIr3g9bdaZo"),
 "apcsp_bi3_part4": ("csp_b3_l18b", "SIMULATE A|BUS STOP", "AP CSP: Simulate a Bus Stop with RANDOM", "1fTSAG1cMNg"),
 "apcsp_bi3_part5": ("csp_b3_l21b", "DOES THIS LOOP|EVER STOP?", "AP CSP: Does This Loop Ever Stop?", "MbauMx4WuPk"),
 "apcsp_bi4": ("csp_b4_l03b", "FIND THE|WEAK LINK", "AP CSP: Find the Weak Link in a Network", "Vje3sMdxwVA"),
 "apcsp_bi5": ("csp_b5_l06b", "HOW STRONG IS|YOUR PASSWORD?", "How Strong Is Your Password?", "tZDPVZn6TOM"),
}
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())
for g in (sys.argv[1:] or PICK):
    d, hook, title, vid = PICK[g]
    iv = f"{P}/intros/{g}/v1_intro.mp4"; t0 = dur(iv if os.path.exists(iv) else f"{P}/intros/{g}/intro.mp4")
    for x in G[g]:
        T = json.load(open(f"/tmp/audio_{x}/timings.json"))
        if x == d: break
        t0 += sum(k["duration"] for k in T[:-1])
    a = t0 + T[0]["duration"]; b = a + sum(k["duration"] for k in T[1:5]) - 0.3
    S.main(Q[g], a, b, hook, g)
    m = json.load(open(f"{P}/final/{g}/metadata.json"))
    open(f"{P}/shorts/{g}.txt", "w").write(f"Title: {title} #shorts\nRelated video: https://youtu.be/{vid}\nFull lesson: {m['title']}\n\nDescription:\nOne worked example from the full lesson: {m['title']}\nWatch the full lesson: https://youtu.be/{vid}\n\nSchool STEM, Explained\n#shorts #computerscience #coding\n")
