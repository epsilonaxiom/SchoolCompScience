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
 "introcs_u2_data_and_binary": ("ep01b", "WHAT IS 45|IN BINARY?", "What Is 45 in Binary?", "1ZDuF1Dpy-U"),
 "introcs_u3_algorithms": ("icu3_l04b", "FIND 73 IN|4 GUESSES", "Binary Search: Find 73 in 4 Guesses", "eZ_Fql8tYXA"),
 "introcs_u4_part1": ("icu4_l05b", "PYTHON TIP|CALCULATOR", "A Python Tip Calculator in 50 Seconds", "2rm4nXuNMbo"),
 "introcs_u4_part2": ("icu4_l08b", "HOW MANY WEEKS|TO SAVE $100?", "A Python while Loop Saves $100", "eg57Gw41w6A"),
 "introcs_u5_networks": ("icu5_l02b", "ONE MESSAGE.|HOW MANY PACKETS?", "How Many Packets Does One Message Need?", "8HzCr1SNMho"),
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
PICK.update({  # videos not yet published when cut (12-02): id "" until posted; fill it in and rerun `make_shorts.py --txt <group>`
 "apcsp_exam": ("csp_ex_l03b", "3 AP QUESTIONS|IN 50 SECONDS", "AP CSP: 3 Exam Questions in 50 Seconds", ""),
 "apcsa_u1_part1": ("csa_u1_l04b", "SWAP TWO|VARIABLES", "Java: How to Swap Two Variables", ""),
 "apcsa_u1_part2": ("csa_u1_l10b", "WHAT DOES THIS|JAVA PRINT?", "Java: Trace Nested Method Calls", ""),
 "apcsa_u1_part3": ("csa_u1_l14b", "JAVA STRINGS|DON'T CHANGE", "Java Strings Don't Change (Here's Why)", ""),
 "apcsa_u2_part1": ("csa_u2_l04b", "WHO CAN WATCH|THE MOVIE?", "Java if Statements: Who Can Watch the Movie?", ""),
 "apcsa_u2_part2": ("csa_u2_l11b", "TRACE THESE|NESTED LOOPS", "Java: Trace These Nested Loops", ""),
 "apcsa_u3_part1": ("csa_u3_l05b", "A SAFE|WITHDRAW METHOD", "Java: Write a Safe withdraw Method", ""),
 "apcsa_u3_part2": ("csa_u3_l07b", "TICKET NUMBERS|WITH STATIC", "Java static Explained with Raffle Tickets", ""),
 "apcsa_u4_part1": ("csa_u4_l05b", "REVERSE AN ARRAY|IN PLACE", "Java: Reverse an Array in Place", ""),
 "apcsa_u4_part2": ("csa_u4_l09b", "REMOVE WHILE|LOOPING?", "Java ArrayList: Removing While Traversing", ""),
 "apcsa_u4_part3": ("csa_u4_l16b", "TRACE THIS|RECURSION", "Java Recursion: Trace sumDigits(472)", ""),
 "apcsa_exam": ("csa_ex_l05b", "5 AP CSA|EXAM TRAPS", "5 Classic AP CSA Exam Traps", ""),
 "cs1_u1": ("cs1_u1_l02b", "VALUE AND TYPE?|PREDICT IT", "Python: Predict the Value and Type", ""),
 "cs1_u2": ("cs1_u2_l03b", "COUNT THE S IN|MISSISSIPPI", "Python: Count Letters in Mississippi", ""),
 "cs1_u3": ("cs1_u3_l02b", "TRACE THE|CALL STACK", "Python: Trace the Call Stack", ""),
 "cs1_u4_part1": ("cs1_u4_l03b", "THE ALIASING|BUG", "Python's Aliasing Bug, Explained", ""),
 "cs1_u4_part2": ("cs1_u4_l05b", "COUNT WORDS|WITH A DICT", "Python: Count Words with a Dictionary", ""),
 "cs1_u5": ("cs1_u5_l04b", "FIB(20):|HOW MANY CALLS?", "Python Memoization: Count the Calls", ""),
 "cs1_u6": ("cs1_u6_l03b", "A DIVISION THAT|NEVER CRASHES", "Python try/except: A Division That Never Crashes", ""),
 "cs1_u7_part1": ("cs1_u7_l01b", "TWO OBJECTS,|THREE NAMES", "Python Objects: Two Objects, Three Names", ""),
 "cs1_u7_part2": ("cs1_u7_l06b", "ONE LOOP, THREE|KINDS OF EMPLOYEE", "Python Polymorphism in One Payroll Loop", ""),
 "cs1_u8_part1": ("cs1_u8_l04b", "FIND 34 IN|HOW MANY STEPS?", "Binary Search: Find 34 in How Many Steps?", ""),
 "cs1_u8_part2": ("cs1_u8_l08b", "CHECK BRACKETS|WITH A STACK", "Check Brackets with a Stack", ""),
 "cs1_u9": ("cs1_u9_l03b", "TRACE|BFS", "Trace Breadth-First Search on a Graph", ""),
})
OLD = [l.split()[0] for l in open(f"{P}/pipeline/queue.txt")][:16]  # published with the old intro
TXT = "--txt" in sys.argv; ARGS = [x for x in sys.argv[1:] if x != "--txt"]
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())
S.REPO = f"{P}/videos"   # cut from the lesson clip itself (its audio is fixed first), not from the combined video
for g in (ARGS or PICK):
    d, hook, title, vid = PICK[g]
    if not TXT:
        if not os.path.exists(f"/tmp/audio_{d}/fixed.flag"):  # slow rushed sentences in this lesson first
            subprocess.check_call(["/tmp/venv/bin/python", f"{P}/pipeline/fix_audio.py", d], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
        T = json.load(open(f"/tmp/audio_{d}/timings.json"))
        a = T[0]["duration"]; b = a + sum(k["duration"] for k in T[1:5]) - 0.3
        S.main(d, a, b, hook, g)
    m = json.load(open(f"{P}/final/{g}/metadata.json"))
    open(f"{P}/shorts/{g}.txt", "w").write(f"Title: {title} #shorts\nRelated video: {("https://youtu.be/" + vid) if vid else "(full lesson not published yet; post this Short only after it is)"}\nFull lesson: {m['title']}\n\nDescription:\nOne worked example from the full lesson: {m['title']}\nWatch the full lesson: {("https://youtu.be/" + vid) if vid else "on our channel"}\n\nSchool STEM, Explained\n#shorts #computerscience #coding\n")
