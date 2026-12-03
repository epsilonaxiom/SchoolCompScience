"""check_rates.py <group ...>: speaking-rate gate before upload. Prints sentences above 19.5 chars/s (after the 0.9 floor) per group."""
import ast, json, sys
P = "/mnt/project-files/cs-channel"; s = open(f"{P}/pipeline/combine.py").read(); a = s.index("\nGROUPS = {") + 10
G = ast.literal_eval(s[a:s.index("\nif __name__")].strip())
for g in sys.argv[1:]:
    r = [(len(c[3]) / (c[2] - c[1]), c[3], d) for d in G[g] for c in json.load(open(f"/tmp/audio_{d}/cues.json"))]
    bad = [x for x in r if x[0] > 19.5]
    print(g, "sentences", len(r), "max %.1f" % max(r)[0], "over 17.5:", sum(x[0] > 17.5 for x in r), "over 19.5:", len(bad), [(round(x[0], 1), x[1][:40]) for x in bad])
