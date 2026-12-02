"""Simpler 1280x720 thumbnails (Dec 2 redesign): course pill, 2 lines of very big words,
one big code/visual card, Sigma mascot. Run: python3 thumbs2.py [group ...]"""
from PIL import Image, ImageDraw, ImageFont
import os, sys
FIN = "/mnt/project-files/cs-channel/final"
INTER = "/usr/share/fonts/opentype/inter/"
big = lambda s: ImageFont.truetype(INTER + "Inter-Black.otf" if os.path.exists(INTER + "Inter-Black.otf") else INTER + "Inter-ExtraBold.otf", s)
bold = lambda s: ImageFont.truetype(INTER + "Inter-Bold.otf", s)
mono = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", s)
LOGO = Image.open("/mnt/project-files/cs-channel/pipeline/sigma_logo_cropped.png").convert("RGBA")
Y, W, INK = "#ffd166", "#ffffff", "#0b1020"
COURSE = {  # pill text prefix -> (dark, bright) background colours
 "INTRO": ("#06283d", "#0e7490"), "CSP": ("#2e1065", "#7c3aed"),
 "CSA": ("#450a0a", "#c2410c"), "CS1": ("#0b1f4d", "#1d4ed8"),
}
T = [  # group dir, course key, pill, line1 (yellow), line2 (white), visual
 ("introcs_u1_what_is_a_computer", "INTRO", "INTRO TO CS · UNIT 1", "HOW", "COMPUTERS WORK", "CPU → RAM → DISK"),
 ("introcs_u2_data_and_binary", "INTRO", "INTRO TO CS · UNIT 2", "BINARY", "EXPLAINED", "1011 = 11"),
 ("introcs_u3_algorithms", "INTRO", "INTRO TO CS · UNIT 3", "SEARCH", "& SORT", "1,000,000 → 20 steps"),
 ("introcs_u4_part1", "INTRO", "INTRO TO CS · UNIT 4 · PART 1", "PYTHON", "BASICS", 'print("Hello!")'),
 ("introcs_u4_part2", "INTRO", "INTRO TO CS · UNIT 4 · PART 2", "PYTHON", "LOOPS", "for i in range(5):"),
 ("introcs_u5_networks", "INTRO", "INTRO TO CS · UNIT 5", "HOW THE", "INTERNET WORKS", "DNS → IP → HTTP"),
 ("introcs_u6_security", "INTRO", "INTRO TO CS · UNIT 6", "STAY SAFE", "ONLINE", "password: ********"),
 ("apcsp_bi1", "CSP", "AP CSP · BIG IDEA 1", "DESIGN", "& DEBUG", "Design → Build → Test"),
 ("apcsp_bi2", "CSP", "AP CSP · BIG IDEA 2", "BINARY", "& DATA", "0.1 + 0.2 ≠ 0.3 ?"),
 ("apcsp_bi3_part1", "CSP", "AP CSP · BIG IDEA 3 · PART 1", "VARIABLES", "& LISTS", "a ← a + 1"),
 ("apcsp_bi3_part2", "CSP", "AP CSP · BIG IDEA 3 · PART 2", "IF &", "LOOPS", "REPEAT UNTIL (n > 10)"),
 ("apcsp_bi3_part3", "CSP", "AP CSP · BIG IDEA 3 · PART 3", "BINARY", "SEARCH", "PROCEDURE find(list)"),
 ("apcsp_bi3_part4", "CSP", "AP CSP · BIG IDEA 3 · PART 4", "RANDOM", "& SPEED", "RANDOM(1, 6)"),
 ("apcsp_bi3_part5", "CSP", "AP CSP · BIG IDEA 3 · PART 5", "UNSOLVABLE", "PROBLEMS", "will it HALT ?"),
 ("apcsp_bi4", "CSP", "AP CSP · BIG IDEA 4", "INTERNET", "& TCP/IP", "packet → router → you"),
 ("apcsp_bi5", "CSP", "AP CSP · BIG IDEA 5", "IMPACT OF", "COMPUTING", "help  vs  harm"),
 ("apcsp_exam", "CSP", "AP CSP · EXAM REVIEW", "ACE THE", "AP CSP EXAM", "score ← 5"),
 ("apcsa_u1_part1", "CSA", "AP CSA · UNIT 1 · PART 1", "JAVA", "BASICS", "int score = 0;"),
 ("apcsa_u1_part2", "CSA", "AP CSA · UNIT 1 · PART 2", "JAVA", "METHODS", "square(4) → 16"),
 ("apcsa_u1_part3", "CSA", "AP CSA · UNIT 1 · PART 3", "JAVA", "STRINGS", "s.substring(0, 3)"),
 ("apcsa_u2_part1", "CSA", "AP CSA · UNIT 2 · PART 1", "JAVA", "IF / ELSE", "if (x > 5) {"),
 ("apcsa_u2_part2", "CSA", "AP CSA · UNIT 2 · PART 2", "JAVA", "LOOPS", "for (int i = 0; ...)"),
 ("apcsa_u3_part1", "CSA", "AP CSA · UNIT 3 · PART 1", "JAVA", "CLASSES", "class BankAccount {"),
 ("apcsa_u3_part2", "CSA", "AP CSA · UNIT 3 · PART 2", "STATIC", "& THIS", "this.name = name;"),
 ("apcsa_u4_part1", "CSA", "AP CSA · UNIT 4 · PART 1", "JAVA", "ARRAYS", "int[] nums = {10, 20};"),
 ("apcsa_u4_part2", "CSA", "AP CSA · UNIT 4 · PART 2", "ARRAYLIST", "& 2D ARRAYS", "grid[r][c]"),
 ("apcsa_u4_part3", "CSA", "AP CSA · UNIT 4 · PART 3", "JAVA", "RECURSION", "fact(n - 1)"),
 ("apcsa_exam", "CSA", "AP CSA · EXAM REVIEW", "ACE THE", "AP CSA FRQs", "4 FRQs → 5"),
 ("cs1_u1", "CS1", "COLLEGE CS1 · UNIT 1", "LEARN", "PYTHON", "x = 7 // 2"),
 ("cs1_u2", "CS1", "COLLEGE CS1 · UNIT 2", "PYTHON", "IF & LOOPS", "while lo <= hi:"),
 ("cs1_u3", "CS1", "COLLEGE CS1 · UNIT 3", "PYTHON", "FUNCTIONS", "lambda x: x * 2"),
 ("cs1_u4_part1", "CS1", "COLLEGE CS1 · UNIT 4 · PART 1", "PYTHON", "LISTS", "b = a[:]"),
 ("cs1_u4_part2", "CS1", "COLLEGE CS1 · UNIT 4 · PART 2", "DICTS", "& SETS", "{'Ana': 15}"),
 ("cs1_u5", "CS1", "COLLEGE CS1 · UNIT 5", "RECURSION", "EXPLAINED", "fib(n-1) + fib(n-2)"),
 ("cs1_u6", "CS1", "COLLEGE CS1 · UNIT 6", "DEBUG", "PYTHON", "try: ... except:"),
 ("cs1_u7_part1", "CS1", "COLLEGE CS1 · UNIT 7 · PART 1", "PYTHON", "CLASSES", "def __init__(self):"),
 ("cs1_u7_part2", "CS1", "COLLEGE CS1 · UNIT 7 · PART 2", "INHERITANCE", "EXPLAINED", "class Dog(Animal):"),
 ("cs1_u8_part1", "CS1", "COLLEGE CS1 · UNIT 8 · PART 1", "BIG-O", "EXPLAINED", "O(log n)"),
 ("cs1_u8_part2", "CS1", "COLLEGE CS1 · UNIT 8 · PART 2", "SORTING", "ALGORITHMS", "O(n log n)"),
 ("cs1_u9", "CS1", "COLLEGE CS1 · UNIT 9", "TREES", "& GRAPHS", "BFS  ·  DFS"),
]
def fit(d, text, fn, size, maxw):
    while d.textlength(text, font=fn(size)) > maxw: size -= 4
    return fn(size)
def hexrgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def make(dirn, ck, pill, l1, l2, vis, out=None):
    dark, bright = map(hexrgb, COURSE[ck])
    im = Image.new("RGB", (1280, 720)); px = im.load()
    for y in range(720):
        for x in range(1280):
            t = min(1, max(0, (x * 0.75 + (720 - y) * 0.45 - 250) / 900)) ** 1.3
            px[x, y] = tuple(int(dark[i] + (bright[i] - dark[i]) * t) for i in range(3))
    d = ImageDraw.Draw(im)
    # mascot on a light disc, right side
    d.ellipse((880, 150, 1260, 530), fill=INK, outline=(255, 255, 255), width=8)
    lg = LOGO.copy(); lg.thumbnail((270, 300))
    im.paste(lg, (1070 - lg.width // 2, 340 - lg.height // 2), lg)
    # pill
    pf = bold(34); pw = d.textlength(pill, font=pf)
    d.rounded_rectangle((56, 44, 56 + pw + 44, 104), radius=30, fill=INK)
    d.text((78, 53), pill, font=pf, fill=W)
    # two big lines
    y = 126
    for txt, col in ((l1, Y), (l2, W)):
        f = fit(d, txt, big, 190, 790)
        d.text((60, y), txt, font=f, fill=col, stroke_width=8, stroke_fill=INK)
        y += int(f.size * 1.04)
    # visual card
    yb = min(y + 40, 570)
    mf = fit(d, vis, mono, 64, 770); w = d.textlength(vis, font=mf); h = mf.size + 52
    d.rounded_rectangle((56, yb, 56 + w + 64, yb + h), radius=18, fill=INK, outline="#06d6a0", width=5)
    d.text((88, yb + 22), vis, font=mf, fill="#06d6a0")
    im.save(out or f"{FIN}/{dirn}/thumbnail.png")
if __name__ == "__main__":
    want = sys.argv[1:]
    for row in T:
        if want and row[0] not in want: continue
        assert os.path.isdir(f"{FIN}/{row[0]}"), row[0]
        make(*row)
    print("ok", len(T))
